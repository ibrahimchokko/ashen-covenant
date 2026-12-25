"""Ashen Covenant skill library. Builds data/skill_library.json and docs/SKILL_SYSTEM.md.

Full design: every weapon family has 5 skill forms x 8 elements, every class has 2 signature forms x 8 elements,
40 modifiers (2-3 sockets per skill), 24 fusions (special effects when two tags meet) and 132 dual-class pairings.
testPool marks the ~10% subset the prototype implements; everything else is designed but not yet playable."""
import json, os, sys, math, itertools
root = sys.argv[1] if len(sys.argv) > 1 else '.'
WS = json.load(open(os.path.join(root, 'data', 'weapon_skillsets.json'), encoding='utf-8'))['families']
PG = json.load(open(os.path.join(root, 'data', 'progression.json'), encoding='utf-8'))['classes']

ELEMENTS = {
 'physical': dict(adj='Iron',    color='#e2dcd0', status='stagger', statusText='Heavier knockback and hitstop'),
 'fire':     dict(adj='Cinder',  color='#ff8a3c', status='burn',    statusText='Burns for 45% of the hit over 3s'),
 'frost':    dict(adj='Rime',    color='#9fe3ff', status='chill',   statusText='Slows by 35% for 2s'),
 'storm':    dict(adj='Thunder', color='#ffe066', status='shock',   statusText='Takes 20% more damage for 3s'),
 'blood':    dict(adj='Crimson', color='#e0283c', status='bleed',   statusText='Bleeds for 50% of the hit over 4s; you heal from bleeding'),
 'void':     dict(adj='Hollow',  color='#a070ff', status='weaken',  statusText='Deals 25% less damage for 4s'),
 'holy':     dict(adj='Dawn',    color='#fff2b0', status='smite',   statusText='+30% damage to elites and bosses; kills heal you 3%'),
 'poison':   dict(adj='Blight',  color='#8ed65a', status='poison',  statusText='Stacking poison: 15% of the hit per second for 4s'),
}
# Per family: 5 skill forms (mechanic, noun, param overrides). Form 0 is the family's existing signature skill.
P = lambda **k: k
FORMS = {
 'sword':     [('dash_strike','Lunge',{}), ('whirlwind','Bladestorm',P(duration=1.6,radius=95,tickRate=.22,dmgMult=.55,moveMult=.7)), ('nova','Riposte Circle',P(radius=120,dmgMult=1.7,knockback=50)), ('blink_strike','Duelist Step',P(range=300,hits=2,dmgMult=1.3,iFrames=.4)), ('piercing_shot','Wave Cut',P(length=320,width=46,dmgMult=1.8,delay=.15))],
 'greatsword':[('whirlwind','Cyclone',{}), ('leap_slam','Skybreaker',P(maxDistance=260,radius=125,dmgMult=2.4,airTime=.35,knockback=80)), ('piercing_shot','Sundering Wave',P(length=380,width=70,dmgMult=2.1,delay=.3)), ('nova','Earthsplitter',P(radius=150,dmgMult=2.0,knockback=90)), ('dash_strike','Juggernaut Rush',P(distance=200,width=80,dmgMult=2.0,endRadius=100,iFrames=.3))],
 'halberd':   [('leap_slam','Vault',{}), ('whirlwind','Reaping Circle',P(duration=1.4,radius=120,tickRate=.28,dmgMult=.65,moveMult=.6)), ('piercing_shot','Pike Wall',P(length=260,width=60,dmgMult=2.0,delay=.2)), ('nova','Hook Sweep',P(radius=140,dmgMult=1.6,knockback=-40)), ('dash_strike','Bannered Charge',P(distance=240,width=64,dmgMult=2.0,endRadius=110,iFrames=.3))],
 'spear':     [('volley','Javelin Fan',{}), ('dash_strike','Impale Rush',P(distance=260,width=40,dmgMult=2.3,endRadius=0,iFrames=.3)), ('piercing_shot','Skewer',P(length=340,width=34,dmgMult=2.4,delay=.15)), ('rain','Spear Rain',P(radius=110,duration=1.4,ticks=5,dmgMult=.8,delay=.35)), ('leap_slam','Pole Vault',P(maxDistance=300,radius=90,dmgMult=2.0,airTime=.3,knockback=40))],
 'daggers':   [('blink_strike','Shadowstep',{}), ('frenzy','Bloodlust',P(duration=4,aspdMult=1.5,leechPct=6,moveMult=1.15)), ('volley','Fan of Knives',P(count=8,spreadDeg=360,speed=760,pierce=1,dmgMult=.7,size=4,range=260)), ('orbit','Whirling Blades',P(count=4,radius=60,duration=4,dmgMult=.6,hitInterval=.3,spinSpeed=5)), ('dash_strike','Cutpurse Dash',P(distance=220,width=36,dmgMult=1.6,endRadius=0,iFrames=.4))],
 'claws':     [('frenzy','Feral Frenzy',{}), ('blink_strike','Pounce',P(range=320,hits=3,dmgMult=1.0,iFrames=.4)), ('whirlwind','Rending Spin',P(duration=1.2,radius=85,tickRate=.16,dmgMult=.45,moveMult=.9)), ('nova','Howl',P(radius=160,dmgMult=1.2,knockback=70)), ('dash_strike','Maul Rush',P(distance=200,width=50,dmgMult=1.9,endRadius=70,iFrames=.3))],
 'gauntlets': [('nova','Shockwave Punch',{}), ('dash_strike','Rocket Fist',P(distance=200,width=56,dmgMult=2.2,endRadius=90,iFrames=.3)), ('leap_slam','Meteor Drop',P(maxDistance=240,radius=120,dmgMult=2.5,airTime=.35,knockback=100)), ('frenzy','Iron Rhythm',P(duration=5,aspdMult=1.35,leechPct=4,moveMult=1.05)), ('chain','Thunder Knuckles',P(jumps=4,range=200,falloff=.85,dmgMult=1.6))],
 'cleaver':   [('piercing_shot','Fissure',{}), ('whirlwind','Butcher Spin',P(duration=1.5,radius=105,tickRate=.3,dmgMult=.75,moveMult=.55)), ('leap_slam','Guillotine',P(maxDistance=220,radius=100,dmgMult=2.8,airTime=.4,knockback=60)), ('nova','Quake',P(radius=170,dmgMult=1.8,knockback=110)), ('frenzy','Carnage',P(duration=4,aspdMult=1.3,leechPct=8,moveMult=1.0))],
 'bow':       [('volley','Multishot',{}), ('rain','Arrow Storm',P(radius=120,duration=1.8,ticks=6,dmgMult=.8,delay=.3)), ('piercing_shot','Longshot',P(length=460,width=28,dmgMult=2.4,delay=.25)), ('chain','Ricochet',P(jumps=4,range=230,falloff=.85,dmgMult=1.5)), ('orbit','Hawk Ring',P(count=2,radius=90,duration=5,dmgMult=.8,hitInterval=.45,spinSpeed=2.5))],
 'crossbow':  [('piercing_shot','Ballista Bolt',{}), ('volley','Bolt Spray',P(count=5,spreadDeg=40,speed=900,pierce=2,dmgMult=.9,size=5,range=420)), ('rain','Siege Barrage',P(radius=130,duration=1.6,ticks=5,dmgMult=1.0,delay=.45)), ('chain','Grapple Bolt',P(jumps=3,range=260,falloff=.9,dmgMult=1.7)), ('nova','Caltrop Burst',P(radius=130,dmgMult=1.3,knockback=40))],
 'firearm':   [('volley','Scattershot',{}), ('piercing_shot','Rail Slug',P(length=420,width=34,dmgMult=2.6,delay=.3)), ('nova','Powder Blast',P(radius=140,dmgMult=1.9,knockback=110)), ('rain','Grenade Barrage',P(radius=110,duration=1.2,ticks=4,dmgMult=1.2,delay=.4)), ('dash_strike','Recoil Leap',P(distance=-180,width=60,dmgMult=1.2,endRadius=0,iFrames=.4))],
 'wand':      [('chain','Arc Bolt',{}), ('volley','Spark Spray',P(count=6,spreadDeg=50,speed=700,pierce=0,dmgMult=.7,size=5,range=380)), ('orbit','Hex Orbs',P(count=3,radius=70,duration=5,dmgMult=.7,hitInterval=.35,spinSpeed=3.5)), ('nova','Pulse',P(radius=140,dmgMult=1.5,knockback=50)), ('blink_strike','Phase Hex',P(range=360,hits=2,dmgMult=1.2,iFrames=.5))],
 'staff':     [('rain','Meteor Rain',{}), ('nova','Ring of Power',P(radius=170,dmgMult=1.9,knockback=70)), ('piercing_shot','Spirit Beam',P(length=420,width=40,dmgMult=2.2,delay=.25)), ('chain','Forked Lightning',P(jumps=6,range=220,falloff=.82,dmgMult=1.6)), ('orbit','Wardstones',P(count=3,radius=85,duration=6,dmgMult=.8,hitInterval=.4,spinSpeed=2.5))],
 'artifact':  [('orbit','Relic Halo',{}), ('nova','Consecration',P(radius=150,dmgMult=1.6,knockback=40)), ('rain','Censer Smoke',P(radius=130,duration=2.4,ticks=8,dmgMult=.55,delay=.2)), ('chain','Soul Tether',P(jumps=4,range=240,falloff=.88,dmgMult=1.5)), ('frenzy','Relic Ward',P(duration=5,aspdMult=1.2,leechPct=6,moveMult=1.05))],
}
FAM_ELEMENT = {'sword':'physical','greatsword':'physical','halberd':'holy','spear':'physical','daggers':'poison','claws':'blood','gauntlets':'storm','cleaver':'physical',
               'bow':'physical','crossbow':'physical','firearm':'fire','wand':'void','staff':'fire','artifact':'holy'}
