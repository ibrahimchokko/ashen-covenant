"""Original item art for Ashen Covenant: every weapon family and armor slot at all 8 rarity tiers.
Writes assets/items/weapons/<family>_<rarity>.svg and assets/items/armor/<slot>_<rarity>.svg (128x128, transparent).
Silhouette stays fixed per family; rarity changes material, ornament, gems, runes and glow (see docs/WEAPON_DESIGN_BIBLE.md)."""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '.'

R = {  # rarity material specs
 'basic':     dict(m=('#7a6e60','#3b352f'), grip='#4a3526', acc='#5c4d3e', cloth=('#5a5046','#2e2924'), gem=None,      glow=None,      ga=0,   runes=False, rust=True),
 'common':    dict(m=('#d9dce1','#767b84'), grip='#5a3d27', acc='#9095a0', cloth=('#7b6a56','#3e342a'), gem=None,      glow='#ffffff', ga=.10, runes=False),
 'uncommon':  dict(m=('#e4e8ec','#7f8a90'), grip='#2f6b3a', acc='#4CAF50', cloth=('#3f7a48','#1c3a22'), gem='#7cff8a', glow='#4CAF50', ga=.22, runes=False),
 'rare':      dict(m=('#c9def3','#45678f'), grip='#1f3550', acc='#dfe6ee', cloth=('#2f5f93','#152b45'), gem='#3A9BDC', glow='#3A9BDC', ga=.32, runes=False),
 'unique':    dict(m=('#f2f4f7','#8792a3'), grip='#3a2a52', acc='#E8C547', cloth=('#6a2f8a','#2a1238'), gem='#ffe27a', glow='#E8C547', ga=.42, runes=True),
 'legendary': dict(m=('#ffe6a8','#a8701c'), grip='#5a1f14', acc='#E6802C', cloth=('#a8471c','#4a1a0a'), gem='#ff9a3c', glow='#E6802C', ga=.55, runes=True),
 'mythic':    dict(m=('#efe0ff','#6a3fb0'), grip='#2a1240', acc='#B35CFF', cloth=('#5b2a9a','#1e0c3a'), gem='#f0c8ff', glow='#B35CFF', ga=.68, runes=True, shards=True),
 'god-slayer':dict(m=('#fbf3e8','#8f7c68'), grip='#2a0c10', acc='#FF2E4C', cloth=('#7a0f1e','#22040a'), gem='#ffffff', glow='#FF2E4C', ga=.85, runes=True, shards=True, cracks=True),
}
ORDER = list(R)

