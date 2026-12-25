# Ashen Covenant — Skill System

- Skills belong to weapon families (plus each class's signature skills). Equipping a weapon gives you that family's skill book.
- Skills unlock with weapon mastery (kills with that weapon type). Each skill has an element that applies a status effect.
- Each skill has modifier sockets (2 in the test build, 3 in the full game). Modifiers change numbers, add triggers or add a second element.
- Fusions: when a skill's tags (its element, infused elements and modifiers) contain both halves of a fusion, a special effect switches on.
- Dual Covenant: from level 4 (test) you bind a second class. You gain its class skill and can spend passive points in its base tree at 50% strength.

## Size

- **12080 skills**: 14 weapon families × 5 forms × 8 elements, plus per class 15 spells × 8 elements and 105 merged spell pairs × 8 elements = **960 per class**
- Every skill is listed in data/skill_catalogue.csv (column in_test_build says if it is playable now).
- **40 modifiers**, **22 fusions**, **132 dual-class pairings**
- Skill + modifier setups (up to 3 modifiers): **129,268,080**
- Test build (implemented now): **166 skills**, 12 modifiers, 8 fusions → **13,114** setups

## Elements

| Element | Status |
|---|---|
| physical | Heavier knockback and hitstop |
| fire | Burns for 45% of the hit over 3s |
| frost | Slows by 35% for 2s |
| storm | Takes 20% more damage for 3s |
| blood | Bleeds for 50% of the hit over 4s; you heal from bleeding |
| void | Deals 25% less damage for 4s |
| holy | +30% damage to elites and bosses; kills heal you 3% |
| poison | Stacking poison: 15% of the hit per second for 4s |

## Modifiers

| Modifier | Effect | In test build |
|---|---|---|
| Amplify | +30% skill damage, +25% cost | yes (level 1) |
| Quicken | -30% cooldown, -15% damage | yes (level 2) |
| Widen | +30% area, width and radius | yes (level 2) |
| Multiply | +2 projectiles / +2 chain jumps / +3 strikes / +1 orb or hit; -10% damage | yes (level 3) |
| Prolong | +50% duration | yes (level 4) |
| Echo | The skill repeats 0.45s later at 60% damage | yes (level 4) |
| Leeching | Skill hits heal you for 8% of damage | yes (level 5) |
| Detonate | Enemies killed by the skill explode for 40% of the hit | yes (level 5) |
| Infuse Fire | Adds fire to the skill: burns for 45% of the hit over 3s | yes (level 1) |
| Infuse Frost | Adds frost to the skill: slows by 35% for 2s | yes (level 3) |
| Infuse Storm | Adds storm to the skill: takes 20% more damage for 3s | yes (level 4) |
| Infuse Blood | Adds blood to the skill: bleeds for 50% of the hit over 4s; you heal from bleeding | yes (level 5) |
| Infuse Physical | Adds physical to the skill: heavier knockback and hitstop |  |
| Infuse Void | Adds void to the skill: deals 25% less damage for 4s |  |
| Infuse Holy | Adds holy to the skill: +30% damage to elites and bosses; kills heal you 3% |  |
| Infuse Poison | Adds poison to the skill: stacking poison: 15% of the hit per second for 4s |  |
| Piercing | Projectiles pierce 2 more enemies |  |
| Splitting | Projectiles split into 3 on first hit |  |
| Seeking | Projectiles home in on enemies |  |
| Boomerang | Projectiles return to you |  |
| Concentrate | -30% area, +35% damage |  |
| Lingering | Leaves a damaging zone for 3s |  |
| Gravity | Pulls enemies toward the centre |  |
| Concussive | +80% knockback |  |
| Stunning | 15% chance to stun for 1s |  |
| Executioner | +25% crit chance; crits vs low-health enemies deal double |  |
| Overcharge | +60% damage, double cooldown |  |
| Thrift | -40% cost |  |
| Refund | Kills refund 30% of the cost |  |
| Momentum | After casting, +20% move speed for 3s |  |
| Warding | Gain a barrier of 10% max health on cast |  |
| Conjure | Summons a spectral copy of your weapon for 5s |  |
| Totem | Places a totem that repeats the skill 3 times |  |
| Trap | Skill is armed as a trap that triggers on contact |  |
| Mine | Skill becomes a mine you detonate on recast |  |
| Chain Reaction | Hits have 20% chance to recast at the target |  |
| Frostbite | Chilled enemies take 15% more damage |  |
| Wildfire | Burning spreads to nearby enemies |  |
| Conductor | Shocked enemies chain 25% of hits |  |
| Hemorrhage | Bleeds can stack 3 times |  |

## Fusions

| Needs | Fusion | Effect | In test build |
|---|---|---|---|
| fire + frost | Thermal Shock | Hits deal +35% damage to burning or chilled enemies | yes |
| fire + storm | Plasma Arc | Hits arc to one nearby enemy for 40% damage | yes |
| frost + storm | Glacial Storm | Hits have a 25% chance to freeze enemies for 0.6s | yes |
| blood + fire | Boiling Blood | Burning heals you for 30% of the burn damage | yes |
| echo + multiply | Mirror Cascade | Echo repeats at full damage | yes |
| widen + prolong | Lingering Field | The skill leaves a field that deals its element for 3s | yes |
| amplify + detonate | Cataclysm | Detonations are larger and deal 70% | yes |
| quicken + leeching | Bloodrush | Every skill hit shortens this skill's cooldown by 0.15s | yes |
| blood + void | Hunger | Weakened enemies bleed twice as fast |  |
| holy + fire | Sun Pyre | Smite kills ignite nearby enemies |  |
| poison + blood | Rot | Poisoned enemies cannot be healed and take +20% bleed |  |
| void + storm | Rift | Shocked enemies are pulled together |  |
| holy + frost | Halo of Frost | Chill also reduces enemy damage by 15% |  |
| poison + fire | Toxic Smoke | Burning poisoned enemies release a poison cloud |  |
| physical + storm | Thunderclap | Staggered enemies are shocked |  |
| void + frost | Absolute Zero | Freezes last 1s longer on weakened enemies |  |
| split + homing | Swarm | Split projectiles home in |  |
| totem + echo | Shrine | Totems repeat twice as often |  |
| trap + detonate | Minefield | Traps chain-detonate |  |
| crit + amplify | Deathblow | Crits gain +40% damage |  |
| barrier + leeching | Sanctuary | Leech beyond full health becomes barrier |  |
| pull + widen | Singularity | Huge pull radius, enemies collide for damage |  |

## Skills by weapon family (native element)

- **Sword**: Gale Thrust, Bladestorm, Riposte Circle, Duelist Step, Wave Cut (each also in 7 other elements)
- **Greatsword**: Cyclone Edge, Skybreaker, Sundering Wave, Earthsplitter, Juggernaut Rush (each also in 7 other elements)
- **Halberd**: Skyfall Cleave, Reaping Circle, Pike Wall, Hook Sweep, Bannered Charge (each also in 7 other elements)
- **Spear**: Hurled Spear, Impale Rush, Skewer, Spear Rain, Pole Vault (each also in 7 other elements)
- **Daggers**: Shadowstep Flurry, Bloodlust, Fan of Knives, Whirling Blades, Cutpurse Dash (each also in 7 other elements)
- **Claws**: Blood Frenzy, Pounce, Rending Spin, Howl, Maul Rush (each also in 7 other elements)
- **Gauntlets**: Earthbreaker, Rocket Fist, Meteor Drop, Iron Rhythm, Thunder Knuckles (each also in 7 other elements)
- **Cleaver**: Fissure Strike, Butcher Spin, Guillotine, Quake, Carnage (each also in 7 other elements)
- **Bow**: Volley, Arrow Storm, Longshot, Ricochet, Hawk Ring (each also in 7 other elements)
- **Crossbow**: Ballista Bolt, Bolt Spray, Siege Barrage, Grapple Bolt, Caltrop Burst (each also in 7 other elements)
- **Hand Cannon**: Scattershot, Rail Slug, Powder Blast, Grenade Barrage, Recoil Leap (each also in 7 other elements)
- **Wand**: Chain Lightning, Spark Spray, Hex Orbs, Pulse, Phase Hex (each also in 7 other elements)
- **Staff**: Storm Call, Ring of Power, Spirit Beam, Forked Lightning, Wardstones (each also in 7 other elements)
- **Relic**: Warding Orbs, Consecration, Censer Smoke, Soul Tether, Relic Ward (each also in 7 other elements)

## Class spellbooks

- **Sunblade Warden** (Bulwark, Dawnblade, Oathkeeper): Dawnbreak Charge, Aegis Burst, Bastion Burst, Bastion Tether, Bastion Wardens, Bastion Fall, Dawn Swarm, Dawn Spear, Dawn Descent, Dawn Charge, Dawn Flicker, Oath Dance, Oath Rite, Oath Ring, Oath Shockwave
- **Ashfall Ranger** (Pathfinder, Deadeye, Beastwarden): Arrow Rain, Hunter Volley, Trail Burst, Trail Tether, Trail Wardens, Trail Fall, Hawkeye Swarm, Hawkeye Spear, Hawkeye Descent, Hawkeye Charge, Hawkeye Flicker, Thornhide Dance, Thornhide Rite, Thornhide Ring, Thornhide Shockwave
- **Storm Adept** (Tempest, Spellblade, Archmage): Static Nova, Storm Lash, Tempest Burst, Tempest Tether, Tempest Wardens, Tempest Fall, Edge Swarm, Edge Spear, Edge Descent, Edge Charge, Edge Flicker, Arcane Dance, Arcane Rite, Arcane Ring, Arcane Shockwave
- **Hemomancer** (Sanguinarch, Nightstalker, Crimson Knight): Sanguine Surge, Blood Orbs, Vein Burst, Vein Tether, Vein Wardens, Vein Fall, Dusk Swarm, Dusk Spear, Dusk Descent, Dusk Charge, Dusk Flicker, Crimson Dance, Crimson Rite, Crimson Ring, Crimson Shockwave
- **Moonwarden** (Werebeast, Grovekeeper, Packlord): Moonpounce, Moonfall, Fang Burst, Fang Tether, Fang Wardens, Fang Fall, Grove Swarm, Grove Spear, Grove Descent, Grove Charge, Grove Flicker, Pack Dance, Pack Rite, Pack Ring, Pack Shockwave
- **Ironclad Marauder** (Juggernaut, Berserker, Warlord): War Stomp, Bloodspin, Iron Burst, Iron Tether, Iron Wardens, Iron Fall, Rage Swarm, Rage Spear, Rage Descent, Rage Charge, Rage Flicker, Banner Dance, Banner Rite, Banner Ring, Banner Shockwave
- **Fogseer** (Seer, Mistwalker, Puppeteer): Fog Step, Fog Wisps, Omen Burst, Omen Tether, Omen Wardens, Omen Fall, Mist Swarm, Mist Spear, Mist Descent, Mist Charge, Mist Flicker, String Dance, String Rite, String Ring, String Shockwave
- **Gravecaller** (Lich, Bonewright, Soul Reaper): Bone Ward, Grave Tether, Lich Burst, Lich Tether, Lich Wardens, Lich Fall, Bone Swarm, Bone Spear, Bone Descent, Bone Charge, Bone Flicker, Reaper Dance, Reaper Rite, Reaper Ring, Reaper Shockwave
- **Veilblade** (Shadowdancer, Executioner, Venomancer): Veil Rush, Death Mark, Shade Burst, Shade Tether, Shade Wardens, Shade Fall, Verdict Swarm, Verdict Spear, Verdict Descent, Verdict Charge, Verdict Flicker, Venom Dance, Venom Rite, Venom Ring, Venom Shockwave
- **Pyre Templar** (Inquisitor, Crusader, Pyre Saint): Pyre Rain, Judgement Beam, Writ Burst, Writ Tether, Writ Wardens, Writ Fall, Crusade Swarm, Crusade Spear, Crusade Descent, Crusade Charge, Crusade Flicker, Pyre Dance, Pyre Rite, Pyre Ring, Pyre Shockwave
- **Powder Mercenary** (Gunslinger, Demolitionist, Sellsword): Powder Keg, Mortar Call, Pistol Burst, Pistol Tether, Pistol Wardens, Pistol Fall, Blast Swarm, Blast Spear, Blast Descent, Blast Charge, Blast Flicker, Coin Dance, Coin Rite, Coin Ring, Coin Shockwave
- **Pactbinder** (Beastmaster, Spiritcaller, Covenant Keeper): Spirit Lash, Spirit Pack, Beast Burst, Beast Tether, Beast Wardens Pact, Beast Fall, Spirit Swarm, Spirit Spear, Spirit Descent, Spirit Charge, Spirit Flicker, Covenant Dance, Covenant Rite Pact, Covenant Ring Pact, Covenant Shockwave

## Dual Covenant titles (examples)

- paladin + ranger: **Wild Warden**
- paladin + sorceress: **Storm Warden**
- paladin + blood_mage: **Scarlet Warden**
- paladin + druid: **Moonbound Warden**
- paladin + marauder: **Iron Warden**
- paladin + occultist: **Veiled Warden**
- paladin + necromancer: **Grave Warden**
- paladin + assassin: **Shadow Warden**
- paladin + templar: **Pyre Warden**
- paladin + mercenary: **Powder Warden**
- paladin + summoner: **Pact Warden**
- ranger + paladin: **Sunlit Ranger**
- ranger + sorceress: **Storm Ranger**
- ranger + blood_mage: **Scarlet Ranger**
- ranger + druid: **Moonbound Ranger**
- ranger + marauder: **Iron Ranger**
- ranger + occultist: **Veiled Ranger**
- ranger + necromancer: **Grave Ranger**
- ranger + assassin: **Shadow Ranger**
- ranger + templar: **Pyre Ranger**
- ranger + mercenary: **Powder Ranger**
- ranger + summoner: **Pact Ranger**
- sorceress + paladin: **Sunlit Adept**
- sorceress + ranger: **Wild Adept**
- …and 108 more in data/skill_library.json