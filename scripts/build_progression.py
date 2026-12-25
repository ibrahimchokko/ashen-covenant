"""Builds data/progression.json: the 12 Ashen Covenant classes, their passive trees (base tree + 3 masteries each),
and a specialization tree for every skill (14 weapon skills + 12 class skills). The game reads this file at start."""
import json, sys, os
root = sys.argv[1] if len(sys.argv) > 1 else '.'
base = {c['id']: c for c in json.load(open(os.path.join(root,'data','classes.json'), encoding='utf-8'))['classes']}
WS = json.load(open(os.path.join(root,'data','weapon_skillsets.json'), encoding='utf-8'))['families']

STATS = {  # what each passive stat key does in game
 "hpPct":"% maximum health", "dmgPct":"% damage", "armor":"flat armor", "aspdPct":"% attack speed", "speedPct":"% movement speed",
 "critPct":"% crit chance (absolute)", "leechPct":"% of damage healed", "regenPct":"% resource regeneration", "resMax":"flat maximum resource",
 "cdrPct":"% cooldown recovery speed", "skillDmgPct":"% skill damage", "potionPct":"% potion healing", "kbPct":"% knockback dealt"}

def node(id, name, stat, per, maxp, desc=None, req=0):
    return dict(id=id, name=name, stat=stat, perPoint=per, maxPoints=maxp, requiresPointsInTree=req,
                description=desc or f"+{per} {STATS[stat]} per point")

