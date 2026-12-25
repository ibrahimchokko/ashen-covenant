"""Builds data/weapon_designs.json and docs/WEAPON_DESIGN_BIBLE.md — visual design reference for every
weapon family x rarity. Design-only: nothing here is wired into the game until models/images exist."""
import json, sys, os
root = sys.argv[1] if len(sys.argv) > 1 else '.'

RARITIES = [
 dict(id="basic", name="Basic", color="#8E9297", silhouette="Starter gear: crude, slightly crooked historical shape.",
      materials="Pitted iron, rough wood, rope wrap.", wear="Rust, chips, frayed wraps.", ornament="None.",
      glow="None.", vfx="None. Dull thud on hit.", deviation="0%"),
 dict(id="common", name="Common", color="#D4D7DD", silhouette="Pure historical silhouette, no fantasy deviation.",
      materials="Iron, ash wood, leather wrap, horn.", wear="Nicks, rust spots, repaired wraps.", ornament="None; maker's mark at most.",
      glow="None.", vfx="None. Plain metal sound and white hit sparks.", deviation="0%"),
 dict(id="uncommon", name="Uncommon", color="#4CAF50", silhouette="Historical shape with one functional upgrade (a spike, longer fuller, reinforced socket).",
      materials="Tempered steel, oak, dyed leather, brass fittings.", wear="Clean and maintained.", ornament="Simple engraving bands, a colored wrap.",
      glow="None. A faint green tint on the hit sparks only.", vfx="Green-tinted hit sparks.", deviation="5%"),
 dict(id="rare", name="Rare", color="#3A9BDC", silhouette="Historical shape with a refined, master-smith profile.",
      materials="Blued steel, horn, silver fittings, one small gem.", wear="Pristine.", ornament="Silver chasing, a single blue gem.",
      glow="Faint blue light around the item.", vfx="Thin blue streak on swings.", deviation="10%"),
 dict(id="unique", name="Unique", color="#E8C547", silhouette="Recognizably historical but exaggerated in one feature (oversized head, flared guard).",
      materials="Blued steel, blackwood, silver inlay, gemstone pommel.", wear="Pristine.", ornament="Etched patterns, one inset gem, faction sigil.",
      glow="Gem glows softly (gold); first runes appear.", vfx="Short gold trail on swings and projectiles.", deviation="18%"),
 dict(id="legendary", name="Legendary", color="#E6802C", silhouette="Clear fantasy reinterpretation. Must still read as its family from 20 m away.",
      materials="Gilded steel, bone, meteoric iron, relic fragments.", wear="Ancient but intact; old battle damage left on purpose.", ornament="Gold filigree, runes along the blade or limbs, hanging charms.",
      glow="Runes pulse (amber).", vfx="Amber trail, embers on hit, a ground ring on finishers.", deviation="30%"),
 dict(id="mythic", name="Mythic", color="#B35CFF", silhouette="Partly made of non-physical matter (floating parts, energy edge). Keep the core shape.",
      materials="Starmetal, crystal, void-glass, living wood.", wear="Not affected by wear.", ornament="Floating segments, orbiting glyphs.",
      glow="Strong violet core glow.", vfx="Violet particle aura while equipped; a distortion ripple on crits.", deviation="45%"),
 dict(id="god-slayer", name="God-Slayer", color="#FF2E4C", silhouette="Weapon of a fallen god. Oversized, asymmetric, cracked open to show light. Silhouette still keyed to its family.",
      materials="Divine bone, sealed godflesh-metal, molten crimson cores.", wear="Cracks leak light; the weapon looks barely contained.", ornament="A seal chain or bound halo; inscriptions of the god it killed.",
      glow="Crimson-white core, pulsing like a heartbeat.", vfx="Persistent aura, unique sound on equip, screen-edge flash on kills.", deviation="60%"),
]

F = {}
def fam(fid, name, basis, rule, subtypes, tiers):
    F[fid] = dict(displayName=name, realWorldBasis=basis, silhouetteRule=rule, subtypes=subtypes,
                  tiers={})
    six = [r for r in RARITIES if r["id"] not in ("basic", "rare")]
    for r, t in zip(six, tiers): F[fid]["tiers"][r["id"]] = dict(name=t[0], concept=t[1])
    F[fid]["tiers"]["basic"] = dict(name=f"Worn {subtypes[0].split(' (')[0]}", concept=f"Starter {name.lower()}: pitted iron and a rope-wrapped grip. What a recruit is handed on day one.")
    F[fid]["tiers"]["rare"] = dict(name=f"Master-forged {subtypes[min(2, len(subtypes)-1)].split(' (')[0]}", concept=f"A smith's best work: blued steel, silver fittings and one small blue gem. Still historical, but clearly superior.")
    F[fid]["tiers"] = {r["id"]: F[fid]["tiers"][r["id"]] for r in RARITIES}
    F[fid]["art"] = {r["id"]: f"assets/items/weapons/{fid}_{r['id']}.svg" for r in RARITIES}

