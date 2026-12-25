# Minions

## Roles

Pactbinder summons temporary bonded allies. A durable sentinel guards its owner, a stalker pursues a marked target, and a familiar delivers ranged spell effects. Gravecaller raises temporary echoes from defeated enemies. A bone guard intercepts threats, a revenant pursues targets, and a grave wisp casts from a safe distance. Use generic original designs and existing elemental effects.

## Behavior

Each minion has an owner, target, lifetime, health and leash radius. Follow when idle or outside engagement range. Attack a valid marked target first, otherwise choose a nearby hostile within the leash. Guard stays near the owner and intercepts threats approaching them. Return to follow when the target dies or leaves the leash. Despawn on expiry, death or owner death. Use a short retarget delay to avoid oscillation.

## Scaling

Start with per-type base health and damage, scaled by owner level and applicable spell damage. Give minions their own attack interval and movement speed. Snapshot offensive stats at summon time. Cap active minions per owner and replace the oldest when the cap is reached. Tune caps and lifetimes against direct casting damage in playtests.

## Merged spells and modifiers

Resolve a merged spell in order. If its first part summons a minion, the second part triggers at the summon location at the existing merged damage coefficient. If the second part summons, create it at the first part's impact location. Avoid recursive summons from triggered effects.

Apply eligible damage, duration and area modifiers to the minion's attacks or lifetime as appropriate. Multiply can add a summon only within the cap. Echo repeats the summon once subject to that cap. Element infusion applies the element and status to minion hits. Leech and detonation credit the owner and trigger only from qualifying minion hits. Charge cost and cooldown once at cast time. Keep trigger effects bounded and define unsupported modifiers explicitly in the skill UI.