CLASS_FORMS = {  # second signature form per class (form 0 = the class skill in progression.json)
 'paladin':('nova','Aegis Burst',P(radius=140,dmgMult=1.6,knockback=80)), 'ranger':('volley','Hunter Volley',P(count=6,spreadDeg=45,speed=820,pierce=1,dmgMult=.9,size=4,range=440)),
 'sorceress':('chain','Storm Lash',P(jumps=5,range=230,falloff=.85,dmgMult=1.7)), 'blood_mage':('orbit','Blood Orbs',P(count=3,radius=70,duration=5,dmgMult=.8,hitInterval=.35,spinSpeed=3)),
 'druid':('rain','Moonfall',P(radius=130,duration=1.6,ticks=5,dmgMult=.9,delay=.35)), 'marauder':('whirlwind','Bloodspin',P(duration=1.6,radius=110,tickRate=.25,dmgMult=.7,moveMult=.7)),
 'occultist':('orbit','Fog Wisps',P(count=4,radius=75,duration=5,dmgMult=.65,hitInterval=.35,spinSpeed=3)), 'necromancer':('chain','Grave Tether',P(jumps=5,range=240,falloff=.88,dmgMult=1.5)),
 'assassin':('blink_strike','Death Mark',P(range=340,hits=3,dmgMult=1.2,iFrames=.5)), 'templar':('piercing_shot','Judgement Beam',P(length=400,width=44,dmgMult=2.2,delay=.25)),
 'mercenary':('rain','Mortar Call',P(radius=120,duration=1.4,ticks=4,dmgMult=1.3,delay=.45)), 'summoner':('orbit','Spirit Pack',P(count=3,radius=90,duration=6,dmgMult=.8,hitInterval=.4,spinSpeed=2.5)),
}
CLASS_ELEMENT = {'paladin':'holy','ranger':'physical','sorceress':'storm','blood_mage':'blood','druid':'frost','marauder':'physical','occultist':'void','necromancer':'void','assassin':'poison','templar':'fire','mercenary':'fire','summoner':'storm'}
MECH_DEFAULT_COLOR = '#ffd36b'
# test pool: forms 0..4 of each family in its native element, plus two element variants for the first 6 families -> ~10% of the library
TEST_EXTRA = {}  # element variants come from Infuse modifiers in the test build

