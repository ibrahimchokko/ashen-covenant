# Act II — The Sunken Ossuary

## Scope

The story source places Act II at levels 13–25. This prototype targets levels 8–14 as requested. Keep the source campaign unchanged. The Cathedral of Iron, Crimson Choir, Second Seal and High Matriarch Vespera come from story_acts.json. Area subdivisions and encounter mechanics are proposed implementation details.

## Route

Start in the Sunken Nave (2800 × 1900, levels 8–10). Place the three fonts at the coordinates in the spec, with clear paths between them. Destroying all three completes Shatter the Blood Fonts and opens the Martyr Crypt. The crypt (2600 × 1800, levels 10–12) introduces ranged pressure and a slow heavy enemy. Its exit leads to the Vein Sanctum (1800 × 1500, levels 12–14). Entering the dais encounter starts Vespera. Award completion once on defeat and unlock the next act transition.

Use the story beat as entrance narration and the source quest objectives as journal prompts. The source has no spoken dialogue for this act. Any voiced lines need separate writing and approval.

## Encounters

Reuse risen_skeleton, crypt_lich and bone_colossus with their Act I base stats. Add blood_priestess and crimson_choir_inquisitor as new archetypes using existing sprites. The spec supplies their proposed stats and behaviors. Spawn ranged units behind front lines and limit heavy units to one per pack. Keep fonts interactable through normal damage handling and show their remaining count.

Scale ordinary HP by 1 + (level − 1) × 0.09 and damage by 1 + (level − 1) × 0.06. Use the player level as Act I does. Elites retain the existing 2.6 HP and 1.4 damage multipliers. Boss HP and damage are fixed encounter values, matching the Act I boss convention.

## Vespera

The opening teaches the sector sweep and fixed line pulse. At 60% HP, add the circular ring and summon three skeletons once. At 25%, increase movement speed by 25% and retain sweep and ring. Thresholds trigger once even if a single hit crosses both. Each attack locks its geometry at windup and resolves once. Show the full windup on the ground, then clear the indicator on impact. Use the attack cooldowns in the spec and allow only one active attack at a time. Cap living summoned skeletons at three. Reset encounter state and summons on player death.

## Rewards

Each area supplies eight relative rarity weights in the order listed in rarityOrder. Filter by the existing item-level gates and renormalize before rolling. The weights govern rarity after a drop succeeds. Give the boss a guaranteed legendary item using the existing Act I reward pattern. Test clear time and rarity distribution at levels 8, 11 and 14.

## Art needed

- New boss sprite for High Matriarch Vespera, with idle, attack and defeat frames.
- Three altar/font props with intact and broken states.
- Nave, crypt and sanctum floor and wall tiles, shallow water overlays and candle props.
- Stair and dais transition markers.
- Sector, line and circle telegraph effects in the act accent color.
- Existing blood_priestess and crimson_choir_inquisitor sprites can be reused for the new archetypes.

## Regeneration

Run python scripts/build_act2_spec.py from the project root after changing the generator or story source. The generated JSON includes source text and proposed encounter data.
