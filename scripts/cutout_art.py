"""Cut generated character art out of its studio background (no PIL: pure-Python PNG decode/encode).
Downscales 4x, flood-fills the background from the borders with a gradient-tolerant region grow,
clears the watermark corners, crops to the figure and writes assets/characters/cut/<name>.png (RGBA)."""
import zlib, struct, sys, os, glob
from collections import deque
def read_png(p):
    b = open(p, 'rb').read(); assert b[:8] == b'\x89PNG\r\n\x1a\n'; i = 8; idat = b''
    while i < len(b):
        n = struct.unpack('>I', b[i:i+4])[0]; t = b[i+4:i+8]; d = b[i+8:i+8+n]; i += 12 + n
        if t == b'IHDR': w, h, bd, ct = struct.unpack('>IIBB', d[:10])
        elif t == b'IDAT': idat += d
    assert bd == 8 and ct in (2, 6); bpp = 3 if ct == 2 else 4; raw = zlib.decompress(idat); st = w*bpp
    out = bytearray(h*st); prev = bytearray(st); o = 0
    for y in range(h):
        f = raw[o]; line = bytearray(raw[o+1:o+1+st]); o += 1 + st
        if f == 1:
            for x in range(bpp, st): line[x] = (line[x] + line[x-bpp]) & 255
        elif f == 2:
            for x in range(st): line[x] = (line[x] + prev[x]) & 255
        elif f == 3:
            for x in range(st): line[x] = (line[x] + ((line[x-bpp] if x >= bpp else 0) + prev[x]) // 2) & 255
        elif f == 4:
            for x in range(st):
                a = line[x-bpp] if x >= bpp else 0; c = prev[x-bpp] if x >= bpp else 0; pb = prev[x]
                pa, pp, pc = abs(pb-c), abs(a+pb-2*c), abs(a-c)
                line[x] = (line[x] + (a if pa <= pp and pa <= pc else pb if pc <= pp else c)) & 255
        out[y*st:(y+1)*st] = line; prev = line
    return w, h, bpp, out
def write_png(p, w, h, rgba):
    raw = b''.join(b'\x00' + bytes(rgba[y*w*4:(y+1)*w*4]) for y in range(h))
    ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t+d) & 0xffffffff)
    open(p, 'wb').write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw, 9)) + ch(b'IEND', b''))
TUNE = {'mercenary_m': (30, 130), 'necromancer_f': (26, 110)}  # per-image (step, seed) tolerance overrides
def process(src, dst, k=4):
    step, seedtol = TUNE.get(os.path.basename(src)[:-4], (18, 70))
    W, H, bpp, px = read_png(src); w, h = W//k, H//k; img = [None]*(w*h)
    for y in range(h):
        for x in range(w):  # box-average downscale
            r = g = b = 0
            for yy in range(y*k, y*k+k):
                base = (yy*W + x*k)*bpp
                for xx in range(k): i = base + xx*bpp; r += px[i]; g += px[i+1]; b += px[i+2]
            n = k*k; img[y*w+x] = (r//n, g//n, b//n)
    bg = bytearray(w*h); q = deque()
    def d(a, c): return abs(a[0]-c[0]) + abs(a[1]-c[1]) + abs(a[2]-c[2])
    for x in range(w): q.extend([(x, 0, img[x]), (x, h-1, img[(h-1)*w+x])])
    for y in range(h): q.extend([(0, y, img[y*w]), (w-1, y, img[y*w+w-1])])
    while q:  # region grow: neighbour close to current pixel AND not far from the border colour it started from
        x, y, seed = q.popleft(); i = y*w + x
        if bg[i]: continue
        bg[i] = 1; c = img[i]
        for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if 0 <= nx < w and 0 <= ny < h:
                j = ny*w + nx
                if not bg[j] and d(img[j], c) < step and d(img[j], seed) < seedtol: q.append((nx, ny, seed))
    # pass 2: enclosed background holes (between legs, under arms): flat pixels close to the border colour
    border = sorted(img[i] for i in range(w*h) if bg[i] and (i % w in (0, w-1) or i // w in (0, h-1)))
    bc = border[len(border)//2] if border else (128, 128, 128)
    def flat(i):
        x, y = i % w, i // w
        if x < 1 or y < 1 or x >= w-1 or y >= h-1: return False
        return max(d(img[i], img[j]) for j in (i-1, i+1, i-w, i+w, i-w-1, i+w+1)) < 14
    seen = bytearray(w*h)
    for i0 in range(w*h):
        if bg[i0] or seen[i0] or d(img[i0], bc) > 34 or not flat(i0): continue
        comp = []; st = [i0]; seen[i0] = 1
        while st:
            i = st.pop(); comp.append(i)
            for j in (i-1, i+1, i-w, i+w):
                if 0 <= j < w*h and not seen[j] and not bg[j] and d(img[j], bc) < 40 and d(img[j], img[i]) < step:
                    seen[j] = 1; st.append(j)
        if len(comp) > 60:
            for i in comp: bg[i] = 1
    # pass 3: keep the figure, drop specks and stray signatures (small foreground islands)
    lab = [0]*(w*h); sizes = [0]; n = 0
    for i0 in range(w*h):
        if bg[i0] or lab[i0]: continue
        n += 1; lab[i0] = n; st = [i0]; c = 0
        while st:
            i = st.pop(); c += 1; x = i % w
            for j in (i-1 if x else -1, i+1 if x < w-1 else -1, i-w, i+w):
                if 0 <= j < w*h and not bg[j] and not lab[j]: lab[j] = n; st.append(j)
        sizes.append(c)
    big = max(sizes)
    for i in range(w*h):
        if not bg[i] and sizes[lab[i]] < big * .04: bg[i] = 1
    for y in range(int(h*.93), h):  # watermark corners
        for x in list(range(0, int(w*.12))) + list(range(int(w*.86), w)): bg[y*w+x] = 1
    xs = [i % w for i in range(w*h) if not bg[i]]; ys = [i // w for i in range(w*h) if not bg[i]]
    x0, x1, y0, y1 = max(min(xs)-2, 0), min(max(xs)+3, w), max(min(ys)-2, 0), min(max(ys)+3, h)
    cw, chh = x1-x0, y1-y0; out = bytearray(cw*chh*4)
    for y in range(chh):
        for x in range(cw):
            i = (y+y0)*w + x + x0; o = (y*cw + x)*4; r, g, b = img[i]
            edge = not bg[i] and any(bg[j] for j in (i-1, i+1, i-w, i+w) if 0 <= j < w*h)
            out[o:o+4] = bytes((r, g, b, 0 if bg[i] else 150 if edge else 255))
    write_png(dst, cw, chh, out); return cw, chh
if __name__ == '__main__':
    root = sys.argv[1]; od = os.path.join(root, 'assets/characters/cut'); os.makedirs(od, exist_ok=True)
    for src in sorted(glob.glob(os.path.join(root, 'assets/characters/hf/*.png'))):
        dst = os.path.join(od, os.path.basename(src))
        if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(src): continue
        print(os.path.basename(src), process(src, dst), flush=True)
