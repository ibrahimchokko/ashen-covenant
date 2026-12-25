import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "data" / "armors.json"

RARITIES = [
    ("basic",      1,  12,  30,   2,   80),
    ("common",     2,  24,  55,   6,  220),
    ("uncommon",   3,  42,  95,  18,  600),
    ("unique",     4,  72, 160,  55, 1900),
    ("legendary",  5, 118, 260, 160, 5500),
    ("myth-grade", 6, 185, 420, 440, 14000),
    ("god-slayer", 7, 300, 720, 1200, 39000)
]

SLOTS = ["Chestplate", "Helm", "Gauntlets", "Greaves", "Cloak", "Set Ring"]
SOURCES = [
    ("The Thirst Codex", ["Shadow Cloak", "Beast-Hide Plate", "Blood-Crystal Vest", "Demon-Tier Carapace", "God-Slayer Armor"]),
    ("The Moonrage Codex", ["Underdog Leather", "Moon-Fur Mantle", "Altered-Weave Brigandine", "Alpha-Pack Mail", "Fenrir Warplate"]),
    ("Seer's Eye", ["Veyra Initiate Robe", "Ocular Silk Mantle", "Seven-Element Scale", "Tribulation Aegis", "Ninth-Eye Sovereign Plate"]),
    ("The Rite Codex", ["Nightwarden Trenchcoat", "Greyhaven Wool Overcoat", "Ascendant Mystical Vest", "Silver-Knight Fullplate", "Hollowcrown Ash-Mist Mantle"]),
    ("The Ember Codex", ["Kessmar Silk Robe", "Duskstone-Iron Cuirass", "Qinglian Alchemist Vest", "Ember-Lord Wing Armor", "Tou-She Flame Emperor Mail"]),
    ("The Core Codex", ["Lysmere Apprentice Coat", "Wyrmhide Armor", "Adamant Forgemaster Plate", "Pure Duskiron Battlegear", "Aurelane Tower-Core Armor"])
]
ELEMENTS = ["water", "fire", "air", "earth", "lightning", "metal", "wood"]

def main():
    armors = []
    idx = 0
    # 7 rarities * 12 armors = 84 standalone armors (packed into 2 8x8 atlases)
    for rar, tier_ord, arm_base, hp_base, gp_base, sc_base in RARITIES:
        for k in range(12):
            idx += 1
            src, bases = SOURCES[(k + tier_ord) % len(SOURCES)]
            slot = SLOTS[k % len(SLOTS)]
            elem = ELEMENTS[(k + tier_ord) % len(ELEMENTS)]
            base_name = bases[min(len(bases)-1, (tier_ord - 1) // 1)]
            if tier_ord >= 6 and src == "The Thirst Codex" and slot == "Chestplate":
                name = "God Slayer Armor (Thirst Celestial Plate)"
            elif tier_ord >= 5 and src == "The Core Codex" and slot == "Chestplate":
                name = "Wyrmhide Duskiron Armor (Core)"
            else:
                name = f"{base_name} — {slot} ({elem.title()})"
            slot_idx = idx - 1
            atlas_num = 1 if slot_idx < 64 else 2
            local_slot = slot_idx % 64
            col = local_slot % 8
            row = local_slot // 8
            armors.append({
                "id": f"arm_{rar.replace('-', '_')}_{idx:03d}",
                "name": name,
                "rarity": rar,
                "slot": slot,
                "sourceWork": src,
                "element": elem,
                "stats": {
                    "armor": arm_base + (k % 4) * (tier_ord * 3),
                    "bonusHp": hp_base + (k % 5) * (tier_ord * 12),
                    "elementalResistPct": min(45, tier_ord * 5 + (k % 3) * 2)
                },
                "price": { "goldPounds": gp_base + k * tier_ord, "systemCredits": sc_base + k * tier_ord * 30 },
                "unlockChapter": min(7, tier_ord),
                "uniqueEffects": [
                    f"+{tier_ord * 4}% {elem.title()} Resistance & Skill Mitigation",
                    f"Set Synergy ({src}): +{(tier_ord * 3)}% resource regen when 3+ pieces equipped"
                ],
                "spriteAtlas": {
                    "atlas": f"assets/armors/atlas_armors_{atlas_num}.png",
                    "index": local_slot,
                    "col": col,
                    "row": row,
                    "x": col * 64,
                    "y": row * 64,
                    "w": 64,
                    "h": 64
                }
            })

    payload = {
        "version": "1.0.0",
        "title": "Six-Realm Armors & Mystical Sets Catalog",
        "totalArmors": len(armors),
        "armors": armors
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Wrote {len(armors)} armors to {OUT_PATH}")

if __name__ == "__main__":
    main()
