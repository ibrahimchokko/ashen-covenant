"""Original Ashfall combat rigs. All dimensions in the same +Z forward space as the player."""
import build_heroes3d as b
from build_heroes3d import rod,form,gem,tri
from math import pi,sin,cos
out=b.out.parent/'foes3d'
out.mkdir(exist_ok=True)
bone='#e6cf9e';iron='#414459';steel='#9098aa';dark='#1c1929';brass='#c08c42'
def joint(n):b.bone=n
def flesh(key):
    b.mesh={};b.rig(1)
    boss=key.startswith('boss')
    mage=key in ('crypt_lich','blood_priestess','boss_matriarch_vespera')
    monster=key in ('plague_ghoul','thorn_stalker')
    cloak,glint={
      'plague_ghoul':('#565f44','#c2ff66'),'thorn_stalker':('#465233','#ffb340'),
      'risen_skeleton':('#65514a','#62ebff'),'blood_priestess':('#941e46','#ff8e99'),
      'crypt_lich':('#344171','#61fff8'),'crimson_choir_inquisitor':('#901f25','#ffe399'),
      'boss_matriarch_vespera':('#9f143e','#ff718e'),'boss_warden_malakor':('#482121','#ff9b32')}[key]
    skull=key in ('risen_skeleton','crypt_lich')
    heavy=not (mage or monster or skull)
    shell=bone if skull else cloak if monster else iron if heavy else dark
    joint(0)
    form(shell,0,0,[(.77,.134,.12),(.9,.218,.15),(1,.138,.13)])
    form(brass,0,0,[(.927,.19,.158),(.97,.19,.158)])
    if mage:
        form(cloak,0,0,[(.1,.39,.3),(.35,.29,.238),(.98,.157,.14)])
        for i in range(9):
            a=i*2*pi/9
            rod(brass,(.36*cos(a),.13,.313*sin(a)),(.16*cos(a),.928,.15*sin(a)),.016,.009)
    joint(1)
    form(dark if skull else shell,0,0,[(.94,.097,.094),(1.24,.206,.155),(1.39,.309,.15),(1.48,.105,.115)])
    for side in (-1,1):
        for i in range(4):
            y=1.36-i*.083
            rod(shell if not heavy else steel,(side*(.226-i*.031),y,.071),(0,y-.068,.18-i*.015),.027 if skull else .045,.017)
        if boss or mage:
            for j in range(3):
                rod(cloak,(side*.18,1.32,-.076),(side*(.29+j*.08),1.52+j*.117,-.16),.121,.007)
            joint(3)
            for j in range(4):
                x=side*(.13+j*.075)
                rod(cloak,(x*.55,1.392,-.12),(x*1.38,.06+.09*(j%2),-.38),.093,.069)
            joint(1)
        if boss:
            for i in range(6):
                a=i*pi/6
                rod(brass,(side*.178,1.363,-.11),(side*.7*cos(a),1.45+.64*sin(a),-.24),.035,.009)
                gem(glint,side*.7*cos(a),1.45+.64*sin(a),-.24,.047,.086)
    gem(glint,0,1.289,.197,.079,.128)
    joint(2)
    form(bone if skull or mage else shell,0,.038,[(1.466,.067,.103),(1.588,.138,.138),(1.74,.15,.13),(1.809,.082,.095)])
    if not monster and key!='risen_skeleton':
        form(cloak if mage else iron,0,-.014,[(1.65,.186,.189),(1.78,.148,.17),(1.93 if mage else 1.84,.043,.043)])
    for s,j in ((-1,4),(1,11)):
        joint(2)
        gem(dark,s*.064,1.62,.165,.061,.06);gem(glint,s*.064,1.62,.204,.031,.029)
        rod(brass if heavy else shell,(s*.02,1.65,.185),(s*.17,1.702,.102),.029,.032)
        if boss or monster or key=='crypt_lich':
            rod(brass if boss else bone,(s*.096,1.7,.014),(s*.264,1.87,0),.062,.032)
            rod(bone,(s*.264,1.87,0),(s*.22,2.036,.08),.035,0)
        if skull or monster:
            for k in range(3):rod(bone,(s*(.015+k*.026),1.567,.17),(s*(.015+k*.026),1.497,.171),.014,.007)
        elif heavy:rod(brass,(0,1.487,.161),(0,1.752,.184),.026)
        r=.042 if skull else .113 if heavy else .078
        joint(j);rod(shell,(s*.107,.94,0),(s*.145,.49,0),r*1.14,r)
        joint(j+1);gem(steel if heavy else shell,s*.145,.49,0,r*1.21,r*1.23)
        rod(shell,(s*.145,.49,0),(s*.145,.084,0),r,r*.64)
        joint(j+2);rod(shell,(s*.145,.077,-.05),(s*.145,.06,.175),.077,.06)
        joint(j+3);rod(shell,(s*.247,1.38,0),(s*.349,1.12,.018),r*1.17,r)
        if heavy or key=='thorn_stalker':
            form(iron if heavy else cloak,s*.255,0,[(1.275,.17,.166),(1.438,.214,.176),(1.518,.092,.1)])
            for i in range(3):rod(brass if heavy else bone,(s*(.231+i*.068),1.426,0),(s*(.309+i*.108),1.746-i*.05,0),.045,0)
        joint(j+4);rod(shell,(s*.349,1.12,.018),(s*.412,.955,.195),r,r*.72)
        joint(j+5);gem(shell,s*.412,.955,.195,.068,.087)
        if monster:
            for i in range(-1,2):rod(bone,(s*.412+i*.034,.933,.22),(s*.414+i*.057,.748,.386),.023,0)
        if mage and s<0:gem(glint,-.412,1.156,.226,.101,.147)
    joint(17)
    if mage:
        rod(brass,(.412,.07,.195),(.412,1.764,.195),.026)
        for s in (-1,1):rod(brass,(.412,1.652,.195),(.412+s*.135,1.974,.195),.046,.004)
        gem(glint,.412,1.846,.195,.092,.153)
    elif not monster:
        rod(dark,(.412,.7,.195),(.412,1.21,.195),.037)
        rod(brass,(.23,1.1,.195),(.594,1.1,.195),.037)
        form(steel,.412,.195,[(1.1,.056,.024),(1.32,.106 if boss else .073,.036),(1.8,.067,.025),(1.992,0,0)],4)
        rod(glint,(.412,1.15,.224),(.412,1.85,.224),.012,.004)
    def sample(name,t):
        values=b.pose(name,t)
        if monster:
            values[2]=b.quat(.43+.09*sin(t*2*pi),0,0)
            values[3]=b.quat(-.32,0,0)
        if mage:
            values[0]=(0,.996+.042*sin(2*pi*t),0)
        return values
    b.export(out/(key+'.glb'),sampler=sample)