skills = []
def add(sid, name, owner, kind, mech, params, cost, cd, elem, test, unlock, desc):
    p = dict(params); p.setdefault('color', ELEMENTS[elem]['color'])
    skills.append(dict(id=sid, name=name, owner=owner, kind=kind, mechanic=mech, element=elem, params=p, cost=cost, cooldown=cd,
                       unlockMasteryPoints=unlock, testPool=test, description=desc))
for fam, forms in FORMS.items():
    base = WS[fam]['skill']
    for fi, (mech, noun, over) in enumerate(forms):
        params = dict(base['params']) if fi == 0 else dict(over)
        cost = base['cost'] if fi == 0 else round(18 + 6*fi + (4 if mech in ('rain','leap_slam','whirlwind') else 0))
        cd = base['cooldown'] if fi == 0 else round(3 + 1.2*fi + (1.5 if mech in ('frenzy','orbit','rain') else 0), 1)
        for el, E in ELEMENTS.items():
            native = el == FAM_ELEMENT[fam]
            name = (base['name'] if fi == 0 else noun) if native else f"{E['adj']} {base['name'] if fi == 0 else noun}"
            test = native or el in TEST_EXTRA.get(fam, []) and fi < 2
            add(f"{fam}.{fi}.{el}", name, fam, 'weapon', mech, params, cost, cd, el, bool(test), fi if native else fi + 2,
                f"{WS[fam]['displayName']} skill ({mech.replace('_',' ')}). {E['statusText']}.")