fam("sword","Sword",
 "European one-handed arming swords and side-swords. Oakeshott typology sorts medieval swords by blade form: broad cutting blades (Types X–XIV) taper into stiff, diamond- or hexagonal-section thrusting blades (Types XV–XVIII).",
 "Straight double-edged blade, clear cross-guard, one-hand grip, pommel. Blade length 2.5–3× the hilt.",
 ["Type X broad cutter (Viking-age transition)","Type XIV short, wide-tapering","Type XVIII diamond-section thruster","Side-sword with finger ring","Falchion (single-edged, clipped tip)"],
 [("Garrison Arming Sword","Plain Type XII blade, wheel pommel, leather grip rewrapped many times."),
  ("Wardsman's Side-Sword","Type XVIII thruster with a finger ring and a green-dyed grip."),
  ("Moonsilver Falchion","Wide clipped-tip falchion, silver inlaid wave pattern, sapphire in the pommel."),
  ("Oath of the Broken Gate","Long Type XV blade with gilded oath-runes; the cross-guard is made of two clasped gauntlets."),
  ("Starfall Edge","The blade is half crystal; violet light runs down the fuller and the tip floats detached."),
  ("Godsplitter","A cracked divine blade, its fuller a molten crimson seam; a halo fragment is bound to the guard with chains.")])
fam("greatsword","Greatsword",
 "Two-handed longswords and war swords (Oakeshott XIIa, XIIIa, XVIIIa), plus Renaissance zweihänders with parrying lugs and a ricasso.",
 "Very long blade (wider than the character's shoulders), long two-hand grip, wide cross-guard. Silhouette reads as 'tall cross'.",
 ["Longsword (Type XVIIIa)","Zweihänder with parrying lugs","Claymore with angled quillons","Executioner's sword (blunt tip)","Flamberge (wavy blade)"],
 [("Border Longsword","Long, plain Type XIIIa blade; scabbard-worn grip."),
  ("Mercenary Zweihänder","Parrying lugs, leather-wrapped ricasso, green tassel."),
  ("Tidebreaker Claymore","Angled quillons ending in blue quatrefoils; etched wave pattern along the blade."),
  ("Executioner of Ashfall","Blunt-tipped broad blade engraved with the names of the condemned; runes glow amber when it is drawn."),
  ("Flamberge of the Void","Wavy blade with violet void-glass between the waves; the lugs orbit the ricasso."),
  ("Last Verdict","Enormous asymmetric blade of godbone, split down the middle and showing a pulsing crimson core.")])
fam("halberd","Halberd",
 "Late-medieval Swiss and German halberds: an axe blade topped by a spike, often with a rear hook, on a 1.5–1.8 m shaft. Closely related to the poleaxe (smaller axe head) and the bardiche (large blade, no spike or hook).",
 "Long shaft (about the character's height), with an axe blade, top spike and rear hook all visible. The head should be at least 25% of total length.",
 ["Swiss halberd (axe + spike + hook)","Poleaxe (hammer + axe + spike)","Bardiche (crescent blade, short shaft)","Glaive (single-edged blade on a pole)","Guisarme (hooked for dismounting)"],
 [("Watch Halberd","Plain iron head, wooden shaft with iron langets."),
  ("Reinforced Poleaxe","Hammer back, longer top spike, green cord wrap below the head."),
  ("Crescent Bardiche","Oversized crescent blade with silver etching and a sapphire set in the socket."),
  ("Skyfall Glaive","Long gilded glaive blade with runes along the spine; hanging prayer charms."),
  ("Eclipse Halberd","The axe blade is a floating crescent of violet light held in place by rings."),
  ("Throne-Breaker","Divine halberd with a ribcage-shaped head and a crimson heart-core; chains bind it to the shaft.")])
