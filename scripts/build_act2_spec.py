"""Generate the Act II prototype specification from the campaign story source."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
story = json.loads((root / "data/story_acts.json").read_text(encoding="utf-8-sig"))
act = next(a for a in story["acts"] if a["act"] == 2)
tiers = ["basic", "common", "uncommon", "rare", "unique", "legendary", "mythic", "god-slayer"]
areas = [
    dict(id="sunken_nave", name="Sunken Nave", levels=[8, 10], size=[2800, 1900],
         entry=[180, 950], exit=[2650, 950],
         pois=[dict(id="font_west", pos=[850, 480]), dict(id="font_center", pos=[1450, 1250]),
               dict(id="font_east", pos=[2150, 600])],
         roster=["risen_skeleton", "blood_priestess", "crimson_choir_inquisitor"],
         lootWeights=[24, 32, 24, 13, 5, 1.7, 0.28, 0.02]),
    dict(id="martyr_crypt", name="Martyr Crypt", levels=[10, 12], size=[2600, 1800],
         entry=[180, 900], exit=[2450, 900],
         pois=[dict(id="crypt_stairs", pos=[2400, 900])],
         roster=["risen_skeleton", "crypt_lich", "bone_colossus", "crimson_choir_inquisitor"],
         lootWeights=[18, 28, 26, 17, 7, 3.5, 0.45, 0.05]),
    dict(id="vein_sanctum", name="Vein Sanctum", levels=[12, 14], size=[1800, 1500],
         entry=[180, 750], exit=[1550, 750],
         pois=[dict(id="vespera_dais", pos=[1200, 750])],
         roster=["risen_skeleton", "blood_priestess"],
         lootWeights=[12, 24, 27, 22, 9, 5, 0.9, 0.1])
]
enemies = [
    dict(id="risen_skeleton", hp=55, dmg=11, speed=105, range=42, xp=14, behavior="Skirmish and close for a short strike."),
    dict(id="crypt_lich", hp=110, dmg=24, speed=90, range=245, xp=30, behavior="Maintain range and cast visible projectiles."),
    dict(id="bone_colossus", hp=225, dmg=35, speed=72, range=56, xp=48, behavior="Approach slowly and wind up a close sweep."),
    dict(id="blood_priestess", hp=95, dmg=19, speed=95, range=220, xp=26, behavior="Keep distance and cast a slow aimed pulse.", newArchetype=True),
    dict(id="crimson_choir_inquisitor", hp=125, dmg=23, speed=110, range=60, xp=32, behavior="Approach, pause and strike in a frontal arc.", newArchetype=True)
]
for enemy in enemies:
    enemy["sprite"] = f"assets/enemies/sprites/{enemy['id']}.png"
    enemy.setdefault("newArchetype", False)
spec = dict(version="1.0.0", id=act["id"], name=act["name"],
    sourceLevelRange=act["levelRange"], prototypeLevelRange=[8, 14],
    biome=act["biome"], palette=act["palette"], factions=act["factions"],
    scaling=dict(referenceLevel=1, hpPerLevel=0.09, damagePerLevel=0.06,
                 eliteHpMultiplier=2.6, eliteDamageMultiplier=1.4,
                 formula="base * (1 + (level - 1) * rate)"),
    areas=areas, enemies=enemies, rarityOrder=tiers,
    lootRules="Weights sum to 100 per area. Apply existing item-level rarity gates and renormalize eligible weights.",
    quests=[
        dict(**act["quests"][0], steps=[dict(type="destroy", area="sunken_nave",
             targets=["font_west", "font_center", "font_east"], required=3)],
             completionUnlock="martyr_crypt"),
        dict(**act["quests"][1], requires="q2_chalice",
             steps=[dict(type="enter", area="vein_sanctum"),
                    dict(type="defeat", target=act["bossId"])])
    ],
    boss=dict(id=act["bossId"], name="High Matriarch Vespera", spriteProposal="new boss art",
        hp=1800, dmg=55, speed=90, range=70, xp=650, scale=1.65,
        phases=[dict(id="opening", aboveHpFraction=0.60, attacks=["sweep", "pulse"]),
                dict(id="chorus", aboveHpFraction=0.25, attacks=["sweep", "pulse", "ring"], summonOnce=3),
                dict(id="final", aboveHpFraction=0, attacks=["sweep", "ring"], speedMultiplier=1.25)],
        attacks=[
            dict(id="sweep", shape="sector", windup=0.8, radius=110, arcDegrees=100, damageMultiplier=1.2, cooldown=2.4, telegraph="Ground sector locks facing at windup."),
            dict(id="pulse", shape="line", windup=1.0, length=340, width=48, damageMultiplier=1.0, cooldown=3.2, telegraph="Show a fixed line before the pulse."),
            dict(id="ring", shape="circle", windup=1.2, radius=145, damageMultiplier=1.5, cooldown=5.0, telegraph="Fill the danger circle before impact.")
        ], summonType="risen_skeleton", summonAliveCap=3),
    storyBeats=dict(entrance=act["storyBeat"], questPrompts=[q["objective"] for q in act["quests"]],
                    dialogueMode="Narration and objective text verbatim from story_acts.json; no authored spoken lines available."))
(root / "data/act2_spec.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