for cid, C in PG.items():
    cs = C['classSkill']
    for fi, (mech, noun, params, cost, cd) in enumerate([(cs['mechanic'], cs['name'], cs['params'], cs['cost'], cs['cooldown']), (*CLASS_FORMS[cid], 28, 6)]):
        for el, E in ELEMENTS.items():
            native = el == CLASS_ELEMENT[cid]
            add(f"class.{cid}.{fi}.{el}", noun if native else f"{E['adj']} {noun}", cid, 'class', mech, params, cost, cd, el, native and fi == 0, 0 if fi == 0 else 3,
                f"{C['name']} class skill. {E['statusText']}.")

# ---- Class spellbooks: 15 spells per class (2 signature + 13 school spells), 3 schools = the class's 3 masteries.
# Any two spells of the same class can MERGE: the first fires, then the second fires from where it landed at 55%.
MECH_BASE = {
 'nova':P(radius=150,dmgMult=1.7,knockback=70), 'chain':P(jumps=5,range=230,falloff=.85,dmgMult=1.6), 'orbit':P(count=3,radius=80,duration=5,dmgMult=.75,hitInterval=.38,spinSpeed=3),
 'rain':P(radius=125,duration=1.6,ticks=5,dmgMult=.95,delay=.35), 'volley':P(count=5,spreadDeg=40,speed=820,pierce=1,dmgMult=.95,size=5,range=460),
 'piercing_shot':P(length=400,width=42,dmgMult=2.2,delay=.25), 'leap_slam':P(maxDistance=260,radius=115,dmgMult=2.3,airTime=.35,knockback=70),
 'dash_strike':P(distance=230,width=56,dmgMult=2.0,endRadius=90,iFrames=.3), 'blink_strike':P(range=330,hits=3,dmgMult=1.1,iFrames=.45),
 'whirlwind':P(duration=1.5,radius=105,tickRate=.25,dmgMult=.65,moveMult=.7), 'frenzy':P(duration=5,aspdMult=1.35,leechPct=5,moveMult=1.1)}