# class: (name, title, blurb, resourceName, favored, classSkill, baseTheme[6], masteries[3])
C = {
 "paladin": ("Sunblade Warden","Shield of the Border Watch","Heavily armored frontline fighter. Starts with a halberd.","Zeal","halberd",
   dict(name="Dawnbreak Charge", mechanic="dash_strike", cost=30, cooldown=7, params=dict(distance=230,width=60,dmgMult=2.0,endRadius=110,iFrames=0.3)),
   [("Steadfast","armor",3,5),("Oathbound Vigor","hpPct",3,5),("Righteous Arm","dmgPct",3,5),("Watchfire Zeal","regenPct",5,3),("Shield Discipline","armor",4,3),("Dawn's Resolve","potionPct",10,3)],
   [("Bulwark","An unbreakable wall of plate that protects allies.", [("hpPct",4),("armor",5),("kbPct",10),("potionPct",10),("hpPct",6)]),
    ("Dawnblade","Sun-blessed offence: radiant strikes and burning skills.", [("dmgPct",4),("skillDmgPct",5),("critPct",2),("dmgPct",5),("skillDmgPct",8)]),
    ("Oathkeeper","Zealous vows that feed resource and cooldowns.", [("regenPct",8),("cdrPct",4),("resMax",10),("cdrPct",5),("skillDmgPct",6)])]),
 "ranger": ("Ashfall Ranger","Scout of the Burned Pines","Fast and fragile skirmisher. Starts with a bow.","Focus","bow",
   dict(name="Arrow Rain", mechanic="rain", cost=30, cooldown=7, params=dict(radius=120,duration=1.8,ticks=6,dmgMult=0.8,delay=0.3,color="#ffe08a")),
   [("Fleet Foot","speedPct",3,5),("Keen Eye","critPct",2,5),("Steady Draw","aspdPct",3,5),("Trailcraft","regenPct",5,3),("Hide Armor","armor",2,3),("Forager","potionPct",10,3)],
   [("Pathfinder","Constant motion: speed, evasion and kiting.", [("speedPct",4),("aspdPct",4),("armor",3),("speedPct",5),("aspdPct",6)]),
    ("Deadeye","Lethal precision with critical strikes.", [("critPct",3),("dmgPct",4),("critPct",3),("dmgPct",5),("critPct",5)]),
    ("Beastwarden","Survives in the wild and steals life from prey.", [("leechPct",1),("hpPct",4),("regenPct",8),("leechPct",1),("hpPct",6)])]),
 "sorceress": ("Storm Adept","Runaway of the Shattered Conclave","Glass-cannon caster with a deep mana pool. Starts with a staff.","Mana","staff",
   dict(name="Static Nova", mechanic="nova", cost=30, cooldown=7, params=dict(radius=150,dmgMult=1.8,knockback=60)),
   [("Mana Well","resMax",10,5),("Arcane Edge","skillDmgPct",4,5),("Quickened Mind","cdrPct",3,5),("Flow","regenPct",6,3),("Ward Silk","armor",2,3),("Focus","critPct",2,3)],
   [("Tempest","Lightning and storms: chaining, area damage.", [("skillDmgPct",5),("cdrPct",4),("skillDmgPct",5),("critPct",2),("skillDmgPct",8)]),
    ("Spellblade","Melee spellcasting: hits restore mana.", [("dmgPct",4),("aspdPct",4),("regenPct",8),("armor",4),("dmgPct",6)]),
    ("Archmage","A huge mana pool and powerful spells.", [("resMax",15),("regenPct",10),("skillDmgPct",4),("resMax",20),("skillDmgPct",8)])]),
 "blood_mage": ("Hemomancer","Heir of the Scarlet Grimoire","Spends life for power and heals through damage. Starts with claws.","Blood","claws",
   dict(name="Sanguine Surge", mechanic="frenzy", cost=25, cooldown=10, params=dict(duration=5,aspdMult=1.4,leechPct=10,moveMult=1.1)),
   [("Thick Blood","hpPct",3,5),("Crimson Thirst","leechPct",1,5),("Vein Strength","dmgPct",3,5),("Clotting","armor",2,3),("Blood Reserve","resMax",10,3),("Pulse","aspdPct",3,3)],
   [("Sanguinarch","Commands blood magic and drains enemies.", [("leechPct",1),("skillDmgPct",5),("leechPct",1),("skillDmgPct",6),("hpPct",6)]),
    ("Nightstalker","A shadowy predator built on speed and crits.", [("speedPct",4),("critPct",3),("aspdPct",4),("critPct",3),("dmgPct",6)]),
    ("Crimson Knight","A blood-armored brawler.", [("armor",5),("hpPct",5),("dmgPct",4),("armor",6),("hpPct",8)])]),
 "druid": ("Moonwarden","Keeper of the Full-Moon Grove","Shapeshifting hunter of beasts and moonlight. Starts with a spear.","Lunar","spear",
   dict(name="Moonpounce", mechanic="leap_slam", cost=28, cooldown=6, params=dict(maxDistance=280,radius=110,dmgMult=2.2,airTime=0.3,knockback=50)),
   [("Wild Hide","armor",3,5),("Pack Vigor","hpPct",3,5),("Fang","dmgPct",3,5),("Moon Tide","regenPct",5,3),("Prowl","speedPct",3,3),("Savage Instinct","critPct",2,3)],
   [("Werebeast","Transforms into fury: attack speed and lifesteal.", [("aspdPct",5),("leechPct",1),("dmgPct",4),("aspdPct",5),("leechPct",2)]),
    ("Grovekeeper","Moon and nature magic.", [("skillDmgPct",5),("regenPct",8),("cdrPct",4),("skillDmgPct",6),("resMax",15)]),
    ("Packlord","Tough alpha who leads from the front.", [("hpPct",5),("armor",5),("kbPct",15),("hpPct",5),("armor",8)])]),
 "marauder": ("Ironclad Marauder","Breaker of Shield Walls","Slow, brutal two-handed fighter. Starts with a greatsword.","Rage","greatsword",
   dict(name="War Stomp", mechanic="nova", cost=26, cooldown=6, params=dict(radius=160,dmgMult=2.0,knockback=100)),
   [("Iron Hide","armor",4,5),("Brute Force","dmgPct",4,5),("Endurance","hpPct",3,5),("Bloodlust","leechPct",1,3),("Heavy Swing","kbPct",10,3),("Battle Rage","regenPct",5,3)],
   [("Juggernaut","Unstoppable: armor and health.", [("armor",6),("hpPct",5),("armor",6),("kbPct",15),("hpPct",8)]),
    ("Berserker","Reckless speed and lifesteal.", [("aspdPct",5),("leechPct",1),("dmgPct",5),("aspdPct",5),("leechPct",2)]),
    ("Warlord","Commanding skill damage and cooldowns.", [("skillDmgPct",5),("cdrPct",4),("skillDmgPct",5),("regenPct",8),("cdrPct",6)])]),
 "occultist": ("Fogseer","Reader of the Grey Mist","Illusionist who blinks between foes. Starts with a wand.","Insight","wand",
   dict(name="Fog Step", mechanic="blink_strike", cost=22, cooldown=5, params=dict(range=380,hits=3,dmgMult=1.2,iFrames=0.6)),
   [("Veiled Mind","resMax",10,5),("Whispers","skillDmgPct",4,5),("Misdirection","speedPct",3,5),("Insight Flow","regenPct",6,3),("Mist Ward","armor",2,3),("Omen","critPct",2,3)],
   [("Seer","Precognition: crits and cooldowns.", [("critPct",3),("cdrPct",4),("critPct",3),("cdrPct",4),("skillDmgPct",8)]),
    ("Mistwalker","Never where the enemy expects: speed and evasion.", [("speedPct",5),("armor",4),("speedPct",5),("aspdPct",5),("dmgPct",6)]),
    ("Puppeteer","Bends minds; spells hit harder.", [("skillDmgPct",6),("resMax",15),("skillDmgPct",6),("regenPct",10),("skillDmgPct",8)])]),
 "necromancer": ("Gravecaller","Consul of the Pale Gate","Death mage who is protected by bone and spirits. Starts with a relic.","Souls","artifact",
   dict(name="Bone Ward", mechanic="orbit", cost=30, cooldown=9, params=dict(count=3,radius=80,duration=6,dmgMult=0.9,hitInterval=0.4,spinSpeed=3.0)),
   [("Grave Chill","skillDmgPct",4,5),("Bone Armor","armor",3,5),("Soul Well","resMax",10,5),("Deathly Pallor","hpPct",3,3),("Siphon","leechPct",1,3),("Eternal","regenPct",5,3)],
   [("Lich","Pure death magic.", [("skillDmgPct",6),("resMax",15),("skillDmgPct",6),("critPct",3),("skillDmgPct",8)]),
    ("Bonewright","Armored in bone.", [("armor",6),("hpPct",5),("armor",6),("kbPct",15),("hpPct",8)]),
    ("Soul Reaper","Harvests life from the fallen.", [("leechPct",1),("dmgPct",4),("leechPct",1),("aspdPct",5),("leechPct",2)])]),
 "assassin": ("Veilblade","Phantom of the Shadow Court","Crit-focused hit-and-run killer. Starts with daggers.","Shadow","daggers",
   dict(name="Veil Rush", mechanic="dash_strike", cost=20, cooldown=4, params=dict(distance=260,width=40,dmgMult=1.6,endRadius=0,iFrames=0.4)),
   [("Lethality","critPct",2,5),("Quickness","aspdPct",3,5),("Shadow Step","speedPct",3,5),("Cutthroat","dmgPct",3,5),("Evasion","armor",2,3),("Patience","regenPct",5,3)],
   [("Shadowdancer","Constant blinking and speed.", [("speedPct",5),("cdrPct",4),("aspdPct",5),("cdrPct",5),("speedPct",6)]),
    ("Executioner","Massive critical strikes.", [("critPct",3),("dmgPct",5),("critPct",3),("dmgPct",5),("critPct",5)]),
    ("Venomancer","Poisons that keep you alive.", [("leechPct",1),("skillDmgPct",5),("leechPct",1),("hpPct",5),("skillDmgPct",8)])]),
 "templar": ("Pyre Templar","Inquisitor of the Ember Rite","Fire-blessed sword knight. Starts with a sword.","Faith","sword",
   dict(name="Pyre Rain", mechanic="rain", cost=32, cooldown=8, params=dict(radius=130,duration=2.0,ticks=7,dmgMult=0.9,delay=0.4,color="#ff9a3c")),
   [("Faith Armor","armor",3,5),("Fervor","dmgPct",3,5),("Ember Soul","skillDmgPct",4,5),("Devotion","regenPct",5,3),("Vigil","hpPct",3,3),("Purge","critPct",2,3)],
   [("Inquisitor","Fire and judgement.", [("skillDmgPct",5),("critPct",2),("skillDmgPct",6),("dmgPct",4),("skillDmgPct",8)]),
    ("Crusader","Holy steel and endurance.", [("armor",5),("dmgPct",4),("hpPct",5),("armor",6),("dmgPct",6)]),
    ("Pyre Saint","Endless faith: resource and cooldowns.", [("regenPct",8),("cdrPct",4),("resMax",15),("cdrPct",5),("potionPct",20)])]),
 "mercenary": ("Powder Mercenary","Gunsmith of the Free Companies","Gunpowder fighter with recoil and blasts. Starts with a hand cannon.","Powder","firearm",
   dict(name="Powder Keg", mechanic="volley", cost=28, cooldown=6, params=dict(count=12,spreadDeg=360,speed=700,pierce=0,dmgMult=1.0,size=5,range=240,color="#ffb347")),
   [("Gunnery","dmgPct",3,5),("Quick Reload","aspdPct",3,5),("Brigandine","armor",3,5),("Powder Stores","resMax",10,3),("Steady Hand","critPct",2,3),("Field Medic","potionPct",10,3)],
   [("Gunslinger","Fast trigger and crits.", [("aspdPct",5),("critPct",2),("aspdPct",5),("critPct",3),("dmgPct",6)]),
    ("Demolitionist","Explosives and skill damage.", [("skillDmgPct",6),("kbPct",15),("skillDmgPct",6),("cdrPct",4),("skillDmgPct",8)]),
    ("Sellsword","Tough professional soldier.", [("hpPct",5),("armor",5),("leechPct",1),("hpPct",5),("armor",8)])]),
 "summoner": ("Pactbinder","Speaker of Beast and Spirit Pacts","Binds spirits to fight beside them. Starts with gauntlets.","Pact","gauntlets",
   dict(name="Spirit Lash", mechanic="chain", cost=26, cooldown=4, params=dict(jumps=5,range=240,falloff=0.85,dmgMult=2.0)),
   [("Pact Strength","skillDmgPct",4,5),("Spirit Ward","armor",3,5),("Bond","resMax",10,5),("Kinship","regenPct",5,3),("Beast Hide","hpPct",3,3),("Command","cdrPct",3,3)],
   [("Beastmaster","Fights alongside beasts: melee power.", [("dmgPct",4),("aspdPct",4),("hpPct",4),("dmgPct",5),("aspdPct",6)]),
    ("Spiritcaller","Spirit magic and cooldowns.", [("skillDmgPct",6),("cdrPct",4),("skillDmgPct",6),("regenPct",8),("cdrPct",6)]),
    ("Covenant Keeper","Protected by ancient pacts.", [("armor",5),("hpPct",5),("potionPct",15),("armor",6),("hpPct",8)])]),
}

