"""Generate the twelve class heroes (male and female) as self-contained GLB 2.0 models.

Version 2 (2026-12-22): human bodies.
- An anatomical base body (about 7 heads tall) with smooth normals and blended skin
  weights at every joint, so elbows, knees, hips and the waist bend instead of
  rotating as rigid blocks.
- Plain linen underclothes are part of the body and always visible.
- Each class outfit is split into wearable material groups (chest:, gloves:, boots:,
  cloak:, helm:). The game shows a group only while that gear slot is filled, so an
  unarmoured hero is down to the linen and each armour piece can be taken off.
- Joint positions and bone order are unchanged, so weapons, the equipment pieces
  added in the game, and every animation keep working.
"""
from pathlib import Path
from math import sin,cos,pi,sqrt,acos,atan2
import json,struct
root=Path(__file__).resolve().parents[1]
out=root/'assets'/'heroes3d'
out.mkdir(exist_ok=True)
read=lambda name:json.loads((root/'data'/name).read_text(encoding='utf8'))
looks=read('class_looks.json')
classes=read('progression.json')['classes']
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add3(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(a,s):return tuple(x*s for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(v):
 l=sqrt(sum(x*x for x in v)) or 1
 return tuple(x/l for x in v)
def lerp(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))

# Generation state. group: explicit material group. outfit: derive the group from the bone.
# smooth: average normals. soft: blend skin weights across the nearest joint.
group='';outfit=False;smooth=True;soft=True;bone=0;xf=None;mesh={}
OUTFIT_ZONE={0:'chest:',1:'chest:',4:'chest:',11:'chest:',7:'chest:',14:'chest:',3:'cloak:',
             5:'boots:',6:'boots:',12:'boots:',13:'boots:',8:'gloves:',9:'gloves:',15:'gloves:',16:'gloves:',2:'helm:'}
def tri(c,a,b,d):
 if xf:a,b,d=xf(a),xf(b),xf(d)
 n=unit(cross(sub(b,a),sub(d,a)))
 zone=group
 if group=='weapon:' and bone not in (10,17):zone='gloves:'
 if not zone and outfit:zone=OUTFIT_ZONE.get(bone,'chest:')
 if any(n):mesh.setdefault(zone+c,[]).extend([p,n,bone,smooth,soft] for p in (a,b,d))
def loft(c,rings,caps=True):
 for bot,top in zip(rings,rings[1:]):
  for i in range(len(bot)):
   tri(c,bot[i-1],top[i-1],top[i]);tri(c,bot[i-1],top[i],bot[i])
 if caps:
  for ring in (rings[0],rings[-1][::-1]):
   for i in range(2,len(ring)):tri(c,ring[0],ring[i-1],ring[i])
def form(c,x,z,profile,n=14,caps=True):
 """Vertical loft. Profile rows are (y, half-width, half-depth) or (y, w, d, z-offset)."""
 loft(c,[[(x+w*cos(2*pi*(i+.5)/n),y,z+(r[3] if len(r)>3 else 0)+d*sin(2*pi*(i+.5)/n)) for i in range(n)] for r in profile for y,w,d in [r[:3]]],caps)
def frame(a,b):
 v=unit(sub(b,a));u=unit(cross(v,(0,0,1) if abs(v[2])<.9 else (1,0,0)));w=cross(u,v)
 return v,u,w
def limb(c,a,b,profile,n=14,caps=True):
 """Loft along a to b. Profile rows are (t, radius-u, radius-w[, offset-u, offset-w])."""
 v,u,w=frame(a,b);rings=[]
 for row in profile:
  t,ru,rw=row[:3];ou,ow=(row[3],row[4]) if len(row)>4 else (0,0)
  p=add3(lerp(a,b,t),add3(mul(u,ou),mul(w,ow)))
  rings.append([tuple(p[j]+ru*u[j]*cos(2*pi*(i+.5)/n)+rw*w[j]*sin(2*pi*(i+.5)/n) for j in range(3)) for i in range(n)])
 loft(c,rings,caps)
def rod(c,a,b,r,t=None,n=7):
 global smooth
 keep=smooth;smooth=smooth and n>7 and r>.02
 limb(c,a,b,[(0,r,r),(1,t if t is not None else r,t if t is not None else r)],n)
 smooth=keep
def gem(c,x,y,z,r,h):
 global smooth,soft
 keep=smooth,soft;smooth=soft=False
 form(c,x,z,[(y-h,0,0),(y,r,r),(y+h,0,0)],6)
 smooth,soft=keep
def blob(c,p,rx,ry,rz,n=12):
 """A smooth ellipsoid for muscles, knuckles and caps."""
 form(c,p[0],p[2],[(p[1]+ry*cos(pi*k/6),rx*sin(pi*k/6)+.0008,rz*sin(pi*k/6)+.0008) for k in range(6,-1,-1)],n,False)

def rig(width):
    global bones
    bones=[('Hips',-1,(0,.94,0)),('Spine',0,(0,1,0)),('Head',1,(0,1.48,0)),('Cape',1,(0,1.41,-.12))]
    for s in (-1,1):
        i=len(bones)
        for name,parent,p in [('Thigh',0,(s*.107,.94,0)),('Shin',i,(s*.145,.49,0)),('Foot',i+1,(s*.145,.1,0)),
                              ('Shoulder',1,(s*.247*width,1.38,0)),('Elbow',i+3,(s*.349,1.12,.018)),('Hand',i+4,(s*.412,.955,.195)),('Grip',i+5,(s*.412,.955,.195))]:
            bones.append((name+('.L' if s<0 else '.R'),parent,p))
def quat(x,y,z):
    a,b,c=cos(x/2),cos(y/2),cos(z/2)
    d,e,f=sin(x/2),sin(y/2),sin(z/2)
    return (d*b*c+a*e*f,a*e*c-d*b*f,a*b*f+d*e*c,a*b*c-d*e*f)
def pose(name,t):
    # Model faces +Z. Solve knee flexion from ankle targets during stance and flight.
    tau=t*2*pi
    run=name=='Run'
    moving=name in ('Walk','Run')
    lift=.008*sin(tau)
    rot=[[0,0,0] for _ in bones]
    # Idle: breathing, a slow weight shift, relaxed arms that hang beside the body.
    rot[0]=[0,.03*sin(tau),.018*sin(tau)]
    rot[1]=[.03+.018*sin(tau),-.03*sin(tau),-.014*sin(tau)]
    rot[2]=[-.025*sin(tau),.06*cos(tau),.01*sin(tau)]
    rot[3]=[.13+.028*cos(tau),0,.04*sin(tau)]
    if moving:
        stance=.36 if run else .58
        stride=2.34 if run else 1.36
        lift=(-.052 if run else -.05)+(.058 if run else .03)*cos(2*tau-stance*pi*2)
        # Pelvis turns with the forward leg; chest and shoulders counter-rotate.
        rot[0]=[0,-.13*cos(tau),.05*sin(tau)]
        rot[1]=[.2 if run else .06,.3*cos(tau),-.06*sin(tau)]
        rot[2]=[-rot[1][0]*.8,-.17*cos(tau),.025*sin(tau)]
        rot[3]=[(.25 if run else .14)+.048*sin(tau*2),0,.09*sin(tau)]
    for s,i in [(-1,4),(1,11)]:
        if moving:
            phase=(t+(0 if s==1 else .5))%1
            u=max(0,(phase-stance)/(1-stance))
            z=stride*(stance*.5-phase)+stride*(u*u*(3-2*u))
            up=(.29 if run else .14)*sin(pi*u)**2
            down=.84+lift-up
            knee=acos(max(-1,min(1,(down*down+z*z-.45**2-.39**2)/(.9*.39))))
            thigh=-atan2(z,down)-atan2(.39*sin(knee),.45+.39*cos(knee))
            # Heel strike at contact, toe-off before the swing.
            ankle=.39*sin(2*pi*u)-(.16 if phase<.08 else 0)+(.22*max(0,(phase-stance+.12)/.12) if stance-.12<phase<stance else 0)
            rot[i]=[thigh,0,0];rot[i+1]=[knee,0,0];rot[i+2]=[-thigh-knee+ankle,0,0]
        else:
            # Soft knees and a little weight on one leg.
            rot[i]=[-.05,0,-s*.025];rot[i+1]=[.1+.02*s*sin(tau),0,0];rot[i+2]=[-.05,0,s*.025]
        swing=s*(.62 if run else .42)*cos(tau+.26) if moving else .04*sin(tau+s)
        # Arms hang in toward the thighs (the bind pose is a wide A-pose).
        rot[i+3]=[swing*(.8 if s>0 else 1),0,-s*(.2 if moving else .27)]
        rot[i+4]=[(-.62 if run else -.2)+(.1*swing*s if moving else -.04*sin(tau)),0,0]
        rot[i+5]=[-rot[i+3][0]*.4-.12,0,-s*.12]
    if name not in ('Idle','Walk','Run'):
        # Anticipation, contact, follow-through, recovery.
        def pulse(a,b,c):
            v=(t-a)/(b-a) if t<b else (c-t)/(c-b)
            v=max(0,min(1,v));return v*v*(3-2*v)
        wind=pulse(0,.17,.39);strike=pulse(.14,.39,.93);hold=pulse(0,.22,1)
        lift=-.088*hold+.059*strike
        rot[0]=[0,-.2*wind+.3*strike,0]
        rot[1]=[.23*strike-.13*wind,.72*wind-.98*strike,0]
        rot[2]=[-.12*strike,-rot[1][1]*.73,0]
        rot[3]=[.14+.17*strike,-rot[1][1]*.46,-.14*strike]
        for i in (4,11):
            rot[i]=[-.37*hold,0,0];rot[i+1]=[.75*hold,0,0];rot[i+2]=[-.38*hold,0,0]
        rot[14]=[-1.26*strike-.62*wind,.26*wind,.98*wind+.24*strike]
        rot[15]=[-.77*wind+.35*strike,0,0]
        rot[16]=[2.17*strike+.24*wind,0,-.33*strike]
        rot[7]=[.46*strike,-.24*wind,-.62*hold];rot[8]=[-.76*hold,0,0]
        if name=='Shoot':
            rot[1]=[.05*hold,-.34*hold,0];rot[2]=[0,.32*hold,0]
            rot[14]=[-1.56*hold,.01,.1];rot[15]=[.67*hold,0,0];rot[16]=[.86*hold,0,-.13]
            rot[7]=[-1.16*hold+.93*strike,.42*hold,-.18];rot[8]=[-.69*strike,-.52*hold,.21*hold]
        if name in ('Cast','Slam'):
            both=name=='Cast'
            rot[1]=[.48*strike-.21*wind if not both else -.17*hold,.17*wind,0]
            rot[2]=[-rot[1][0]*.65,0,0]
            for s,i in [(-1,7),(1,14)]:
                rot[i]=[-1.94*hold+.72*strike,0,s*(.69 if both else .16)*hold]
                rot[i+1]=[-.46*wind+.43*strike,0,0]
                rot[i+2]=[1.65*hold+.47*strike,0,-s*.22*hold]
    return [(0,.94+lift,0)]+[quat(*v) for v in rot]

def joints():
    """Joint planes for skin blending: (parent, child, point, axis, radius, parent side blends)."""
    P=lambda i:bones[i][2]
    out=[(0,1,P(1),(0,1,0),.075,True),(1,2,P(2),(0,1,0),.045,True)]
    for th in (4,11):
        sh,ft,ar,el,hd=th+1,th+2,th+3,th+4,th+5
        out+=[(0,th,P(th),unit(sub(P(sh),P(th))),.06,False),
              (th,sh,P(sh),unit(sub(P(ft),P(sh))),.055,True),
              (sh,ft,P(ft),unit(sub(P(ft),P(sh))),.035,True),
              (1,ar,P(ar),unit(sub(P(el),P(ar))),.06,False),
              (ar,el,P(el),unit(sub(P(hd),P(el))),.045,True),
              (el,hd,P(hd),unit(sub(P(hd),P(el))),.028,True)]
    return out
def weights(p,b,J):
    best=None
    for parent,child,q,axis,R,both in J:
        if b not in (parent,child) or (b==parent and not both):continue
        d=sub(p,q);t=dot(d,axis);lat=sqrt(max(0,dot(d,d)-t*t))
        if abs(t)>R or lat>.2:continue
        k=max(0,min(1,.5+t/(2*R)));k=k*k*(3-2*k)
        other,w=(child,k) if b==parent else (parent,1-k)
        if w>.004 and (best is None or abs(t)<best[0]):best=(abs(t),other,w)
    if not best:return (b,0,0,0),(1,0,0,0)
    _,other,w=best
    return (b,other,0,0),(1-w,w,0,0)

def export(path, clips=None, sampler=pose):
    binary=bytearray()
    nodes=[dict(mesh=0,skin=0,name=path.stem)]
    doc=dict(asset=dict(version='2.0',generator='Ashfall rig workshop v2'),scene=0,scenes=[dict(nodes=[0,1])],nodes=nodes,meshes=[dict(primitives=[])],materials=[],bufferViews=[],accessors=[],animations=[])
    def stream(rows,typ,byte=False,target=False):
        rows=list(rows)
        v=dict(buffer=0,byteOffset=len(binary),byteLength=len(rows)*len(rows[0])*(1 if byte else 4))
        if target:v['target']=34962
        acc=dict(bufferView=len(doc['bufferViews']),componentType=5121 if byte else 5126,type=typ,count=len(rows))
        if typ in ('VEC3','SCALAR'):acc.update(min=list(map(min,zip(*rows))),max=list(map(max,zip(*rows))))
        doc['bufferViews'].append(v);doc['accessors'].append(acc)
        pack=struct.Struct('<'+('B' if byte else 'f')*len(rows[0])).pack
        for row in rows:binary.extend(pack(*row))
        return len(doc['accessors'])-1
    J=joints()
    for i,(material,data) in enumerate(mesh.items()):
        c=material[-7:]
        rgb=[(int(c[j:j+2],16)/255)**2.2 for j in (1,3,5)]
        doc['materials'].append(dict(name=material,pbrMetallicRoughness=dict(baseColorFactor=rgb+[1],metallicFactor=.54 if c in (steel,gold) else .06,roughnessFactor=.5 if c in (steel,gold) else .72)))
        # Smooth normals: average faces that share a point and roughly face the same way.
        acc={}
        for p,n,b,sm,sf in data:
            if sm:
                key=(round(p[0],4),round(p[1],4),round(p[2],4))
                acc.setdefault(key,[]).append(n)
        for row in data:
            p,n,b,sm,sf=row
            if sm:
                ns=[m for m in acc[(round(p[0],4),round(p[1],4),round(p[2],4))] if dot(m,n)>.2]
                row[1]=unit(tuple(sum(m[k] for m in ns) for k in range(3)))
        ps,ns,js,ws=[],[],[],[]
        for p,n,b,sm,sf in data:
            j,w=weights(p,b,J) if sf else ((b,0,0,0),(1,0,0,0))
            ps.append(p);ns.append(n);js.append(j);ws.append(w)
        attr=dict(POSITION=stream(ps,'VEC3',target=True),NORMAL=stream(ns,'VEC3',target=True),
                  JOINTS_0=stream(js,'VEC4',True,True),WEIGHTS_0=stream(ws,'VEC4',target=True))
        doc['meshes'][0]['primitives'].append(dict(attributes=attr,material=i))
    inv=[]
    for i,(name,parent,p) in enumerate(bones):
        nodes.append(dict(name=name,translation=sub(p,bones[parent][2]) if parent>=0 else p))
        if parent>=0:nodes[parent+1].setdefault('children',[]).append(i+1)
        x,y,z=p;inv.append((1,0,0,0,0,1,0,0,0,0,1,0,-x,-y,-z,1))
    doc['skins']=[dict(joints=list(range(1,len(nodes))),skeleton=1,inverseBindMatrices=stream(inv,'MAT4'))]
    for name,duration in clips or [('Idle',2.65),('Walk',.94),('Run',.73),('Attack',.53),('Shoot',.49),('Cast',.76),('Slam',.69)]:
        count=32
        times=stream(((i*duration/count,) for i in range(count+1)),'SCALAR')
        channels=[];samples=[]
        for i,track in enumerate(zip(*(sampler(name,j/count) for j in range(count+1)))):
            if i and all(q==(0,0,0,1) for q in track):continue
            channels.append(dict(sampler=len(samples),target=dict(node=i or 1,path='rotation' if i else 'translation')))
            samples.append(dict(input=times,output=stream(track,'VEC4' if i else 'VEC3'),interpolation='LINEAR'))
        doc['animations'].append(dict(name=name,channels=channels,samplers=samples))
    doc['buffers']=[dict(byteLength=len(binary))]
    j=json.dumps(doc,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
    path.write_bytes(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(binary),len(j),0x4e4f534a)+j+struct.pack('<II',len(binary),0x004e4942)+binary)

steel,gold,ink,hide,ash='#8090a1','#d8a659','#171821','#503930','#30323c'
SKIN,HAIR,LINEN,LIPS='#d9b99a','#4a2f1d','#b3a184','#8a4e42'

def torso_profile(sex,width):
    """Pelvis (hips bone) and chest (spine bone) rows: (y, half-width, half-depth, z-offset)."""
    if sex=='f':
        pelvis=[(.86,.115,.085,-.01),(.9,.165,.11,-.018),(.95,.172,.108,-.012),(.99,.158,.098,-.004),(1.03,.14,.09,.002)]
        chest=[(.99,.152,.094,0),(1.06,.128,.084,.008),(1.13,.13,.086,.014),(1.2,.145,.094,.02),(1.25,.152,.112,.028),
               (1.3,.155,.106,.022),(1.35,.158*width,.094,.008),(1.4,.135*width,.08,-.004),(1.44,.085,.058,-.008),(1.465,.05,.045,-.006)]
    else:
        pelvis=[(.86,.11,.082,-.006),(.9,.152,.1,-.012),(.95,.158,.1,-.008),(.99,.153,.096,0),(1.03,.148,.094,.004)]
        chest=[(.99,.152,.095,.002),(1.07,.148,.094,.008),(1.15,.158,.1,.014),(1.22,.176,.11,.02),(1.29,.192,.116,.02),
               (1.34,.19*width,.108,.01),(1.39,.168*width,.092,-.002),(1.43,.12,.07,-.008),(1.465,.058,.05,-.006)]
    return pelvis,chest
def grow(profile,pad,ys=None,scale_d=1):
    rows=[(r[0],r[1]+pad,r[2]*scale_d+pad,r[3]) for r in profile]
    return [r for r in rows if ys is None or ys[0]<=r[0]<=ys[1]]
def at(profile,y):
    for a,b in zip(profile,profile[1:]):
        if a[0]<=y<=b[0]:
            t=(y-a[0])/(b[0]-a[0]);return tuple(x+(z-x)*t for x,z in zip(a,b))
    return profile[0] if y<profile[0][0] else profile[-1]
def slice_(profile,y0,y1,pad,steps=4,depth_pad=None):
    return [(y,)+tuple(v+p for v,p in zip(at(profile,y)[1:3],(pad,depth_pad if depth_pad is not None else pad)))+(at(profile,y)[3],) for y in [y0+(y1-y0)*k/steps for k in range(steps+1)]]

def head_xf(p):
    """Map the old oversized head space onto the new head (helmets and hoods)."""
    x,y,z=p
    return (x*.66,1.55+(y-1.47)*.8,z*.76+.004)

def body(sex,width):
    """The bare human: skin, face, hair and linen underclothes. Always visible."""
    global group,outfit,smooth,soft,bone,xf
    group='';outfit=False;smooth=soft=True;xf=None
    f=sex=='f';lim=.86 if f else 1
    pelvis,chest=torso_profile(sex,width)
    bone=0;form(SKIN,0,0,pelvis,16)
    bone=1;form(SKIN,0,0,chest,16)
    # Shoulder girdle: trapezius and deltoids bridge the chest to the arms.
    for s in (-1,1):
        sh=(s*.247*width,1.38,0);el=(s*.349,1.12,.018);hd=(s*.412,.955,.195)
        # Trapezius slopes from the neck down to the shoulder; the upper arm grows out of the torso.
        bone=1;limb(SKIN,(s*.04,1.48,-.014),(sh[0]*.86,1.405,-.008),[(0,.034*lim,.04),(.6,.042*lim,.05),(1,.044*lim,.052)],12)
        bone=7 if s<0 else 14
        limb(SKIN,sh,el,[(-.24,.044*lim,.05*lim),(-.07,.058*lim,.062*lim),(.1,.058*lim,.06*lim),(.45,.049*lim,.052*lim,0,.004),(.85,.039*lim,.041*lim),(1.02,.035*lim,.036*lim)],14)
        bone=8 if s<0 else 15
        limb(SKIN,el,hd,[(-.04,.037*lim,.036*lim),(.18,.043*lim,.041*lim),(.45,.037*lim,.033*lim),(.85,.028*lim,.023*lim),(1.0,.026*lim,.021*lim)])
        # Hand: palm faces the thigh, fingers curl a little, thumb forward.
        bone=9 if s<0 else 16
        v=unit(sub(hd,el));tip=add3(hd,mul(v,.085))
        limb(SKIN,add3(hd,mul(v,-.01)),tip,[(0,.016*lim,.03*lim),(.5,.017*lim,.036*lim),(1,.014*lim,.033*lim)],10)
        _,u,w=frame(hd,tip)
        for k in range(4):
            base=add3(tip,mul(w,(k-1.5)*.017*lim))
            mid=add3(base,add3(mul(v,.035),mul(u,-s*.01)))
            end=add3(mid,add3(mul(v,.018),mul(u,-s*.02)))
            limb(SKIN,base,mid,[(0,.0085,.0085),(1,.0078,.0078)],6);limb(SKIN,mid,end,[(0,.0078,.0078),(1,.006,.006)],6)
        th0=add3(hd,add3(mul(w,.028*lim),mul(v,.02)));th1=add3(th0,add3(mul(v,.035),add3(mul(w,.022),mul(u,-s*.012))))
        limb(SKIN,th0,th1,[(0,.011,.011),(1,.008,.008)],6)
    # Legs: thigh, knee, calf with the muscle behind, ankle, foot.
    for s in (-1,1):
        th=4 if s<0 else 11
        hip=(s*.107,.94,0);kn=(s*.145,.49,0);an=(s*.145,.1,0)
        bone=th
        limb(SKIN,(s*.1,1.0,-.005),kn,[(0,.082*lim,.092*lim),(.12,.088*lim,.094*lim),(.45,.072*lim,.078*lim,0,.006),(.85,.052*lim,.056*lim),(1.0,.048*lim,.05*lim)])
        bone=th+1
        limb(SKIN,kn,an,[(-.03,.048*lim,.05*lim),(.1,.047*lim,.055*lim,0,-.006),(.3,.05*lim,.058*lim,0,-.014),(.62,.038*lim,.04*lim,0,-.006),(.92,.027*lim,.03*lim),(1.0,.028*lim,.031*lim)])
        blob(SKIN,(kn[0],kn[1]+.01,.03),.024*lim,.026,.014)
        bone=th+2
        limb(SKIN,(s*.145,.06,-.05),(s*.145,.025,.17),[(0,.032*lim,.028*lim),(.2,.04*lim,.036*lim),(.55,.034*lim,.044*lim),(.85,.022*lim,.042*lim),(1,.013*lim,.034*lim)],12)
    # Neck and head (about one seventh of the height).
    bone=2;hs=.95 if f else 1
    limb(SKIN,(0,1.43,-.012),(0,1.575,.0),[(0,.052*lim,.05*lim),(.5,.047*lim*hs,.046*lim),(1,.044*hs,.044)],12)
    head=[(1.548,.02*hs,.02,.062),(1.56,.045*hs,.04,.05),(1.585,.064*hs,.068,.032),(1.62,.075*hs,.088,.02),(1.665,.08*hs,.096,.012),
          (1.71,.083*hs,.1,.002),(1.755,.075*hs,.092,-.006),(1.79,.05*hs,.065,-.01),(1.805,.02*hs,.028,-.012)]
    form(SKIN,0,0,head,16)
    for s in (-1,1):
        gem('#f2debf',s*.031,1.668,.103,.011,.006);gem(ink,s*.031,1.668,.109,.005,.006)
        rod(HAIR,(s*.014,1.688,.104),(s*.05,1.692,.093),.006,.005,6)
        blob(SKIN,(s*.083*hs,1.663,.0),.012,.026,.018,8)
        blob(SKIN,(s*.046*hs,1.635,.082),.018,.014,.02,8)
    limb(SKIN,(0,1.672,.104),(0,1.632,.122),[(0,.008,.006),(.8,.014,.012),(1,.009,.006)],8)
    rod(LIPS,(-.019,1.607,.1),(.019,1.607,.1),.0055,None,8)
    # Hair (hidden under a helmet or when the look is bald).
    group='hair:';soft=False
    if f:
        form(HAIR,0,-.008,[(1.66,.086,.105,-.004),(1.72,.09,.11,-.006),(1.77,.08,.098,-.01),(1.805,.05,.068,-.012),(1.818,.016,.025,-.012)],16)
        limb(HAIR,(0,1.76,-.07),(0,1.43,-.11),[(0,.07,.03),(.5,.068,.032),(1,.045,.02)],10)
        for s in (-1,1):
            limb(HAIR,(s*.07,1.7,.05),(s*.082,1.55,.04),[(0,.022,.016),(1,.015,.01)],8)
    else:
        form(HAIR,0,-.006,[(1.69,.086,.104,-.006),(1.745,.087,.1,-.008),(1.785,.066,.08,-.011),(1.812,.03,.04,-.012)],16)
        limb(HAIR,(0,1.75,-.07),(0,1.62,-.085),[(0,.075,.025),(1,.07,.02)],10)
    for i in range(-3,4):
        u=i*.019*hs
        rod(HAIR,(u,1.79,.04),(u*1.05,1.735,.094-.004*abs(i)),.014,.004)
    # Linen underclothes: braies at the hips and thighs, a breast band for women.
    group='';soft=True
    bone=0;form(LINEN,0,0,[(r[0],r[1]+.008,r[2]+.008,r[3]) for r in pelvis if r[0]<=1.0]+[(1.005,at(pelvis,1.005)[1]+.008,at(pelvis,1.005)[2]+.008,0)],16)
    for s in (-1,1):
        bone=4 if s<0 else 11
        kn=(s*.145,.49,0)
        limb(LINEN,(s*.1,1.0,-.005),kn,[(0,.09*lim,.1*lim),(.12,.096*lim,.102*lim),(.24,.092*lim,.098*lim)],14,False)
    if f:
        bone=1;form(LINEN,0,0,slice_(chest,1.185,1.315,.007,4,.008),16)
    group=''

def class_outfit(key,sex,width,plate,robe,color,light,deep):
    """Wearable class gear. Every surface lands in a slot group (chest/gloves/boots/cloak/helm)."""
    global group,outfit,smooth,soft,bone,xf
    group='';outfit=True;smooth=soft=True;xf=None
    f=sex=='f';lim=.86 if f else 1
    pelvis,chest=torso_profile(sex,width)
    shell=.03 if plate else .016
    body_c=steel if plate else color
    # Chest: tunic or cuirass from the waist to the collar, with a gorget.
    bone=0;form(body_c if plate else deep,0,0,[(r[0],r[1]+shell,r[2]+shell,r[3]) for r in pelvis if r[0]>=.9],16)
    bone=1;form(body_c,0,0,[(r[0],r[1]+shell,r[2]+shell,r[3]) for r in chest if r[0]<=1.44]+[(1.47,.07+shell,.06+shell,-.006)],16)
    for i in range(3 if plate else 0):
        y=1.06+i*.07;r=at(chest,y)
        form(deep,0,0,[(y,r[1]+shell+.006,r[2]+shell+.006,r[3]),(y+.03,r[1]+shell+.006,r[2]+shell+.006,r[3])],16,False)
    # Hips: skirt, tassets or a long robe, and a belt.
    bone=0
    if robe:
        smooth=True;soft=False
        form(deep,0,0,[(.47,.27,.21,-.02),(.62,.23,.18,-.015),(.8,.19,.145,-.01),(.92,.172,.118,-.008),(1.0,.165,.11,0)],18)
        for i in range(-2,3):
            smooth=False
            x=i*.05;tri(color,(x-.04,.96,.128),(x*1.9,.5+.03*abs(i),.215),(x+.04,.96,.128))
    else:
        soft=False
        form(deep,0,0,[(.74,.2,.15,-.01),(.84,.18,.13,-.01),(.92,.168,.118,-.008),(.98,.162,.112,0)],16)
        if plate:
            for s in (-1,1):limb(steel,(s*.11,.95,.1),(s*.15,.76,.14),[(0,.07,.02),(1,.085,.02)],8)
    soft=True
    form(hide,0,0,[(.945,.168+shell,.112+shell,0),(.985,.166+shell,.11+shell,0)],16)
    gem(gold,0,.965,.125+shell,.03,.032);gem(light,0,.965,.145+shell,.014,.02)
    # Trousers on the thighs.
    for s in (-1,1):
        bone=4 if s<0 else 11;kn=(s*.145,.49,0)
        limb(ash,(s*.1,1.0,-.005),kn,[(0,.096*lim,.104*lim),(.12,.1*lim,.106*lim),(.45,.084*lim,.09*lim,0,.006),(.85,.064*lim,.068*lim),(1.0,.06*lim,.062*lim)])
    # Sleeves and pauldrons.
    for s in (-1,1):
        sh=(s*.247*width,1.38,0);el=(s*.349,1.12,.018)
        bone=7 if s<0 else 14
        limb(steel if plate else deep,sh,el,[(-.05,.068*lim,.07*lim),(.2,.067*lim,.068*lim),(.5,.06*lim,.062*lim,0,.004),(.9,.05*lim,.052*lim),(1.02,.048*lim,.05*lim)])
        R=(.095 if plate else .074)*lim
        for i in range(3 if plate else 1):
            y=1.395-i*.04;r=R*(1-.12*i)
            smooth=True;soft=False
            form(gold if plate and i==0 else (steel if plate else color),sh[0]+s*.012,0,[(y-.025,r*.96,r*.98),(y,r,r),(y+.03,r*.78,r*.8),(y+.05,r*.3,r*.32)],14)
        soft=True
        if plate or key in ('necromancer','druid'):
            rod(light,(s*.3*width,1.44,0),(s*.37,1.6,-.03),.03,0)
    # Collar, clasps and straps.
    bone=1
    form(deep,0,-.012,[(1.41,.13*width,.085),(1.45,.12,.085),(1.49,.085,.07)],14)
    gem(light,0,1.3,.13+shell,.03,.05)
    for s in (-1,1):
        rod(gold,(s*.18*width,1.41,.1),(0,1.29,.132+shell),.009)
        rod(deep,(s*.07,1.36,.13+shell*.9),(s*.085,1.07,.112+shell),.009)
        gem(gold,s*.21*width,1.37,.1,.03,.035)
    if key in ('necromancer','blood_mage','occultist','summoner'):
        for s in [-1,1]:
            rod(deep,(s*.11,1.36,-.06),(s*.2,1.58,-.09),.07,.03,9)
            rod(light,(s*.13,1.39,.04),(s*.2,1.59,-.06),.01,.004)
            for i in range(4):
                rod(light if key=='necromancer' else deep,(s*.13,1.31-i*.06,.11+shell),(0,1.26-i*.06,.14+shell),.013,.008)
    if key in ('ranger','mercenary','assassin'):
        limb(hide,(-.17,1.39,.11),(.15,1.03,.13),[(0,.025,.012),(1,.025,.012)],8)
        for i in range(3):rod(gold,(-.13+i*.06,1.35-i*.06,.142),(-.1+i*.06,1.32-i*.06,.142),.01)
        if key=='ranger':
            bone=1
            limb(hide,(-.12,1.42,-.12),(-.05,1.05,-.15),[(0,.04,.035),(1,.045,.04)],10)
            for i in range(4):
                rod(hide,(-.1,1.3,-.14),(-.2-i*.025,1.58-i*.01,-.13),.006)
                rod(light,(-.2-i*.025,1.58-i*.01,-.13),(-.215-i*.025,1.63-i*.01,-.13),.012,.006)
    # Gloves: vambraces, cuffs and glove shells over the hands.
    for s in (-1,1):
        el=(s*.349,1.12,.018);hd=(s*.412,.955,.195)
        bone=8 if s<0 else 15
        limb(steel if plate else hide,lerp(el,hd,.42),hd,[(0,.042*lim,.039*lim),(.6,.036*lim,.032*lim),(1.0,.031*lim,.027*lim)])
        limb(steel if plate else color,lerp(el,hd,.42),lerp(el,hd,.55),[(0,.046*lim,.043*lim),(1,.044*lim,.041*lim)],12)
        rod(gold,lerp(el,hd,.62),lerp(el,hd,.68),.04*lim,.037*lim,12)
        bone=9 if s<0 else 16
        v=unit(sub(hd,el));tip=add3(hd,mul(v,.085))
        limb(ink,add3(hd,mul(v,-.015)),tip,[(0,.021*lim,.036*lim),(.5,.022*lim,.041*lim),(1,.019*lim,.038*lim)],10)
        _,u,w=frame(hd,tip)
        for k in range(4):
            base=add3(tip,mul(w,(k-1.5)*.017*lim))
            mid=add3(base,add3(mul(v,.035),mul(u,-s*.01)))
            end=add3(mid,add3(mul(v,.018),mul(u,-s*.02)))
            limb(ink,base,mid,[(0,.0105,.0105),(1,.0098,.0098)],6);limb(ink,mid,end,[(0,.0098,.0098),(1,.0082,.0082)],6)
    # Boots: shafts or greaves, foot shells, toe ridges and knee cops.
    for s in (-1,1):
        th=4 if s<0 else 11;kn=(s*.145,.49,0);an=(s*.145,.1,0)
        bone=th+1
        top=.08 if plate else .42
        limb(steel if plate else deep,lerp(kn,an,top),an,[(0,.058*lim,.064*lim,0,-.01),(.5,.046*lim,.05*lim,0,-.006),(1.0,.04*lim,.044*lim)])
        form(hide if not plate else gold,an[0],0,[(.1+(1-top)*.39-.012,.06*lim,.066*lim,-.008),(.1+(1-top)*.39+.012,.06*lim,.066*lim,-.008)],12,False) if not plate else None
        if plate:
            smooth=False;soft=False
            gem(steel,kn[0],.505,.05,.05,.06)
            smooth=soft=True
        bone=th+2
        limb(ink,(s*.145,.055,-.06),(s*.145,.022,.182),[(0,.038*lim,.034*lim),(.2,.047*lim,.044*lim),(.55,.042*lim,.052*lim),(.85,.03*lim,.05*lim),(1,.018*lim,.042*lim)],12)
        for z in [.07,.11,.145]:
            rod(gold if plate else color,(s*.145-.045,.06-.12*(z-.07),z),(s*.145+.045,.06-.12*(z-.07),z),.006)
    # Cloak: fluted panels from the shoulders, double sided, flat shaded.
    bone=3;smooth=soft=False
    for s in [-1,1]:
        def panel(i,row):
            u=i/5
            x=u*[.17,.24,.29,.33][row]*width
            y=[1.43,1.12,.74,.34][row]-(.07*(1-abs(u))+.03*(i%2) if row==3 else 0)
            z=[-.115,-.17,-.255,-.36][row]-.035*(1-u*u)-.028*(i%2)
            return (s*x,y,z)
        for i in range(5):
            for row in range(3):
                a,b,c,d=panel(i,row),panel(i+1,row),panel(i+1,row+1),panel(i,row+1)
                for v in [(a,b,c),(a,c,d),(c,b,a),(d,c,a)]:tri(color if i%2 else deep,*v)
                if i==4:rod(gold,b,c,.008)
                if row==2:rod(gold,c,d,.008)
        gem(gold,s*.17*width,1.4,-.13,.026,.05)
    # Helm: the class headgear, mapped onto the human head.
    group='helm:';bone=2;xf=head_xf;smooth=True;soft=False
    hood=steel if plate else color
    if key=='mercenary':
        form(deep,0,0,[(1.675,.18,.174),(1.73,.206,.188),(1.795,.129,.119)],12)
        form(hide,0,.102,[(1.665,.156,.164),(1.69,.163,.174)],12)
        for s in (-1,1):
            gem(gold,s*.065,1.618,.137,.063,.05)
            gem('#73b8c5',s*.065,1.618,.159,.047,.036)
    elif key=='sorceress':
        for s in (-1,1):
            rod(gold,(0,1.658,.158),(s*.141,1.7,.065),.02)
            for i in range(3):
                rod(light,(s*(.035+i*.037),1.686,.147-i*.025),(s*(.061+i*.06),1.946-i*.059,.09-i*.026),.032,0,5)
        gem(color,0,1.73,.171,.046,.092)
    elif key in ('paladin','templar','marauder'):
        top={'templar':1.889,'paladin':1.825,'marauder':1.76}[key]
        form(steel,0,-.018,[(1.651,.164,.183),(1.741,.161,.176),(top,.147 if key=='paladin' else .07,.142)],12)
        if key!='marauder':
            form(deep,0,.032,[(1.463,.073,.112),(1.558,.139,.166),(1.672,.145,.157)],12)
            for s in (-1,1):
                rod(light,(s*.014,1.611,.189),(s*.114,1.63,.134),.012,.008)
                rod(gold,(s*.145,1.695,.089),(0,1.651,.193),.017)
            rod(gold,(0,1.493,.166),(0,1.754,.182),.014)
        if key=='paladin':
            for i in range(8):
                a=i*pi/4;rod(gold,(.15*cos(a),1.764,.15*sin(a)),(.163*cos(a),1.91,.163*sin(a)),.034,0,4)
        elif key=='templar':
            rod('#9c3020',(0,1.845,.083),(0,1.98,-.143),.046,.061)
            rod('#9c3020',(0,1.98,-.143),(0,1.701,-.284),.061,.026)
        else:
            for s in (-1,1):
                rod(gold,(s*.145,1.674,0),(s*.254,1.644,-.02),.076,.053)
                rod(light,(s*.254,1.644,-.02),(s*.36,1.803,-.032),.052,0)
    else:
        height={'ranger':1.925,'occultist':2.007,'necromancer':1.94,'assassin':1.8}.get(key,1.845)
        form(hood,0,-.037,[(1.6,.17,.215),(1.65,.172,.215),(1.752,.166,.192),(height,.025,.042)],14)
        for s in (-1,1):
            rod(hood,(s*.129,1.695,.007),(s*.149,1.48,.055),.058,.04,9)
            rod(deep,(s*.138,1.713,.115),(0,1.675,.187),.018)
            if key=='druid':
                rod(hide,(s*.127,1.75,0),(s*.317,1.999,-.04),.049,.012)
                rod(light,(s*.213,1.859,-.026),(s*.156,2.004,-.008),.023,0)
            if key in ('summoner','blood_mage'):
                rod(hood,(s*.124,1.698,0),(s*.227,1.942,-.157),.083,0,9)
        if key in ('assassin','occultist','necromancer'):
            form(deep,0,.048,[(1.46,.085,.108),(1.589,.141,.152)],12)
        gem(light,0,1.718,.172,.027,.048)
    xf=None;group='';outfit=False

def weapon_model(weapon,light):
    """The class's starting weapon, held in the right hand (the game hides it when real gear is drawn)."""
    global group,bone,smooth,soft,outfit
    group='weapon:';outfit=False;smooth=soft=False
    for side in (-1,1):
        bone=10 if side<0 else 17
        hand=(side*.412,.955,.195)
        if weapon in ('claws','daggers','gauntlets'):
            for i in range(-1,2):
                rod(light if weapon!='daggers' else steel,(hand[0]+i*.03,.925,.2),(hand[0]+i*.05,.54 if weapon=='daggers' else .744,.31),.022,0,4)
    bone=17
    X,Z=.412,.195
    if weapon in ('halberd','spear','staff','wand'):
        rod(hide,(X,.69 if weapon=='wand' else .028,Z),(X,1.775,Z),.023)
        for y in (.74,1.071,1.62,1.71):rod(gold,(X,y,Z),(X,y+.031,Z),.035)
        gem(light,X,1.829,Z,.071,.212 if weapon=='spear' else .156)
        if weapon=='halberd':
            for s in (-1,1):rod(steel,(X,1.737,Z),(X+s*.155,1.718,Z),.032,.11,5)
        if weapon in ('wand','staff'):
            for s in (-1,1):rod(gold,(X,1.61,Z),(X+s*.128,1.842,Z),.043,.009)
    if weapon in ('sword','greatsword'):
        rod(hide,(X,.71,Z),(X,1.1,Z),.026);rod(gold,(X-.17,1.08,Z),(X+.17,1.08,Z),.036)
        w=.114 if weapon=='greatsword' else .065
        form(steel,X,Z,[(1.084,w*.7,.032),(1.21,w,.038),(1.79,w*.61,.03),(2.01,0,0)],4)
        rod(light,(X,1.12,Z+.028),(X,1.796,Z+.025),.012,.005)
    if weapon=='bow':
        for s in (-1,1):
            rod(hide,(X,.95,Z),(.474,.95+s*.33,Z),.029,.023)
            rod(gold,(.474,.95+s*.33,Z),(.318,.95+s*.59,Z),.024,.009)
        rod(light,(.318,.36,Z),(.318,1.54,Z),.004)
    if weapon=='firearm':
        rod(hide,(X,.956,.1),(X,1.018,.36),.052);rod(steel,(X,1.024,.27),(X,1.036,.654),.044)
        rod(gold,(X,1.036,.61),(X,1.036,.66),.05)
    if weapon=='artifact':
        gem(light,X,1.208,Z,.107,.172)
        for i in range(8):
            a=i*pi/4;b=a+pi/4
            rod(gold,(X+.157*cos(a),1.208+.202*sin(a),Z),(X+.157*cos(b),1.208+.202*sin(b),Z),.013)
    group=''

def build(key,cls,sex):
    global mesh
    mesh={}
    color,light,deep=looks[key]['palette']
    plate=key in ('paladin','templar','marauder')
    robe=key in ('summoner','occultist','necromancer','sorceress','blood_mage')
    width=(1 if sex=='m' else .89)*(1.14 if plate else 1)
    rig(width)
    body(sex,width)
    class_outfit(key,sex,width,plate,robe,color,light,deep)
    weapon_model(cls['startingWeapon'],light)
    export(out/(key+'_'+sex+'.glb'))

if __name__=='__main__':
    import sys
    only=sys.argv[1:]
    for key,cls in classes.items():
        if only and key not in only:continue
        for sex in ['m','f']:build(key,cls,sex)
    print('Exported',2*len([k for k in classes if not only or k in only]),'class models')