# Each shape: (elements, gem point, rune line, rotation). Coordinates: centre (0,0), item fits ~ +/-58.
M, G, A, W, C = 'url(#m)', 'url(#gr)', 'url(#a)', 'url(#w)', 'url(#c)'
def poly(pts, fill, extra=''): return f'<polygon points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="{fill}" stroke="#0b0b0e" stroke-width="1.6" {extra}/>'
def rect(x,y,w,h,fill,rx=1.5): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#0b0b0e" stroke-width="1.6"/>'
def _st(extra): return extra if 'stroke=' in extra else 'stroke="#0b0b0e" stroke-width="1.6" ' + extra
def circ(x,y,r,fill,extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {_st(extra)}/>'
def path(d,fill,extra=''): return f'<path d="{d}" fill="{fill}" {_st(extra)}/>'

def dagger(tx, ang):
    return (f'<g transform="translate({tx},8) rotate({ang})">' + poly([(-5,0),(0,-40),(5,0)], M) + f'<line x1="0" y1="-34" x2="0" y2="-2" stroke="#0b0b0e" stroke-opacity=".35"/>'
            + circ(-8,2,4,A) + circ(8,2,4,A) + rect(-2.5,4,5,16,W) + circ(0,23,4,A) + '</g>')
WEAPONS = {
 'sword': ([poly([(-6,20),(-6,-44),(0,-56),(6,-44),(6,20)],M), '<line x1="0" y1="16" x2="0" y2="-44" stroke="#0b0b0e" stroke-opacity=".35" stroke-width="1.5"/>',
            rect(-19,19,38,6,A), rect(-3,25,6,21,W), circ(0,50,5,A)], (0,22), ((0,12),(0,-40)), 45),
 'greatsword': ([poly([(-8,12),(-8,-48),(0,-60),(8,-48),(8,12)],M), rect(-8,4,16,8,M), '<line x1="0" y1="8" x2="0" y2="-48" stroke="#0b0b0e" stroke-opacity=".35" stroke-width="2"/>',
            poly([(-26,12),(26,12),(22,19),(-22,19)],A), circ(-11,4,3,A), circ(11,4,3,A), rect(-3.5,19,7,30,W), circ(0,53,6,A)], (0,15), ((0,0),(0,-48)), 45),
 'halberd': ([rect(-2.5,-40,5,98,W,2), poly([(0,-60),(3.5,-40),(-3.5,-40)],M), path('M3,-42 L24,-50 Q33,-30 24,-10 L3,-20 Z',M),
            path('M-3,-36 L-18,-44 L-7,-26 Z',M), rect(-3.5,-26,7,16,A), rect(-3.5,52,7,5,A)], (0,-31), ((14,-42),(14,-18)), 40),
 'spear': ([rect(-2,-36,4,94,W,2), path('M0,-62 Q10,-46 3.5,-34 L-3.5,-34 Q-10,-46 0,-62 Z',M), rect(-3.5,-36,7,9,A), poly([(-9,-30),(0,-26),(9,-30),(0,-22)],A), rect(-3,54,6,4,A)],
            (0,-27), ((0,-34),(0,-56)), 45),
 'daggers': ([dagger(-15,-24), dagger(15,24)], None, ((-15,-20),(-15,-2)), 0),
 'claws': ([rect(-22,12,44,30,A,6), rect(-20,16,40,8,G,2), path('M-15,12 Q-26,-20 -10,-48 Q-14,-18 -7,12 Z',M), path('M-4,12 Q-8,-26 2,-54 Q-1,-22 4,12 Z',M),
            path('M7,12 Q14,-22 20,-46 Q22,-16 15,12 Z',M)], (0,32), ((-10,-30),(14,-30)), 0),
 'gauntlets': ([rect(-24,-12,48,36,M,9), rect(-22,-20,10,12,A,3), rect(-11,-22,10,12,A,3), rect(0,-22,10,12,A,3), rect(11,-20,10,12,A,3),
            path('M-24,4 Q-34,-6 -28,-16 L-20,-8 Z',M), rect(-20,24,40,22,A,4), rect(-20,30,40,4,G,1)], (0,6), ((-18,14),(18,14)), 0),
 'cleaver': ([path('M-15,-58 L15,-58 L15,4 L-15,14 Z',M), rect(-15,-58,5,68,A,1), circ(6,-48,3.5,'#0b0b0e'), rect(-3,12,6,32,W), path('M0,44 m-6,6 a6,6 0 1,0 12,0 a6,6 0 1,0 -12,0',A)],
            (0,0), ((4,-40),(4,-4)), 40),
 'bow': ([path('M-2,-58 Q38,0 -2,58',"none",'stroke="url(#m)" stroke-width="7" stroke-linecap="round"'), '<path d="M-2,-58 Q38,0 -2,58" fill="none" stroke="#0b0b0e" stroke-width="1" stroke-opacity=".6"/>',
            '<line x1="-2" y1="-58" x2="-2" y2="58" stroke="#e9e2d0" stroke-width="1.6"/>', rect(12,-10,10,20,W,2), circ(-2,-58,3.5,A), circ(-2,58,3.5,A)], (17,0), ((10,-40),(10,40)), 35),
 'crossbow': ([rect(-5,-28,10,86,W,2), path('M-42,-22 Q0,-48 42,-22',"none",'stroke="url(#m)" stroke-width="7" stroke-linecap="round"'),
            '<polyline points="-42,-22 0,-10 42,-22" fill="none" stroke="#e9e2d0" stroke-width="1.6"/>', rect(-1.5,-56,3,42,A,1), poly([(0,-62),(4,-54),(-4,-54)],M),
            rect(-8,8,16,10,A,2), circ(0,13,3,'#0b0b0e')], (0,-30), ((0,0),(0,40)), 0),
 'firearm': ([rect(-40,-14,62,13,M,2), poly([(-52,-22),(-40,-14),(-40,-1),(-52,7)],M), rect(-30,-15,5,15,A,1), rect(-12,-15,5,15,A,1),
            path('M14,-6 L36,-6 L44,30 L28,36 L18,6 Z',W), circ(14,-4,7,A), circ(14,-4,2.5,'#0b0b0e'), path('M8,0 Q10,12 18,10',"none",'stroke="#0b0b0e" stroke-width="2"')], (30,10), ((-36,-7),(10,-7)), -25),
 'wand': ([path('M-4,-34 L4,-34 L2.2,50 L-2.2,50 Z',W), poly([(0,-60),(8,-46),(0,-34),(-8,-46)],'url(#gm)'), rect(-6,-37,12,6,A,2), rect(-4,16,8,4,A,1), circ(0,52,3.5,A)],
            None, ((0,-26),(0,12)), 45),
 'staff': ([rect(-3,-28,6,88,W,2), circ(0,-44,15,"none",'stroke="url(#a)" stroke-width="4"'), circ(0,-44,9,'url(#gm)'), poly([(-14,-36),(-3,-28),(-8,-26)],A), poly([(14,-36),(3,-28),(8,-26)],A),
            rect(-4.5,-6,9,5,A,1), rect(-4.5,54,9,5,A,1)], None, ((0,-20),(0,40)), 30),
 'artifact': (['<line x1="0" y1="-58" x2="0" y2="-30" stroke="url(#a)" stroke-width="3" stroke-dasharray="4 2"/>', path('M-14,-26 Q0,-40 14,-26 Z',A), rect(-24,-26,48,46,M,9),
            circ(0,-3,12,'url(#gm)'), rect(-26,18,52,8,A,3), poly([(-10,26),(10,26),(6,40),(-6,40)],M)], None, ((-18,-16),(18,-16)), 0),
}
ARMOR = {
 'helm': ([path('M-32,12 Q-32,-42 0,-46 Q32,-42 32,12 L32,30 L11,30 L11,6 L-11,6 L-11,30 L-32,30 Z',M), rect(-24,-8,48,6,'#0b0b0e',2), rect(-3,-8,6,20,M,1),
           path('M-32,12 L-40,20 L-32,22 Z',A), path('M32,12 L40,20 L32,22 Z',A), rect(-4,-54,8,18,A,2)], (0,-26), ((-20,-30),(20,-30)), 0),
 'chest': ([path('M-36,-34 L-15,-46 Q0,-37 15,-46 L36,-34 L29,-8 L31,42 L-31,42 L-29,-8 Z',M), path('M-36,-34 L-46,-20 L-38,-4 L-29,-8 Z',A), path('M36,-34 L46,-20 L38,-4 L29,-8 Z',A),
           '<line x1="0" y1="-36" x2="0" y2="20" stroke="#0b0b0e" stroke-opacity=".4" stroke-width="2"/>', rect(-31,22,62,8,G,2), rect(-6,21,12,10,A,2)], (0,-14), ((-18,0),(18,0)), 0),
 'gloves': ([rect(-17,-8,34,34,M,6), rect(-16,-38,7,32,M,3), rect(-8,-42,7,36,M,3), rect(0,-40,7,34,M,3), rect(8,-34,7,28,M,3), path('M-17,6 L-30,-10 L-24,-16 L-12,-4 Z',M),
           rect(-21,24,42,24,A,5), rect(-21,30,42,4,G,1)], (0,8), ((-14,-20),(12,-20)), 0),
 'boots': ([path('M-16,-48 L10,-48 L10,12 L36,22 Q42,38 32,44 L-16,44 Z',M), rect(-19,-50,32,10,A,3), rect(-16,40,50,6,'#1b1714',2), path('M-16,10 L10,10',"none",'stroke="url(#a)" stroke-width="4"'),
           circ(-3,-14,3,A)], (-3,-14), ((-3,-34),(-3,0)), 0),
 'cloak': ([path('M-16,-44 L16,-44 L27,-30 L40,46 Q0,36 -40,46 L-27,-30 Z',C), path('M-16,-44 Q0,-30 16,-44 L12,-34 Q0,-24 -12,-34 Z',A),
           '<path d="M-8,-28 L-18,40 M8,-28 L18,40 M0,-26 L0,38" stroke="#000" stroke-opacity=".3" stroke-width="2" fill="none"/>'], (0,-36), ((-22,10),(22,10)), 0),
 'amulet': (['<path d="M-28,-54 Q0,-4 28,-54" fill="none" stroke="url(#a)" stroke-width="3" stroke-dasharray="5 2"/>', poly([(0,-14),(18,6),(0,42),(-18,6)],M),
           poly([(0,-6),(10,6),(0,28),(-10,6)],A)], (0,8), ((-8,30),(8,30)), 0),
 'ring': (['<circle cx="0" cy="12" r="25" fill="none" stroke="#0b0b0e" stroke-width="12"/>', '<circle cx="0" cy="12" r="25" fill="none" stroke="url(#m)" stroke-width="9"/>',
           poly([(0,-30),(13,-17),(0,-5),(-13,-17)],A)], (0,-17), ((-18,30),(18,30)), 0),
}

def render(shape, rid):
    els, gem, rune, rot = shape; r = R[rid]
    d = [f'<linearGradient id="m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{r["m"][0]}"/><stop offset="1" stop-color="{r["m"][1]}"/></linearGradient>',
         f'<linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{r["acc"]}"/><stop offset="1" stop-color="{r["acc"]}" stop-opacity=".7"/></linearGradient>',
         f'<linearGradient id="w" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{r["grip"]}"/><stop offset=".5" stop-color="#8a6a4a" stop-opacity=".9"/><stop offset="1" stop-color="{r["grip"]}"/></linearGradient>',
         f'<linearGradient id="gr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{r["grip"]}"/><stop offset="1" stop-color="#000"/></linearGradient>',
         f'<linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{r["cloth"][0]}"/><stop offset="1" stop-color="{r["cloth"][1]}"/></linearGradient>',
         f'<radialGradient id="gm"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="{r["gem"] or r["acc"]}"/><stop offset="1" stop-color="{r["glow"] or "#333"}" stop-opacity=".9"/></radialGradient>',
         '<filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>']
    out = []
    if r['glow']: d.append(f'<radialGradient id="gl"><stop offset="0" stop-color="{r["glow"]}" stop-opacity="{r["ga"]}"/><stop offset="1" stop-color="{r["glow"]}" stop-opacity="0"/></radialGradient>'); out.append('<circle cx="64" cy="64" r="62" fill="url(#gl)"/>')
    if r.get('cracks'): out.append(f'<circle cx="64" cy="64" r="50" fill="none" stroke="{r["acc"]}" stroke-width="2" stroke-dasharray="30 12 6 12" opacity=".7"/>')
    g = [f'<g transform="translate(64 64) rotate({rot}) scale(.95)">'] + els
    if r.get('rust') and rune:
        (x1,y1),(x2,y2) = rune
        for t in (.2,.55,.8): g.append(f'<circle cx="{x1+(x2-x1)*t+2}" cy="{y1+(y2-y1)*t}" r="2.4" fill="#7a3f1c" opacity=".8"/>')
    if r['runes'] and rune:
        (x1,y1),(x2,y2) = rune; n = 5
        runes = ''.join(f'<path d="M{x1+(x2-x1)*i/n-2},{y1+(y2-y1)*i/n-2} l4,4 m0,-4 l-4,4" />' for i in range(1, n))
        g.append(f'<g stroke="{r["glow"]}" stroke-width="1.6" fill="none" filter="url(#bl)">{runes}</g><g stroke="#fff8e0" stroke-width=".9" fill="none">{runes}</g>')
    if r['gem'] and gem: g.append(circ(gem[0], gem[1], 4.6, 'url(#gm)') + f'<circle cx="{gem[0]-1.5}" cy="{gem[1]-1.5}" r="1.3" fill="#fff"/>')
    if r.get('cracks'):
        g.append(f'<path d="M-6,-30 L2,-14 L-3,-2 L5,12 L0,24" stroke="{r["acc"]}" stroke-width="4" fill="none" filter="url(#bl)"/><path d="M-6,-30 L2,-14 L-3,-2 L5,12 L0,24" stroke="#fff" stroke-width="1.2" fill="none"/>')
    g.append('</g>')
    out += g
    if r.get('shards'):
        for x, y, s in ((22,30,1), (104,40,.8), (98,104,1.1)):
            out.append(f'<g transform="translate({x} {y}) scale({s})"><polygon points="0,-7 4,0 0,7 -4,0" fill="{r["acc"]}" opacity=".9" filter="url(#bl)"/><polygon points="0,-6 3,0 0,6 -3,0" fill="#fff" opacity=".85"/></g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128"><defs>{"".join(d)}</defs>{"".join(out)}</svg>'

n = 0
for kind, table in (('weapons', WEAPONS), ('armor', ARMOR)):
    os.makedirs(os.path.join(root, 'assets', 'items', kind), exist_ok=True)
    for fid, shape in table.items():
        for rid in ORDER:
            open(os.path.join(root, 'assets', 'items', kind, f'{fid}_{rid}.svg'), 'w').write(render(shape, rid)); n += 1
# contact sheet for quick review
cells = []
for row, (kind, table) in enumerate([(k, t) for k, t in (('weapons', WEAPONS), ('armor', ARMOR))]):
    pass
names = [('weapons', f) for f in WEAPONS] + [('armor', a) for a in ARMOR]
html = ['<html><body style="background:#14161c;margin:0"><table style="border-spacing:2px">']
html.append('<tr><td></td>' + ''.join(f'<td style="color:#ccc;font:11px sans-serif;text-align:center">{r}</td>' for r in ORDER) + '</tr>')
for kind, f in names: html.append(f'<tr><td style="color:#ccc;font:11px sans-serif">{f}</td>' + ''.join(f'<td style="background:#0b0d12"><img src="../assets/items/{kind}/{f}_{r}.svg" width="64"></td>' for r in ORDER) + '</tr>')
open(os.path.join(root, 'docs', 'item_art_sheet.html'), 'w').write(''.join(html) + '</table></body></html>')
print(n, 'item images')