def skill_tree(prefix, sk):
    m, P = sk["mechanic"], sk["params"]
    nodes = [
      dict(id=prefix+"_power", name="Honed "+sk["name"], target="param", key="dmgMult", op="mul", perPoint=0.10, maxPoints=5, description="+10% skill damage per point"),
      dict(id=prefix+"_cost", name="Efficient Casting", target="cost", op="mul", perPoint=-0.08, maxPoints=3, description="-8% resource cost per point"),
      dict(id=prefix+"_cd", name="Swift Recovery", target="cooldown", op="mul", perPoint=-0.08, maxPoints=3, description="-8% cooldown per point")]
    SPEC = {
     "dash_strike":[("distance",40,3,"+40 dash distance"),("width",14,3,"+14 path width")],
     "whirlwind":[("duration",0.5,3,"+0.5s spin duration"),("radius",15,3,"+15 spin radius")],
     "leap_slam":[("radius",20,3,"+20 landing radius"),("maxDistance",60,2,"+60 leap distance")],
     "volley":[("count",1,4,"+1 projectile"),("pierce",1,2,"+1 pierce")],
     "blink_strike":[("hits",1,3,"+1 strike"),("range",60,2,"+60 blink range")],
     "frenzy":[("duration",1,3,"+1s duration"),("aspdMult",0.1,3,"+10% attack speed while active")],
     "nova":[("radius",25,3,"+25 radius"),("knockback",25,2,"+25 knockback")],
     "piercing_shot":[("width",15,3,"+15 width"),("length",80,2,"+80 length")],
     "chain":[("jumps",1,3,"+1 jump"),("falloff",0.04,2,"less damage lost per jump")],
     "rain":[("ticks",2,3,"+2 strikes"),("radius",20,3,"+20 radius")],
     "orbit":[("count",1,3,"+1 orb"),("duration",1,3,"+1s duration")]}[m]
    for key, per, mx, desc in SPEC:
        if key in P: nodes.append(dict(id=f"{prefix}_{key}", name={"count":"Multishot","pierce":"Piercing","hits":"Flurry","jumps":"Arcing","ticks":"Downpour","duration":"Endurance","radius":"Wide Reach","width":"Broad Path","distance":"Long Stride","length":"Long Reach","maxDistance":"High Vault","knockback":"Concussion","aspdMult":"Bloodrush","falloff":"Conduction","range":"Far Step"}[key],
                                       target="param", key=key, op="add", perPoint=per, maxPoints=mx, description=desc+" per point", requiresPointsInTree=2))
    return dict(skillName=sk["name"], mechanic=m, nodes=nodes)