fam("spear","Spear",
 "Infantry spears, pikes, boar spears with lugs, and partisans with side blades. Spears were the most common battlefield weapon throughout history.",
 "Long thin shaft with a small, clear leaf- or diamond-shaped head. Must read as a line, not a block.",
 ["Leaf-blade spear","Boar spear with lugs","Pike (very long)","Partisan (triangular blade, side flukes)","Winged spear"],
 [("Militia Spear","Leaf-shaped iron head, rough ash shaft."),
  ("Boar Hunter","Lugs below the head and a green-wrapped grip section."),
  ("Tidewing Partisan","Triangular blade with silver side wings and a blue gem at the socket."),
  ("Lance of the First Seal","Gilded winged spear with runes spiralling up the shaft."),
  ("Starpiercer","The shaft dissolves into floating segments; the tip is pure violet light."),
  ("Deicide Pike","A god's spine used as a shaft, with a crimson cracked spearhead that leaks light.")])
fam("daggers","Daggers",
 "Paired daggers: the rondel (disc guard and pommel, thrusting), the baselard (I-shaped hilt), the stiletto (needle blade) and the misericorde (thin finishing blade).",
 "Two short blades held in reverse or forward grip. Silhouette reads at the hands; blade no longer than the forearm.",
 ["Rondel (disc guard)","Baselard (I-hilt)","Stiletto (needle)","Misericorde (thin finisher)","Kris (wavy)"],
 [("Cutpurse Pair","Plain baselards with leather-wrapped grips."),
  ("Twin Rondels","Disc guards with green enamel; blades blackened for night work."),
  ("Mercy & Malice","Paired stiletto and misericorde with silver chasing and blue gem pommels."),
  ("Veilfang Kris","Gilded wavy kris pair; runes fade in and out as the blades move."),
  ("Nightglass Needles","Violet crystal stilettos that leave afterimages."),
  ("Godsbane Fangs","Two crimson fangs taken from a fallen deity, joined by a thin chain of light.")])
fam("claws","Claws",
 "Fist-mounted blades: the Indian bagh naka (tiger claw) and the katar (H-grip push dagger), combined with beast-claw fantasy.",
 "Three to four curved blades extending past the knuckles on both hands. Silhouette makes the hands look oversized.",
 ["Bagh naka (hidden finger claws)","Katar (push dagger)","Gauntlet-mounted talons","Bone hooks"],
 [("Scavenger Hooks","Bent iron hooks strapped to leather bracers."),
  ("Tiger Claws","Bagh naka with steel talons and green-dyed straps."),
  ("Moonfang Katars","Twin katars with silver crescent guards and a blue gem in each grip."),
  ("Blood Frenzy Talons","Gilded talons with bone ridges; runes fill with red when you heal."),
  ("Wraithclaws","Violet spectral claws that extend from metal knuckles."),
  ("Hands of the Hungering God","Crimson divine claws, with veins of light running up the wearer's arms.")])
fam("gauntlets","Gauntlets",
 "Plate gauntlets (hourglass and mitten styles), cestus-style weighted fist wraps and knuckledusters.",
 "Oversized armored fists. Reads as two heavy blocks at the ends of the arms.",
 ["Hourglass gauntlet","Mitten gauntlet","Cestus (studded wraps)","Spiked knuckleduster"],
 [("Brawler's Wraps","Leather wraps with iron studs."),
  ("Mitten Gauntlets","Overlapping plate mittens with green cloth cuffs."),
  ("Earthbreaker Fists","Massive hourglass gauntlets with silver knuckle plates and a blue gem at each wrist."),
  ("Titan's Grip","Gilded gauntlets with rune-cut knuckles that glow amber on the third hit."),
  ("Gravity Knuckles","Violet floating knuckle-plates that orbit the fists."),
  ("Fists of the Fallen Colossus","Cracked divine stone-flesh gauntlets with a crimson core in each palm.")])
fam("cleaver","Cleaver",
 "Heavy single-edged chopping blades: the falchion's heaviest forms, butcher and executioner cleavers, and the dao. Fantasy slab-swords exaggerate the width.",
 "A massive, flat rectangular blade with almost no taper. Reads as a slab or door.",
 ["Butcher's cleaver","Heavy falchion","Dao (broad saber)","Fantasy slab-blade"],
 [("Butcher's Slab","Thick iron rectangle with a wrapped tang."),
  ("Gatehouse Cleaver","Riveted blade made from a portcullis bar, with green leather grip."),
  ("Moonlit Dao","Broad saber-cleaver with a silver spine and a blue gem."),
  ("Fissure Maker","Gilded slab with deep rune cuts that leak amber light."),
  ("Void Slab","Slab of violet void-glass with stars visible inside."),
  ("Altar of Ending","A god's altar-stone shaped into a blade, split by a crimson crack.")])