NOUN_BY_MECH = {'nova':['Burst','Pulse','Shockwave'],'chain':['Lash','Tether','Arc'],'orbit':['Host','Ring','Wardens'],'rain':['Fall','Storm','Downpour'],
 'volley':['Volley','Swarm','Barrage'],'piercing_shot':['Lance','Beam','Spear'],'leap_slam':['Descent','Pounce','Crash'],'dash_strike':['Rush','Charge','Surge'],
 'blink_strike':['Step','Ambush','Flicker'],'whirlwind':['Maelstrom','Cyclone','Dance'],'frenzy':['Rite','Fury','Vigil']}
SCHOOL_MECHS = [['nova','chain','orbit','rain'],['volley','piercing_shot','leap_slam','dash_strike','blink_strike'],['whirlwind','frenzy','orbit','nova']]
SCHOOL_WORDS = {
 'paladin':['Bastion','Dawn','Oath'], 'ranger':['Trail','Hawkeye','Thornhide'], 'sorceress':['Tempest','Edge','Arcane'], 'blood_mage':['Vein','Dusk','Crimson'],
 'druid':['Fang','Grove','Pack'], 'marauder':['Iron','Rage','Banner'], 'occultist':['Omen','Mist','String'], 'necromancer':['Lich','Bone','Reaper'],
 'assassin':['Shade','Verdict','Venom'], 'templar':['Writ','Crusade','Pyre'], 'mercenary':['Pistol','Blast','Coin'], 'summoner':['Beast','Spirit','Covenant']}