classes = {}
for cid, (name, title, blurb, resName, fav, csk, baseT, masts) in C.items():
    b = base[cid]["baseStats"]
    bt = [node(f"{cid}_b{i}", n, st, per, mx) for i, (n, st, per, mx) in enumerate(baseT)]
    ms = []
    for mi, (mname, mdesc, stats) in enumerate(masts):
        ns = [node(f"{cid}_m{mi}_{j}", f"{mname} {['I','II','III','IV','Keystone'][j]}", st, per, 3 if j < 4 else 1,
                   req=0 if j == 0 else (j*2 if j < 4 else 8)) for j, (st, per) in enumerate(stats)]
        ns[-1]["description"] = f"Keystone: +{stats[-1][1]*3} {STATS[stats[-1][0]]}"; ns[-1]["perPoint"] = stats[-1][1]*3
        ms.append(dict(id=f"{cid}_mastery{mi}", name=mname, description=mdesc, nodes=ns))
    classes[cid] = dict(id=cid, name=name, title=title, blurb=blurb,
        resource=dict(name=resName, color=base[cid]["resource"]["color"], max=b["resource"]),
        stats=dict(hp=b["hp"], armor=b["armor"], moveSpeed=b["moveSpeed"], aspdMod=round(b["attackSpeed"]/1.2, 2), crit=b["critChance"], regen=6),
        startingWeapon=fav, classSkill=csk, classSkillTree=skill_tree(cid+"_cs", csk),
        passiveTree=dict(base=bt, masteries=ms))