fam("bow","Bow",
 "Longbows (self yew), composite recurve bows and short hunting bows. Composite bows layered horn, wood and sinew.",
 "A tall curved arc with a visible string. The recurve tips are the main detail to vary.",
 ["English longbow","Composite recurve","Short hunting bow","Horse bow"],
 [("Hunter's Shortbow","Plain wooden stave with a hemp string."),
  ("Yew Longbow","Long yew self-bow with a green grip wrap."),
  ("Tidewing Recurve","Horn-and-silver recurve with a blue gem at the grip."),
  ("Oath-Bound Warbow","Gilded composite bow with runes running along the limbs."),
  ("Starstring","Violet crystal limbs; the string is a line of light."),
  ("Rib of the Sky-God","Bow made from a divine rib, strung with a crimson tendon of light.")])
fam("crossbow","Crossbow",
 "Medieval crossbows by spanning method: hand- or stirrup-drawn, goat's-foot lever, windlass (rope and pulley, highest tension) and cranequin (rack and pinion). Repeating crossbows had magazine boxes.",
 "Horizontal bow (prod) across a stock. The spanning mechanism, such as a windlass or cranequin, gives each tier its look.",
 ["Stirrup crossbow","Goat's-foot lever crossbow","Windlass arbalest","Cranequin crossbow","Repeating crossbow"],
 [("Stirrup Crossbow","Wooden stock, iron stirrup, hemp string."),
  ("Lever Arbalest","Goat's-foot lever hanging from the belt; green trim."),
  ("Cranequin Hunter","Steel prod and a geared cranequin with silver gears and a blue lens sight."),
  ("Ballista of the Watch","Gilded heavy arbalest with a windlass and runes along the prod."),
  ("Phase Repeater","Violet magazine of light-bolts; gears float beside the stock."),
  ("Godseeker Arbalest","Divine siege crossbow whose bolts are crimson spikes cut from a god's halo.")])
fam("firearm","Hand Cannon",
 "Early gunpowder weapons: the hand cannon, the matchlock arquebus (late 15th century), the costly wheellock (from about 1505), the snaphance and flintlock, and the flared blunderbuss.",
 "Short barrel with a visible flared or banded muzzle and a wooden grip. The lock mechanism is the main detail to vary.",
 ["Hand gonne","Matchlock arquebus","Wheellock pistol","Flintlock","Blunderbuss (flared muzzle)"],
 [("Hand Gonne","Iron tube on a wooden stick, lit by match cord."),
  ("Matchlock Pistol","Serpentine lock and a brass band at the muzzle."),
  ("Wheellock of the Guild","Engraved wheellock with a silver-inlaid stock and a blue powder gem."),
  ("Dragonmouth Blunderbuss","Gilded flared muzzle shaped like a dragon's jaw; runes glow when it fires."),
  ("Starpowder Pistol","Violet powder burns inside a crystal barrel."),
  ("Thunder of the Dead God","Divine cannon-pistol with a crimson core that charges between shots.")])
fam("wand","Wand",
 "Short casting focuses: carved rods, bone wands, fans and rings used as catalysts in folklore and ritual magic.",
 "Short (forearm length) with a clear glowing tip. The tip shape (crystal, claw, eye) varies by tier.",
 ["Carved rod","Bone wand","Crystal-tipped focus","War fan","Ring catalyst"],
 [("Apprentice Rod","Carved birch with a dull quartz tip."),
  ("Hexwood Wand","Spiral-carved wand with a green crystal."),
  ("Seer's Focus","Silver-capped bone wand holding a blue eye-gem."),
  ("Spellweaver's Fan","Gilded war fan whose ribs are rune-inscribed wands."),
  ("Wand of Folded Space","The tip is a violet void tear held by floating rings."),
  ("Finger of the Silent God","A divine fingerbone that points crimson light.")])
fam("staff","Staff",
 "Quarterstaves and ceremonial staves: pilgrim staffs, crozier-topped staves and rune-carved spirit staffs from folk magic.",
 "Taller than the character, with a large, readable headpiece (cage, crook, orb). The head is the main detail.",
 ["Quarterstaff","Crozier (crook top)","Caged-orb stave","Rune pole"],
 [("Pilgrim Staff","Plain ash staff with an iron ferrule."),
  ("Hedge Stave","Knotted wood with a green crystal bound in twine."),
  ("Stormcage Staff","Silver cage holding a crackling blue orb."),
  ("Spire of the Conclave","Gilded crozier with runes and a floating lens."),
  ("Nebula Stave","Violet galaxy orb held between two floating crescents."),
  ("Scepter of the Unmade God","A divine spine with a crimson sun-core caged by shattered halo shards.")])
