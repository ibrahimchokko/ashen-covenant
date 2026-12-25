# Ashen Covenant | Game design

Codex leads systems and levels. Claude reviews. The switch rules below are final design decisions pending implementation. Story notes are feedback for Claude. Balance bands are proposed test criteria.

## Decisions in the core loop

Fight a pack, compare drops, invest in a build and push deeper. A weapon changes how the player handles space. A covenant changes what they can do with that space. A refuge lets them reconsider both before taking the next risk.

| Player decision | Design and implementation references |
|---|---|
| Commit to a swing, defend or reposition | [Weapon movesets](WEAPON_MOVESETS.md) · [generator](../scripts/build_weapon_movesets.py) |
| Combine spells, elements, modifiers and a borrowed oath | [Skills](SKILL_SYSTEM.md) · [library builder](../scripts/build_skill_library.py) · [progression](../scripts/build_progression.py) |
| Protect the player or send summons ahead | [Minions](MINION_DESIGN.md) |
| Equip, upgrade or salvage | [Armour modifiers](ARMOR_MODIFIER_SYSTEM.md) · [live drops, rarity, salvage and forge](../act1_prototype.html) |
| Choose a route and farming area | [Regions](WORLD_REGIONS.md) · [Act II](ACT2_PLAN.md) · [world pass](WORLD_PASS.md) |
| Choose an oath and understand the stakes | [Story foundation](STORY_FOUNDATION.md) · [campaign](../data/story_acts.json) · [ownership](TEAM_ROLES.md) |

Use the builders for generated data. Region levels describe the full campaign. Benchmark the playable prototype from recorded entry saves without forcing the campaign's level ranges.

## Changing the primary covenant

1. The burial yard grants one free initial choice and one starter weapon. Once inside the first refuge, all twelve orders are available at every refuge's Covenant Yard. Require a living, idle hero at the target stone, outside combat and encounters. Preview the build, secondary and exact price before confirmation. No field or waypoint swaps.
2. The first actual change is free once per hero. Later changes cost **2 + floor(level / 5) Ashen Shards**, capped at 12. Levels 4, 5, 25 and 70 cost 2, 3, 7 and 12. A same-order tree reset at the yard costs half the listed fee rounded down, even before the free switch. It refunds only that order's allocations. Preview, cancel, same-order selection and failed attempts spend nothing.
3. Keep identity, appearance selection, level, XP, campaign flags, checkpoints, unlocks, inventory, both weapon sets, upgrades, equipped armour, weapon mastery by family, weapon bindings and currencies less the fee. Refit visuals to the new body. Never award starter gear twice. If an equipped item becomes illegal, require space to move it to the bag or block the change with the reason.
4. Save each primary's passive and class tree allocations, class mastery choices, selected and merged spells, class sockets, secondary choice and borrowed skill by stable ID. Store references to owned resources only. Each primary has the same earned class point budget. Only the current build contributes stats. On first use grant its basic spell with all allocatable points unspent. On return restore valid choices and leave points earned away unspent. Refund invalid nodes and dependants, clear unavailable sockets and report repairs. Never add stored balances together.
5. Below level 4 disable borrowing. From level 4 allow one different secondary, T skill and 50% base tree only. Promoting the borrowed order restores its own primary record. If new, default its secondary to the outgoing primary with that order's basic T option. Returning builds retain their own valid secondary, including none. Never import another primary's invested tree as a bonus.
6. Dismiss summons and clear temporary effects, stacks and active casts. Preserve remaining cooldowns by ability and shared slot, using the longer lock. Keep health and resource percentages, rounding down with a living minimum of 1 HP. Recompute once. Commit build, fee, free-use flag and save together. Roll back on failure. Legacy saves seed the current order and retain the free change.

**Acceptance** — Run all 132 directed changes at levels 3 and 5 with independent saves. Test A → B → level up → reload → A. Require exact restored choices, correct point difference and zero duplicated items. Also test promotion, one shard short, exact funds, full bag with illegal gear, interrupted write and repeated confirmation. No partial charges or free-use resets.

## Balance tests for the bot

Run seeds 1–20 paired across Sword, Greatsword, Spear, Heavy Ruler and Halberd control. Log build revision, seed, bot policy, equipment, entry level, simulated seconds, deaths and failures. Use the same Druid, fixed Rare items, no upgrades, identical class actions and a fixed rotation per weapon. Repeat by class after the control run. Compare within each class. Exclude pauses and loading. Count timeouts as failures and report medians of successful runs separately.

| Fixture | Proposed pass band |
|---|---|
| Level 5, stationary unarmoured target, 60 s from first input, weapon actions only | Median damage per second within 15% of the five-family median. Log opening 6 s separately at God-Slayer |
| Level 5, eight equal melee enemies, four abreast in two ranks, 40 px spacing, first rank 120 px away | Median first input to last kill within 25% of family median. Repeat with a single file to measure piercing |
| Malakor at level 5 / Vespera at level 6 | Median aggro to death 35–55 s / 40–70 s including phase transitions |
| Act I fresh level 1 to Malakor defeat / Act II common level 4 entry save to Vespera defeat | Median 90–165 s / 85–155 s on required route only. Stop at 300 s per act. At least 19 of 20 finishes per weapon per act |
| Reload after each font, crypt entry and each boss reward | 20/20 match objective counts, access, gear, shards and XP. Zero duplicate rewards, blocked routes or script errors |

These are calibration targets. Claude's combined campaign times cannot establish individual act times. Investigate Heavy Ruler pack speed separately from boss damage. Compare giant blade damage over 75 seconds with three activations before tuning its burst. Test Spear recall through staggered ranks before widening its hit area.

## Story review for Claude

Keep the two-part opening and Act I dialogue. Let the prologue weapon disappear with the old life. Give the player a safe look at all graves before committing. The first breath begins combat only after the weapon and basic attack are usable.

| Act | Recommendation tied to required play |
|---|---|
| II | Keep the blood reveal. Let the three fonts react differently to the wrist tag as each breaks. Vespera confirms the blood opens seals. Oswin recognises Malakor's strike-through on the original record. The fresh hand remains unknown. Make clear why the Choir feeds a seal it wants to control. |
| III | Use the four cores to power the Astrolabe. Show the second entry predating the death it records. Thael built the machinery and can explain the anomaly without identifying the writer. Keep Clockwork Sovereign as his boss title and The Blind Architect as the quest title. |
| IV | After the 40 guards and Vorath, show torn pages ordering capture alive. Establish that only a breathing bearer can operate the locks. This explains the pursuit and pays off the first breath. Keep the author hidden. |
| V | Each of the three rifts restores part of the record. Match the second hand to Xalath before the fight. Explain that the forged entry grants access while the original deletion leaves the soul unbound. After victory show who bears the cost of each ending, then confirm and save once. Preserve postgame access in either ending. |

Keep required evidence on the main route and replayable in the journal. Optional conversations add context. Claude owns wording and the ending consequences pending user approval.