out = dict(version="1.0.0", title="Ashen Covenant — Progression",
  howItWorks=[
   "Each level gives 1 passive point and 1 class-skill point.",
   "Passive points go into the class Base Tree. After masteryUnlockPoints points in the base tree you choose ONE mastery (sub-class). The choice is permanent for that character.",
   "Mastery nodes need a number of points already spent in that mastery (requiresPointsInTree) before you can take them.",
   "Each weapon family has its own skill tree. Kills made while that weapon is equipped build Weapon Mastery; every killsPerWeaponPoint kills gives 1 point for that weapon's skill tree. Swapping weapons keeps each weapon's progress.",
   "Class skill trees use class-skill points earned from levels."],
  rules=dict(masteryUnlockPoints=5, killsPerWeaponPoint=8, passivePointsPerLevel=1, skillPointsPerLevel=1),
  statKeys=STATS, classes=classes,
  weaponSkillTrees={fid: skill_tree(fid, f["skill"]) for fid, f in WS.items()})
json.dump(out, open(os.path.join(root,'data','progression.json'),'w',encoding='utf-8'), indent=2, ensure_ascii=False)
n = sum(len(c['passiveTree']['base']) + sum(len(m['nodes']) for m in c['passiveTree']['masteries']) for c in classes.values())
print(len(classes), 'classes,', n, 'passive nodes,', sum(len(t['nodes']) for t in out['weaponSkillTrees'].values()) + sum(len(c['classSkillTree']['nodes']) for c in classes.values()), 'skill nodes')