MERGE_TEST = 3
spellbook = {}
for cid, C in PG.items():
    masteries = [m['name'] for m in C['passiveTree']['masteries']]
    forms = [(C['classSkill']['mechanic'], C['classSkill']['name'], C['classSkill']['params'], 'signature'), (CLASS_FORMS[cid][0], CLASS_FORMS[cid][1], CLASS_FORMS[cid][2], 'signature')]
    k = 0
    for si, mechs in enumerate(SCHOOL_MECHS):
        for j, mech in enumerate(mechs):
            if len(forms) >= 15: break
            name = f"{SCHOOL_WORDS[cid][si]} {NOUN_BY_MECH[mech][(si + j) % 3]}"
            if cid == 'summoner' and mech in ('orbit','frenzy'): name += ' Pact'
            forms.append((mech, name, MECH_BASE[mech], masteries[si])); k += 1
    forms = forms[:15]
    for fi, (mech, name, params, school) in enumerate(forms[2:], start=2):
        for el, E in ELEMENTS.items():
            native = el == CLASS_ELEMENT[cid]
            add(f"class.{cid}.{fi}.{el}", name if native else f"{E['adj']} {name}", cid, 'class', mech, params, 20 + 3*(fi % 5), round(4 + .6*(fi % 6), 1), el,
                native and fi < 6, 2 + fi // 3, f"{C['name']} · {school} school spell ({mech.replace('_',' ')}). {E['statusText']}.")
            skills[-1]['school'] = school
    n_merge = 0
    for a in range(15):
        for b in range(15):
            if a >= b: continue
            for el, E in ELEMENTS.items():
                native = el == CLASS_ELEMENT[cid]
                A, B = forms[a], forms[b]
                skills.append(dict(id=f"merge.{cid}.{a}.{b}.{el}", name=f"{'' if native else E['adj'] + ' '}{A[1]} × {B[1]}", owner=cid, kind='merge', element=el,
                    parts=[f"class.{cid}.{a}.{CLASS_ELEMENT[cid]}" if a else None, f"class.{cid}.{b}.{CLASS_ELEMENT[cid]}"], mechanic=A[0], params={},
                    cost=0, cooldown=0, unlockMasteryPoints=6, testPool=native and n_merge < MERGE_TEST and a < 6 and b < 6,
                    description=f"Merged spell: {A[1]} fires, then {B[1]} erupts where it lands at 55% damage. Costs both, cooldown is the longer +20%. {E['statusText']}."))
                if native and a < 6 and b < 6: n_merge += 1
    spellbook[cid] = dict(spells=15*8, merges=105*8, total=15*8 + 105*8, schools=masteries)

MODS = []
def mod(id, name, cat, desc, eff, test=False, unlock=1):
    MODS.append(dict(id=id, name=name, category=cat, description=desc, effect=eff, testPool=test, unlockLevel=unlock))
mod('amplify','Amplify','power','+30% skill damage, +25% cost',dict(dmgMult=1.3,cost=1.25),True,1)
mod('quicken','Quicken','tempo','-30% cooldown, -15% damage',dict(cooldown=.7,dmgMult=.85),True,2)
mod('widen','Widen','area','+30% area, width and radius',dict(area=1.3),True,2)
mod('multiply','Multiply','count','+2 projectiles / +2 chain jumps / +3 strikes / +1 orb or hit; -10% damage',dict(count=2,dmgMult=.9),True,3)
mod('prolong','Prolong','duration','+50% duration',dict(duration=1.5),True,4)
mod('echo','Echo','trigger','The skill repeats 0.45s later at 60% damage',dict(echo=.6),True,4)
mod('leeching','Leeching','sustain','Skill hits heal you for 8% of damage',dict(leech=.08),True,5)
mod('detonate','Detonate','trigger','Enemies killed by the skill explode for 40% of the hit',dict(detonate=.4),True,5)
for el, lvl in (('fire',1),('frost',3),('storm',4),('blood',5)): mod(f'infuse_{el}', f'Infuse {el.title()}', 'element', f"Adds {el} to the skill: {ELEMENTS[el]['statusText'].lower()}", dict(element=el), True, lvl)
for el in ('physical','void','holy','poison'): mod(f'infuse_{el}', f'Infuse {el.title()}', 'element', f"Adds {el} to the skill: {ELEMENTS[el]['statusText'].lower()}", dict(element=el))
for id, name, cat, desc in [('pierce','Piercing','projectile','Projectiles pierce 2 more enemies'),('split','Splitting','projectile','Projectiles split into 3 on first hit'),
  ('homing','Seeking','projectile','Projectiles home in on enemies'),('return','Boomerang','projectile','Projectiles return to you'),('concentrate','Concentrate','area','-30% area, +35% damage'),
  ('linger','Lingering','area','Leaves a damaging zone for 3s'),('pull','Gravity','control','Pulls enemies toward the centre'),('knock','Concussive','control','+80% knockback'),
  ('stun','Stunning','control','15% chance to stun for 1s'),('crit','Executioner','power','+25% crit chance; crits vs low-health enemies deal double'),
  ('overcharge','Overcharge','power','+60% damage, double cooldown'),('thrift','Thrift','resource','-40% cost'),('refund','Refund','resource','Kills refund 30% of the cost'),
  ('haste','Momentum','tempo','After casting, +20% move speed for 3s'),('barrier','Warding','sustain','Gain a barrier of 10% max health on cast'),
  ('summon','Conjure','minion','Summons a spectral copy of your weapon for 5s'),('totem','Totem','minion','Places a totem that repeats the skill 3 times'),
  ('trap','Trap','trigger','Skill is armed as a trap that triggers on contact'),('mine','Mine','trigger','Skill becomes a mine you detonate on recast'),
  ('chainreact','Chain Reaction','trigger','Hits have 20% chance to recast at the target'),('frostbite','Frostbite','element','Chilled enemies take 15% more damage'),
  ('wildfire','Wildfire','element','Burning spreads to nearby enemies'),('conductor','Conductor','element','Shocked enemies chain 25% of hits'),('hemorrhage','Hemorrhage','element','Bleeds can stack 3 times')]:
    mod(id, name, cat, desc, {})

FUSIONS = []
def fus(a, b, name, desc, test=False): FUSIONS.append(dict(id=f'{a}+{b}', needs=[a, b], name=name, description=desc, testPool=test))
fus('fire','frost','Thermal Shock','Hits deal +35% damage to burning or chilled enemies', True)
fus('fire','storm','Plasma Arc','Hits arc to one nearby enemy for 40% damage', True)
fus('frost','storm','Glacial Storm','Hits have a 25% chance to freeze enemies for 0.6s', True)
fus('blood','fire','Boiling Blood','Burning heals you for 30% of the burn damage', True)
fus('echo','multiply','Mirror Cascade','Echo repeats at full damage', True)
fus('widen','prolong','Lingering Field','The skill leaves a field that deals its element for 3s', True)
fus('amplify','detonate','Cataclysm','Detonations are larger and deal 70%', True)
fus('quicken','leeching','Bloodrush','Every skill hit shortens this skill\'s cooldown by 0.15s', True)
for a, b, n, d in [('blood','void','Hunger','Weakened enemies bleed twice as fast'),('holy','fire','Sun Pyre','Smite kills ignite nearby enemies'),
  ('poison','blood','Rot','Poisoned enemies cannot be healed and take +20% bleed'),('void','storm','Rift','Shocked enemies are pulled together'),
  ('holy','frost','Halo of Frost','Chill also reduces enemy damage by 15%'),('poison','fire','Toxic Smoke','Burning poisoned enemies release a poison cloud'),
  ('physical','storm','Thunderclap','Staggered enemies are shocked'),('void','frost','Absolute Zero','Freezes last 1s longer on weakened enemies'),
  ('split','homing','Swarm','Split projectiles home in'),('totem','echo','Shrine','Totems repeat twice as often'),('trap','detonate','Minefield','Traps chain-detonate'),
  ('crit','amplify','Deathblow','Crits gain +40% damage'),('barrier','leeching','Sanctuary','Leech beyond full health becomes barrier'),('pull','widen','Singularity','Huge pull radius, enemies collide for damage')]:
    fus(a, b, n, d)

ADJ = {'paladin':'Sunlit','ranger':'Wild','sorceress':'Storm','blood_mage':'Scarlet','druid':'Moonbound','marauder':'Iron','occultist':'Veiled','necromancer':'Grave','assassin':'Shadow','templar':'Pyre','mercenary':'Powder','summoner':'Pact'}
NOUN = {'paladin':'Warden','ranger':'Ranger','sorceress':'Adept','blood_mage':'Hemomancer','druid':'Moonwarden','marauder':'Marauder','occultist':'Fogseer','necromancer':'Gravecaller','assassin':'Veilblade','templar':'Templar','mercenary':'Mercenary','summoner':'Pactbinder'}
DUAL = [dict(primary=a, secondary=b, title=f"{ADJ[b]} {NOUN[a]}") for a in PG for b in PG if a != b]

n_skill, n_mod = len(skills), len(MODS)
test_sk = [s for s in skills if s['testPool']]; test_mod = [m for m in MODS if m['testPool']]
combos_full = n_skill * sum(math.comb(n_mod, k) for k in range(0, 4))
for sk in skills:
    if sk['kind']=='merge' and sk['parts'][0] is None: sk['parts'][0]=f"class.{sk['owner']}.0.{CLASS_ELEMENT[sk['owner']]}"     # up to 3 modifiers per skill
combos_test = len(test_sk) * sum(math.comb(len(test_mod), k) for k in range(0, 3))  # up to 2 in the test build
import runpy
runpy.run_path(os.path.join(root, 'scripts', 'skill_text.py'))['annotate'](skills, ELEMENTS)
out = dict(version='1.0.0', title='Ashen Covenant — Skill Library',
  howItWorks=['Skills belong to weapon families (plus each class\'s signature skills). Equipping a weapon gives you that family\'s skill book.',
              'Skills unlock with weapon mastery (kills with that weapon type). Each skill has an element that applies a status effect.',
              'Each skill has modifier sockets (2 in the test build, 3 in the full game). Modifiers change numbers, add triggers or add a second element.',
              'Fusions: when a skill\'s tags (its element, infused elements and modifiers) contain both halves of a fusion, a special effect switches on.',
              'Dual Covenant: from level 4 (test) you bind a second class. You gain its class skill and can spend passive points in its base tree at 50% strength.'],
  classSpellbooks=spellbook, counts=dict(skills=n_skill, perClass={c: sum(1 for x in skills if x['owner']==c) for c in PG}, modifiers=n_mod, fusions=len(FUSIONS), dualClassPairs=len(DUAL), skillModifierCombinationsFull=combos_full,
              testSkills=len(test_sk), testModifiers=len(test_mod), testFusions=sum(f['testPool'] for f in FUSIONS), skillModifierCombinationsTest=combos_test,
              buildCombinationsFull=f"{combos_full} skill setups x {len(DUAL)} class pairings x 4 active slots"),
  elements=ELEMENTS, skills=skills, modifiers=MODS, fusions=FUSIONS, dualCovenant=dict(unlockLevelTest=4, unlockLevelFull=20, secondaryTreeEffectiveness=.5, pairs=DUAL))
json.dump(out, open(os.path.join(root, 'data', 'skill_library.json'), 'w', encoding='utf-8'), separators=(',',':'), ensure_ascii=False)

md = ['# Ashen Covenant — Skill System', '', *[f'- {x}' for x in out['howItWorks']], '', '## Size', '',
      f"- **{n_skill} skills**: {len(FORMS)} weapon families × 5 forms × 8 elements, plus per class 15 spells × 8 elements and 105 merged spell pairs × 8 elements = **960 per class**",
      '- Every skill is listed in data/skill_catalogue.csv (column in_test_build says if it is playable now).',
      f"- **{n_mod} modifiers**, **{len(FUSIONS)} fusions**, **{len(DUAL)} dual-class pairings**",
      f"- Skill + modifier setups (up to 3 modifiers): **{combos_full:,}**",
      f"- Test build (implemented now): **{len(test_sk)} skills**, {len(test_mod)} modifiers, {sum(f['testPool'] for f in FUSIONS)} fusions → **{combos_test:,}** setups", '',
      '## Elements', '', '| Element | Status |', '|---|---|'] + [f"| {k} | {v['statusText']} |" for k, v in ELEMENTS.items()] + ['', '## Modifiers', '', '| Modifier | Effect | In test build |', '|---|---|---|'] + \
     [f"| {m['name']} | {m['description']} | {'yes (level ' + str(m['unlockLevel']) + ')' if m['testPool'] else ''} |" for m in MODS] + ['', '## Fusions', '', '| Needs | Fusion | Effect | In test build |', '|---|---|---|---|'] + \
     [f"| {' + '.join(f['needs'])} | {f['name']} | {f['description']} | {'yes' if f['testPool'] else ''} |" for f in FUSIONS] + ['', '## Skills by weapon family (native element)', ''] + \
     [f"- **{WS[fam]['displayName']}**: " + ', '.join(s['name'] for s in skills if s['owner'] == fam and s['element'] == FAM_ELEMENT[fam]) + ' (each also in 7 other elements)' for fam in FORMS] + \
     ['', '## Class spellbooks', ''] + [f"- **{PG[c]['name']}** ({', '.join(b['schools'])}): " + ', '.join(x['name'] for x in skills if x['owner']==c and x['kind']=='class' and x['element']==CLASS_ELEMENT[c]) for c, b in spellbook.items()] + ['', '## Dual Covenant titles (examples)', ''] + [f"- {d['primary']} + {d['secondary']}: **{d['title']}**" for d in DUAL[:24]] + [f'- …and {len(DUAL)-24} more in data/skill_library.json']
open(os.path.join(root, 'docs', 'SKILL_SYSTEM.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(json.dumps(out['counts'], indent=1))

# Full catalogue of every designed skill (playable or not yet) as a spreadsheet-friendly CSV
import csv
with open(os.path.join(root, 'data', 'skill_catalogue.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['id','name','owner','kind','school','mechanic','element','cost','cooldown','unlock','in_test_build','description'])
    for sk in skills: w.writerow([sk['id'], sk['name'], sk['owner'], sk['kind'], sk.get('school',''), sk['mechanic'], sk['element'], sk['cost'], sk['cooldown'], sk['unlockMasteryPoints'], 'yes' if sk['testPool'] else 'designed', sk['description']])

# Small playable subset the game loads (written by Codex's split script)
import subprocess
subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'split_skill_library.py')], check=True)