fam("artifact","Relic",
 "Off-hand relics: reliquaries, idols, censers and talismans carried for protection or ritual.",
 "Held object about the size of the head, carried at the hip or floating nearby. Silhouette reads as a small orb, idol or box.",
 ["Reliquary box","Idol","Censer on a chain","Talisman disc"],
 [("Clay Idol","Crude fired-clay figure tied with cord."),
  ("Wardstone","Polished stone with a green rune."),
  ("Silver Reliquary","Small silver box with a window showing a blue relic shard."),
  ("Censer of the First Seal","Gilded censer swinging amber smoke and ember wisps."),
  ("Orbiting Idols","Three violet idols that circle the carrier."),
  ("Heart of a Dead God","A crimson heart in a cage of halo shards that floats beside you and beats.")])

out = dict(version="1.0.0", title="Ashen Covenant — Weapon Design Bible",
  status="Design reference. 2D placeholder art for every family and tier is in assets/items (generated by scripts/build_item_art.py); final art/models replace it later.",
  upgrades="Every weapon and armor piece can be upgraded at the forge with Ashen Shards (from salvaging). Each +1 adds 8% base damage/armor/health. Max level by rarity: Basic +4, Common +5, Uncommon +6, Rare +7, Unique +8, Legendary +9, Mythic +10, God-Slayer +12. Higher upgrades strengthen the item's glow.",
  rarityLadder=RARITIES,
  readabilityRules=[
   "Every family keeps one primary silhouette that reads at gameplay zoom; rarity changes detail, material and effects, never the family's basic shape.",
   "Colour is a secondary cue. Rarity must also be readable from glow, effects and silhouette deviation, for colour-blind players.",
   "The higher the rarity, the more the silhouette may deviate from the historical shape (see 'deviation'), but the family's defining feature must remain (e.g. a halberd always shows axe + spike).",
   "Only Unique and above emit light; Common and Uncommon read as real-world gear."],
  families=F,
  sources=[
   "https://en.wikipedia.org/wiki/Oakeshott_typology",
   "https://thearma.org/spotlight/oakeshott_typology.html",
   "https://en.wikipedia.org/wiki/Polearm",
   "https://en.wikipedia.org/wiki/Bardiche",
   "https://en.wikipedia.org/wiki/Guisarme",
   "https://en.wikipedia.org/wiki/Rondel_dagger",
   "https://myarmoury.com/feature_spot_rondel.html",
   "https://www.themcs.org/Documentation/Information/Medieval Crossbows.pdf",
   "https://www.wikipedia.org/wiki/Hagbut",
   "https://gameranx.com/features/id/5666/article/gdc-2012-the-art-of-diablo-iii/",
   "https://tvtropes.org/pmwiki/pmwiki.php/Main/ColorCodedItemTiers"])
json.dump(out, open(os.path.join(root,'data','weapon_designs.json'),'w',encoding='utf-8'), indent=2, ensure_ascii=False)

md = ["# Ashen Covenant — Weapon Design Bible", "", f"_{out['status']}_", "",
      "## Rarity ladder (weapons and armor)", "", "| Tier | Colour | Silhouette | Materials | Glow | VFX | Deviation |", "|---|---|---|---|---|---|---|"]
for r in RARITIES: md.append(f"| **{r['name']}** | `{r['color']}` | {r['silhouette']} | {r['materials']} | {r['glow']} | {r['vfx']} | {r['deviation']} |")
md += ["", "## Readability rules", ""] + [f"- {x}" for x in out["readabilityRules"]]
for fid, f in F.items():
    md += ["", f"## {f['displayName']}", "", f"**Real-world basis:** {f['realWorldBasis']}", "", f"**Silhouette rule:** {f['silhouetteRule']}", "",
           "**Sub-types to model:** " + "; ".join(f["subtypes"]), "", "| Rarity | Design | Concept |", "|---|---|---|"]
    for r in RARITIES: t = f["tiers"][r["id"]]; md.append(f"| {r['name']} | **{t['name']}** | {t['concept']} |")
md += ["", "## Sources", ""] + [f"- {s}" for s in out["sources"]]
open(os.path.join(root,'docs','WEAPON_DESIGN_BIBLE.md'),'w',encoding='utf-8').write("\n".join(md))
print(len(F), 'families x', len(RARITIES), 'rarities')