def beast(spider):
    b.mesh={};shell='#463048' if spider else '#3c4950';glint='#ef456a' if spider else '#caff70'
    b.bones=[('Body',-1,(0,.72,0)),('Jaw',0,(0,.79,.431)),('Tail',0,(0,.77,-.46))]
    joint(0);rod(shell,(0,.81,-.49),(0,.81,.46),.285,.262)
    for i in range(5):rod(iron,(0,1,-.39+i*.176),(0,1.252-i*.017,-.49+i*.175),.074,0)
    joint(1);rod(shell,(0,.839,.399),(0,.72,.828),.247,.142)
    for s in (-1,1):
        gem(glint,s*.122,.861,.717,.059,.046)
        rod(bone,(s*.12,.713,.807),(s*.086,.527,.869),.041,0)
        if not spider:rod(shell,(s*.129,.953,.535),(s*.2,1.234,.43),.119,.004)
        else:gem(glint,s*.049,.909,.704,.032,.034)
    joint(2)
    if spider:
        gem(shell,0,.826,-.436,.439,.397)
        for s in [-1,1]:gem(glint,s*.118,1.17,-.418,.062,.034)
    else:rod(shell,(0,.778,-.46),(0,1.081,-.977),.141,.032)
    count=4 if spider else 2
    for s in (-1,1):
        for i in range(count):
            z=(i/(count-1)-.5)*.73
            j=len(b.bones);start=(s*.166,.753,z);knee=(s*(.667 if spider else .242),1.019 if spider else .394,z*(1.65 if spider else .74));foot=(s*(.907 if spider else .244),.047,z*(2 if spider else 1.18))
            b.bones.extend([('Leg'+str(j),0,start),('Knee'+str(j),j,knee)])
            joint(j);rod(shell,start,knee,.075 if spider else .143,.06 if spider else .096)
            joint(j+1);rod(iron,knee,foot,.061 if spider else .09,.009 if spider else .057)
            if not spider:rod(shell,foot,(foot[0],.055,foot[2]+.147),.063)
    def sample(name,t):
        a=t*2*pi; speed={'Run':.56,'Walk':.37}.get(name,0)
        strike=sin(pi*t)**2 if name in ('Attack','Cast','Slam','Shoot') else 0
        vals=[(0,.72+.019*sin(a)+.06*speed*cos(2*a),strike*.21),b.quat(.27*strike,0,0),b.quat(-.47*strike+.06*sin(a),0,0),b.quat(0,.23*sin(a),0)]
        for i in range(count*2):
            phase=a+pi*((i%count+i//count)%2)
            q=speed*sin(phase)
            vals.extend([b.quat(q,.56*q if spider else 0,0),b.quat(-.45*q+speed*max(0,cos(phase)),0,0)])
        return vals
    b.export(out/('mire_arachnid.glb' if spider else 'blight_wolf.glb'),sampler=sample)

for key in ['risen_skeleton','plague_ghoul','crypt_lich','thorn_stalker','blood_priestess','crimson_choir_inquisitor','boss_warden_malakor','boss_matriarch_vespera']:flesh(key)
beast(True);beast(False)
