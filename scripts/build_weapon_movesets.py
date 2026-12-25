"""Weapon moveset design bible (design only, not yet wired into the game).

Writes data/weapon_movesets.json and docs/WEAPON_MOVESETS.md.
Each family has its own core verb, its own resource rhythm, its own basic chain, hold action, movement,
two signature skills, a three-rank Weapon Path, and unique-item ideas for Legendary / Mythic / God-Slayer.

Theme sources are the user's audiobook references, used as KINDS of fantasy only (original names, nothing copied):
  blood-hunger bloodlines, beast-shifting under the moon, an eye that reveals weak points, potion sequences
  that risk madness, cultivated flames refined in the body, coloured mana cores and forging.
Mechanics references: Diablo II/IV, Path of Exile 1/2, Grim Dawn, Last Epoch (mechanics only).
Usage: python scripts/build_weapon_movesets.py .
"""
import json, os, sys

THEMES = {
    'thirst':   'Blood-hunger bloodline: power grows by draining, but an empty Thirst gauge weakens you.',
    'moonrage': 'Beast-shifting: build rage until the body changes shape and the moveset changes with it.',
    'insight':  'The seeing eye: reveal weak points on enemies, then cash them in for precise, huge hits.',
    'rite':     'Potion-sequence rites: stack ritual steps for escalating power, with a madness cost if you overreach.',
    'ember':    'Cultivated flame: refine a fire inside the body, compress it, then release it as a technique.',
    'core':     'Coloured mana core: the core climbs through colour tiers in a fight; each tier unlocks stronger forms.',
    'forge':    'Forging and artifice: build and upgrade constructs, ammunition and devices mid-fight.',
}

F = [{'id': 'sword',
  'name': 'Sword',
  'theme': 'core',
  'verb': 'Riposte',
  'feel': 'Duelist. Fast, safe, rewards timing. The only family with a true parry.',
  'rhythm': 'Parry a telegraphed, eligible hit within 0.25 s. The next basic within 1.5 s becomes a guaranteed '
            'critical lunge. One stored counter, consumed on use. Red broken-edge tells cannot be parried.',
  'basic': ['Cut (110° arc, 72 px)', 'Cut back (120° arc)', 'Reaching thrust (line 105 px, x1.6, small lunge)'],
  'hold': 'Guard-walk at 70% speed. Frontal damage reduced by 40%.',
  'alt': 'Parry. Success locks parry for 0.45 s. A miss causes 0.18 s stagger and 3 s parry cooldown.',
  'move': 'Walks while attacking. Riposte lunge closes 90 px.',
  'skills': [['Gale Thrust',
              'Dash through enemies toward the cursor, cutting all along the path; i-frames 0.3 s.'],
             ['Crossing Oath',
              'Plant a luminous X. Double contact opens one attack-only riposte against the marked foe. No parry '
              'triggers.']],
  'path': ['Parry window +0.05 s',
           'Riposte heals 3% life',
           'A perfect parry (first 0.1 s) reflects the projectile or stuns the attacker'],
  'uniques': ['Legendary: Three ripostes charge the next thrust into a 300 px beam, consuming all three tiers.',
              'Mythic: A parried projectile returns once with its original effect. Replaces the rank-three '
              'reflection.',
              'God-Slayer: Parry a boss to slow its movement and attacks by 50% for 1 s. Shared 12 s cooldown. '
              'Phase timers and committed hazards remain unchanged.'],
  'weakness': 'Low area damage; needs timing against packs.',
  'second': 'After two cuts, thrust by default or sweep 150° at 80 px for control. A stored riposte takes '
            'priority.',
  'context': 'After cut two, F selects sweep in click mode. Side input does the same in WASD.',
  'acceptance': 'Parry a volley. One contact opens one counter, and the boss continues its phase timer.'},
 {'id': 'greatsword',
  'name': 'Greatsword',
  'theme': 'ember',
  'verb': 'Pendulum Reversal',
  'feel': 'Heavy cleaver of crowds. Every swing builds speed; stopping loses it.',
  'rhythm': 'One connected basic swing earns one Momentum, up to five. Each gives 5% attack speed. Reset after '
            '1.2 s without contact. At five the overhead sends a forward shockwave.',
  'basic': ['Lead cleave 170°, 95 px',
            'Reverse rising cleave 160°, ×1.1',
            'Overhead 90°, ×1.8 with a ground crack'],
  'hold': 'Bank the last swing direction for up to 0.8 s. Release across the opposite shoulder for a 210° cleave '
          'costing one Momentum. No continuous spin.',
  'alt': 'Shoulder Check (RMB): short 120 px barge that keeps Momentum and staggers.',
  'move': 'Plant on the first and third contacts. Step sideways during reversal. Shoulder Check pauses decay '
          'during travel.',
  'skills': [['Cinder Arc',
              'Spend up to two Momentum. Send a flame crescent 400 px with the next swing, gaining 25% damage per '
              'stack spent. Requires one.'],
             ['Executioner Drop',
              'Leap and cut down. Execute ordinary enemies below 25% life. Against elites and bosses gain 25% hit '
              'damage below that threshold instead.']],
  'path': ['Momentum decays 0.4 s slower',
           'At 5 Momentum, gain 15% damage reduction',
           'A full Momentum overhead draws enemies toward the crack'],
  'uniques': ['Legendary: A full Momentum overhead leaves a burning fault for 3 s. Only one active.',
              'Mythic: Store up to ten Momentum. Only the first five boost speed. Stacks six through ten feed up '
              'to three orbiting blades.',
              'God-Slayer: Unlock ten Momentum independently. At ten the next overhead spends five to open a 900 '
              'px fissure. Speed remains capped at five stacks.'],
  'weakness': 'Slow to start; punished by stuns and knockback that break the chain.',
  'second': 'Reverse within 0.35 s of contact to shorten the next windup by 15%. Repeating a side keeps the '
            'normal windup.',
  'context': 'F flips the lead shoulder before the next cut.',
  'acceptance': 'Reverse into a second pack. Verify the fastest cadence at five stacks and a visible reset after '
                'disengaging.'},
 {'id': 'halberd',
  'name': 'Halberd / Glaive',
  'theme': 'rite',
  'verb': 'Reach and Hook',
  'feel': 'Battlefield controller. Long reach, pulls enemies where it wants them.',
  'rhythm': 'Axe sweeps bleed. Spike thrusts strip armour. Swap within 0.4 s after a damaging basic to combine '
            'both effects on the next hit within 2 s. Consume one contact per swap. Bank at most two completed '
            'Rites.',
  'basic': ['Axe sweeps 150° at 120 px or Spike thrusts 150 px',
            'Repeat or switch stance',
            'Hook a 100 px line and pull light targets 80 px'],
  'hold': 'Brace the shaft; charging enemies impale themselves (x2 damage to the first that reaches you).',
  'alt': 'Stance swap (RMB).',
  'move': 'Axe steps laterally. Spike advances 30 px. The shaft pushes nearby foes out while the outer edge '
          'hooks.',
  'skills': [['Reaper Hook',
              'Cast the head 350 px. Pull a light foe to the outer edge or pull yourself toward a heavy target, '
              'stopping at blade range.'],
             ['Rite of the Ring',
              'Pivot twice within 180 px. Spend banked Rites for one extra rotation each. Allow evade between '
              'rotations.']],
  'path': ['Hook range +40 px',
           'Combo Rite also grants 10% attack speed for 3 s',
           'Bracing reflects a charge back as a stun'],
  'uniques': ['Legendary: Hook pulls all enemies in a cone, not just a line.',
              'Mythic: A swap following a qualifying contact primes one spectral repeat at 40% damage. No '
              'stacking or self-triggering.',
              'God-Slayer: the third Combo Rite in 5 s pins the target to the ground with a pillar of light '
              '(boss: 2 s stun).'],
  'weakness': 'Weak when surrounded at close range.',
  'second': 'Steer the planted pivot around its anchor. An outer-edge hit extends its damaging trail by 0.2 s per '
            'rotation, up to 0.8 s total.',
  'context': 'F plants the butt during Rite of the Ring. Steer with direction or cursor.',
  'acceptance': 'Repeated empty swaps yield no Combo Rites or echoes. Pull light enemies but preserve boss '
                'placement.'},
 {'id': 'spear',
  'name': 'Spear',
  'theme': 'insight',
  'verb': 'Throw and Recall',
  'feel': 'A mid-range skirmisher who trades reach for a second attack line.',
  'rhythm': 'Throw through three enemies or into terrain. Recall through the pack toward your new position. Kick '
            'while disarmed. A perfect catch adds 6% speed for 4 s, up to five stacks. Auto-recall after 4 s.',
  'basic': ['Jab (line 130 px)', 'Jab (line 130 px)', 'Lunge (line 170 px, lunge 50 px)'],
  'hold': 'Rapid jabs that lock facing but allow strafing.',
  'alt': 'Throw, then recall. With two spears, hold RMB for the second throw and tap to recall both.',
  'move': 'Strafe while jabbing. Vault requires a spear in hand and leaves it planted.',
  'skills': [['Pole Vault',
              'Plant the spear and vault 260 px over enemies, striking the landing point; leaves the spear '
              'planted as a recall anchor.'],
             ['Weakpoint Volley',
              'Reveal weak points for 4 s. First weak point per outbound or return pass takes ×2 and grants one '
              'speed stack. Share the limit across split copies.']],
  'path': ['Thrown spear pierces +2',
           'Perfect catch resets Pole Vault once per throw cycle, at most once per 4 s',
           'Recall pulls the last enemy hit 60 px'],
  'uniques': ['Legendary: the thrown spear splits into three on the first hit.',
              'Mythic: you may have two spears out at once; recalling both crosses their paths for a double hit.',
              'God-Slayer: Five weak-point contacts across throws charge the next recall into a falling star. '
              'Consume all five on impact.'],
  'weakness': 'Briefly unarmed while the spear is out.',
  'second': 'Pin: a tip hit pins the front enemy for 0.6 s and the next thrust passes through it to the enemy '
            'behind.',
  'context': 'Tap F within 0.3 s of return for a perfect catch. Auto-equip on a miss.',
  'acceptance': 'A missed catch still returns the spear. Piercing, splitting and double recall cannot reset Vault '
                'twice per throw.'},
 {'id': 'daggers',
  'name': 'Twin Daggers',
  'theme': 'thirst',
  'verb': 'Bleed and Vanish',
  'feel': 'Assassin. Burst from behind, then disappear.',
  'rhythm': 'Each direct strike on a bleeding foe gives 8 Thirst, capped at 100. Lose 5/s after 3 s idle. The '
            'next Backstab at 100 spends all for ×2.5 total damage and 6% life. This replaces critical and other '
            'rear multipliers.',
  'basic': ['Slash (90°, 60 px)', 'Slash', 'Slash', 'Cross cut (bleed)', 'Kick-off: backflip 80 px away'],
  'hold': 'Flurry of 8 quick stabs on one target.',
  'alt': 'Shadowstep 180 px behind the target. A rear hit deals ×1.5 once. Immovable targets accept opposite '
         'flank marks as a rear opening.',
  'move': 'Fastest family. Backflip at the end of every chain.',
  'skills': [['Veil', 'Turn invisible for 3 s; the first attack out of Veil is a guaranteed Backstab.'],
             ['Red Hunger',
              'Drain all bleeds within 200 px: each consumed bleed deals its remaining damage instantly and fills '
              '15 Thirst.']],
  'path': ['Backstab arc widened',
           'Full Thirst also grants 15% move speed',
           'Killing with a Backstab refunds Shadowstep'],
  'uniques': ['Legendary: bleeding enemies that die burst and spread their bleed.',
              'Mythic: Before consuming full Thirst, detach a shadow for 4 s. It repeats up to three Backstabs at '
              '35% base damage without healing, marks or refunds.',
              'God-Slayer: An empowered Backstab grants a curated echo of one boss ability for 10 s. One charge, '
              '30 s cooldown. No phase or immunity effects.'],
  'weakness': 'Very fragile; poor at hitting many enemies at once.',
  'second': 'Opposite-hand flank marks last 3 s. Cross through both to burst and refund Shadowstep once per 3 s. '
            'Kill refunds share this limit.',
  'context': 'F commits the crossing cut after two flank marks.',
  'acceptance': 'One full meter pays for exactly one empowered hit, even with a shadow, Veil and a refund '
                'active.'},
 {'id': 'claws',
  'name': 'Claws',
  'theme': 'moonrage',
  'verb': 'Shift',
  'feel': 'Feral. Normal fighting builds Moonrage; at full you change shape and the whole moveset changes.',
  'rhythm': 'Gain 6 Moonrage per direct hit, 10 against bosses, plus 4 per damaging hit received at most once per '
            'second. At 100 spend all for 12 s of Beast Form and 30% temporary maximum life. Preserve life '
            'percentage on entry and exit. No potions in form. No gain during form or 4 s after exit.',
  'basic': ['Rake (120°, 60 px)', 'Rake', 'Rake', 'Rend (bleed)'],
  'hold': 'Pounce toward the cursor (up to 220 px), then continue the chain.',
  'alt': 'Shift when full. Bite heals 2% once per second, then double maul and a 1.5 s fear howl. Tap again to '
         'end early.',
  'move': 'Pounce up to 220 px, doubled in Beast Form. Recovery 2 s.',
  'skills': [['Packcall',
              'Summon two spirit wolves for 10 s that copy your target; in Beast Form they become dire wolves.'],
             ['Moonfall Rend',
              'Leap and tear armour in a crater. In Beast Form extend by up to 3 s within the shared cap.']],
  'path': ['Moonrage gain +20% when below half life',
           'Beast Form duration +3 s',
           'Kills add 0.5 s. Total extensions from all sources cap at 3 s per transformation, excluding rank '
           'two.'],
  'uniques': ['Legendary: entering Beast Form releases a howl that makes nearby enemies flee and take +20% '
              'damage.',
              'Mythic: Beast Form leaves a moon-shadow that fights beside you after it ends.',
              'God-Slayer: Two completed transformations within 60 s unlock an 8 s stagger-resistant eclipse on '
              'the next shift. Consume both credits. Same recovery.'],
  'weakness': 'Outside Beast Form, damage is average and range is short.',
  'second': 'Latch: hold contact on an enemy to cling to it and follow if it moves; Moonrage drains while '
            'latched, so let go in time.',
  'context': 'Hold F to latch for up to 2 s at 15 Moonrage/s outside Beast Form. Release or evade to detach.',
  'acceptance': 'Against a lone boss, reach Beast Form without taking damage. No kills or extensions can bypass '
                'recovery.'},
 {'id': 'gauntlets',
  'name': 'Gauntlets',
  'theme': 'ember',
  'verb': 'Combo Chain',
  'feel': 'Martial artist. The longest and most varied combo, with directional inputs.',
  'rhythm': 'Each five-step basic chain earns one Inner Flame orb on a connecting palm. Cap three. A 1 s gap '
            'breaks the chain. Forward input gives straights, stationary input gives spinning strikes.',
  'basic': ['Jab', 'Cross', 'Hook (moving) / spin kick (standing)', 'Uppercut (knock-up)', 'Palm burst (orb)'],
  'hold': 'Twelve advancing punches over 120 px. Evade between pairs. Completing the flurry banks at most one '
          'orb.',
  'alt': 'Spend all orbs. One gives an area pound, two a 300 px rush, three a ×5.5 single hit. Land all five '
         'final chain contacts in alternating high and low order for ×6 instead.',
  'move': 'Moves forward with every punch. The most mobile melee family.',
  'skills': [['Iron Body',
              'For 4 s absorb up to 30% maximum life in damage. Each 15% absorbed banks one orb within the normal '
              'cap.'],
             ['Hundred Fists', 'Teleport between up to 6 enemies, punching each; each kill adds an orb.']],
  'path': ['Chain resets 0.3 s later', 'Every finisher heals 4%', 'Heart Strike ignores 50% armour'],
  'uniques': ['Legendary: knocked-up enemies can be juggled; hits on airborne enemies deal +50%.',
              'Mythic: orbs orbit you and fire at enemies when you finish a chain.',
              'God-Slayer: Increase capacity to four and unlock a four-orb fissure that draws enemies inward. '
              'Spend all four. Bosses take stagger.'],
  'weakness': 'Must stay in melee and keep the chain going.',
  'second': 'Aim above or below the target centre to alternate guard height. Keyboard users may toggle height. A '
            'broken guard enables a throw. Bosses take stagger instead.',
  'context': 'F throws a staggered target or delivers a body blow for boss stagger.',
  'acceptance': 'Fifteen committed basic contacts bank three orbs. Flurry cannot bank twelve. Verify the fourth '
                'slot appears only with the unique.'},
 {'id': 'heavy_ruler',
  'name': 'Heavy Ruler',
  'theme': 'ember',
  'verb': 'Charge and Release',
  'feel': 'A slab of black iron. Slow, enormous hits; every attack is a charge decision.',
  'rhythm': 'Planted compression starts at Weight 1. Gain one level per 0.5 s to Weight 3. Movement resets '
            'planted charge until rank three. Tap for the quick sweep.',
  'basic': ['Weight 1 basic sweep 140°, 90 px. Technique unlocks higher weights',
            'Weight 2: slam + 250 px cone',
            'Weight 3: 170 px circle, x2.3, stun'],
  'hold': 'Plant to build Weight or drag at 40% walk speed to cut a groove. Release to strike. Evading discards '
          'unspent force.',
  'alt': 'Ruler Guard (RMB): stand the ruler as a wall; frontal projectiles blocked for 2 s.',
  'move': 'Resist light stagger while planted. Heavy attacks can interrupt. Draw sparks during drag and leave a '
          'widening floor crack on impact.',
  'skills': [['Seal Release',
              'Take off a seal: for 8 s Weight charges twice as fast and swings throw a ghost ruler.'],
             ['Flame-Pressed Wave', 'Swing low and drive a wall of compressed flame 500 px forward.']],
  'path': ['Charge 15% faster',
           'Weight 3 also creates a burning crater',
           'Move at 40% speed during planted charge without resetting Weight. No groove in this mode.'],
  'uniques': ['Legendary: Weight 4 unlocked (another 0.6 s) - a meteor-like slam.',
              'Mythic: Seal Release banks one shield shard per activation, maximum three. Each absorbs one '
              'ordinary hit and expires on swap.',
              'God-Slayer: Releasing maximum Weight grants a giant blade for 6 s. Planted swings start at Weight '
              '3. Cannot trigger itself. Cooldown 25 s.'],
  'weakness': 'Very slow; easy to kite.',
  'second': 'Drag banks distance instead of Weight. At 90 and 180 px add one fracture along the groove. Release a '
            'Weight 1 sweep and break the stored segments once. Up to three active ground cracks, lasting 4 s. A '
            'later planted impact consumes intersecting cracks for one aftershock.',
  'context': 'F selects planted compression or mobile drag before charging.',
  'acceptance': 'Trace a groove while moving at rank one. It must survive movement. Switching modes clears banked '
                'force.'},
 {'id': 'greataxe',
  'name': 'Greataxe',
  'theme': 'moonrage',
  'verb': 'Woundbreaker',
  'feel': 'Berserker. The lower your life, the harder and faster you hit.',
  'rhythm': 'Each 2% missing life adds 1% damage up to 35% and 1% attack speed up to 20%. Below 30% gain stagger '
            'resistance and heal 5% on kills at most once per second.',
  'basic': ['Chop (130°, 85 px)', 'Chop', 'Twin chop (two quick arcs)'],
  'hold': 'Bury the edge in one enemy. Wrench within 1 s to rupture nearby wounds and strip armour. A miss leaves '
          '0.4 s recovery.',
  'alt': 'Blood Oath spends 15% maximum life, cannot kill, and grants ×1.65 to the next three direct basic swings '
         'within 6 s. No stacking. Cooldown 12 s.',
  'move': 'Average speed; gains speed in Frenzy.',
  'skills': [['Severing Toss', 'Throw the axe in a returning arc; enemies hit twice are crippled (-40% speed).'],
             ['Last Stand Roar',
              'Below the Frenzy threshold, survive lethal damage at 1 life for 3 s. Heal 15% of damage actually '
              'dealt during that time, capped at 40% maximum life. Shares a 60 s lockout with all death '
              'prevention.']],
  'path': ['Blood Oath costs 10%', 'Frenzy threshold 35%', 'Kills add 0.5 s to Last Stand, up to 1 extra second'],
  'uniques': ['Legendary: each Blood Oath leaves a blood totem that grants nearby allies attack speed.',
              'Mythic: Return 25% of hostile life damage as bleed over 4 s. No self-costs or reflected hits.',
              'God-Slayer: A lethal blow in Frenzy can delay death for 5 s. A kill restores 20% life. Uses the '
              'same 60 s lockout as Last Stand.'],
  'weakness': 'Risky by design; needs life management.',
  'second': 'A killing chop or boss stagger enables one freely aimed cleave. The extra cleave cannot trigger '
            'another.',
  'context': 'F wrenches a buried blade free.',
  'acceptance': 'At 20% life with Oath active, sustained output multiplier before other bonuses is at most 2.673. '
                'Test lethal hits during and after protection.'},
 {'id': 'flail_shield',
  'name': 'Flail & Shield',
  'theme': 'rite',
  'verb': 'Orbit of Defiance',
  'feel': 'Paladin bulwark. Blocking powers up the flail; the shield is a weapon too.',
  'rhythm': 'Blocks earn one Zeal. A timed release when the chain flashes earns one on contact, once per second. '
            'At five consume all on the next basic for Judgement.',
  'basic': ['Flail whirl (180°, 90 px, ignores block)', 'Flail whirl', 'Shield bash (stun 0.6 s)'],
  'hold': 'Orbit the chain behind the shield for up to 1.5 s. Walk at 60%. Each rotation lengthens the next '
          'released arc by 15 px, up to 45 px. Only release deals damage.',
  'alt': 'Guard frontal hits with 60% block chance. First 0.15 s guarantees a block against eligible hits. No '
         'riposte.',
  'move': 'Slow but steady; shield charge is the gap closer.',
  'skills': [['Shield Charge',
              'Charge 300 px, carrying enemies with you, and slam them into walls for extra damage.'],
             ['Sanctified Ground',
              'Consecrate a 250 px circle for 6 s: allies heal, enemies are slowed, and blocks inside it grant 2 '
              'Zeal.']],
  'path': ['Block chance +8%', 'Judgement heals allies in range', 'A perfect block (first 0.15 s) grants 3 Zeal'],
  'uniques': ['Legendary: the flail chain extends with Zeal, up to 160 px.',
              'Mythic: blocked projectiles orbit the shield and fire back on Judgement.',
              'God-Slayer: Judgement calls a pillar of dawn that follows you for 5 s.'],
  'weakness': 'Slow; low burst outside Judgement.',
  'second': 'Store one impact for 3 s. F rushes 110 px and releases it. RMB always guards. Perfect block replaces '
            'other Zeal gains from that hit.',
  'context': 'F spends a banked block on a short retaliatory rush.',
  'acceptance': 'Build Judgement against a passive target without waiting for incoming attacks. One hit cannot '
                'award multiple block bonuses.'},
 {'id': 'bow',
  'name': 'Bow',
  'theme': 'insight',
  'verb': 'Draw',
  'feel': 'A precise archer who times the release while tracking a moving target.',
  'rhythm': 'Quick shot on tap. Draw to full over 1 s. Release during 0.75–0.85 s for ×3, piercing and an Eye '
            'mark. Optional wider cue of 0.70–0.90 s with equal damage. Rank one widens either by 0.03 s.',
  'basic': ['Quick shot (tap)', 'Drawn shot (technique, ×2)', 'Perfect shot (in window, x3, pierce, Eye mark)'],
  'hold': 'Draw at up to 50% walk speed. Steady aim limits speed to 25% and steadies the reticle.',
  'alt': 'Disengage (RMB): backflip 160 px and fire a quick shot downward.',
  'move': 'Kites; cannot draw while dashing.',
  'skills': [['Arrow Rain',
              'A volley falls on the cursor area for 3 s; Eye-marked enemies inside take double hits.'],
             ['Eye of Ruin',
              'Reveal all weak points on screen for 5 s; perfect shots on weak points chain to the next marked '
              'enemy.']],
  'path': ['Focus window +0.03 s',
           'A perfect hit reduces the next Arrow Rain cost by 25% within 4 s, once per cast',
           'Eye marks last 3 s longer'],
  'uniques': ['Legendary: perfect shots split into three on the first pierce.',
              'Mythic: arrows that miss circle back once.',
              'God-Slayer: Continue holding past full draw to 2 s for a screen-length beam. Forego perfect-shot '
              'benefits. Cooldown 12 s.'],
  'weakness': 'Evading cancels draw. Piercing depends on timing and alignment.',
  'second': 'Threading: a perfect shot released while the reticle aligns between two armoured enemies passes '
            'through the gap and hits the one behind for double damage.',
  'context': 'F toggles a steady aim stride.',
  'acceptance': 'Confirm movement permits a perfect shot, and the focus cue matches release at both ends of the '
                'selected timing window.'},
 {'id': 'crossbow',
  'name': 'Crossbow',
  'theme': 'forge',
  'verb': 'Reload',
  'feel': 'Engineer. Every reload is a choice of ammunition.',
  'rhythm': 'Six bolts. Empty starts a 1.2 s full reload. Holding F starts the same timer from initial press. Tap '
            'again at 0.5–0.7 s to finish early and empower the loaded rack (+15% bolt damage until next reload). '
            'One attempt per reload. A miss finishes normally.',
  'basic': ['Fire bolt (fast, 600 px)', '...6 bolts per magazine'],
  'hold': 'Auto-fire at 120% speed.',
  'alt': 'Cycle pierce, explosive (80 px) and chain (three jumps). Show the next bolt icon.',
  'move': 'Can walk while firing at 75% speed.',
  'skills': [['Siege Turret', 'Deploy a turret that copies your ammo type for 10 s.'],
             ['Grapnel Bolt', 'Fire a hook bolt: pull yourself to walls or pull a light enemy to you.']],
  'path': ['Magazine +2',
           'Quick reload window expands to 0.45–0.75 s',
           'Empowered magazines add the effect of a second ammo type'],
  'uniques': ['Legendary: the last bolt of each magazine is a bomb.',
              'Mythic: A completed rack drops one mine matching the chosen head. Cooldown 6 s.',
              'God-Slayer: Quick reload deploys a ballista for 6 s. One active, 18 s cooldown.'],
  'weakness': 'Reload downtime; punished by bad timing.',
  'second': 'A partial insertion cannot empower or trigger reload effects. Dodge preserves loaded bolts and '
            'discards unfinished work. Cycling changes the head of the next bolt only.',
  'context': 'Tap F for one 0.25 s insertion. Hold F for a full rack. Tap F during a rack to attempt quick '
             'reload.',
  'acceptance': 'Dodge either side of an insertion and swap weapons. Count only confirmed bolts and verify one '
                'mine per completed rack.'},
 {'id': 'firearm',
  'name': 'Firearm (Revolver & Cane)',
  'theme': 'rite',
  'verb': 'Ritual Rounds',
  'feel': 'A six-chamber gunslinger who chooses between an ordered ritual and an immediate discharge.',
  'rhythm': 'Silver smites, Fog blinds, Seal silences, Blood bleeds, Cinder ignites and Frost slows. Build a '
            'six-round sequence with duplicates allowed. Firing in order completes a rite for one 50% base damage '
            'pulse. Rotating out of order breaks the sequence. Six different rounds instead release The Unwritten '
            'Verdict, applying all six effects once.',
  'basic': ['Aim and fire one 500 px round for 6 Unravel',
            'Repeat in chamber order or rotate',
            'Empty cylinder starts a 1 s reload'],
  'hold': 'Fan three loaded rounds over 0.3 s for 20 total Unravel. Requires three rounds.',
  'alt': 'Cane strike pushes light foes 100 px. Never automatically replace a shot at close range.',
  'move': 'Walk while firing. The first Fog hit in a cylinder grants 1 s concealment.',
  'skills': [['Ritual Reload',
              'Reload all six with the most common remaining round. Break ties by next chamber. If empty, restore '
              'the prepared sequence.'],
             ['Last Rite',
              'Consume remaining rounds in one discharge. Each distinct rite applies once. Identical extras add '
              '15% base damage each up to 75%. This cannot complete an ordered rite.']],
  'path': ['Unravel builds 20% slower',
           'Completing a rite refunds half the Ritual Reload cooldown once per cylinder',
           'At 50+ Unravel, crit chance +15%'],
  'uniques': ['Legendary: A seventh chamber holds one cursed round applying all statuses. It cannot count toward '
              'sequence, duplicate damage or refunds.',
              'Mythic: shots that kill ricochet to the next target with the same rite.',
              'God-Slayer: At 100 replace instability with 3 s of revealed targets and guaranteed critical single '
              'shots. Then reset to 40. Cooldown 25 s.'],
  'weakness': 'Must manage both ammo and madness.',
  'second': 'Unravel is the only instability meter. At 100, lock burst and rites for 5 s while accurate single '
            'shots remain available. Return to 40 afterward. Cane contact vents 10, once per second. First three '
            'ordered rounds trigger at most one opener per cylinder. Blood–Fog–Silver ruptures one bleed (Pale '
            'Requiem). Seal–Seal–Blood suppresses and drains (Crimson Injunction). Fog–Silver–Fog calls a '
            'spectral shooter for 2 s (Hollow Witness). The six-distinct finale replaces the normal closing '
            'pulse.',
  'context': 'Tap F to rotate past a live round. Hold F to reload spent chambers in 1 s.',
  'acceptance': 'Fire a complete rite, rotate out of order, then test a six-round duplicate discharge. No '
                'involuntary retargeting or recursive reloads.'},
 {'id': 'wand',
  'name': 'Wand',
  'theme': 'rite',
  'verb': 'Mark and Detonate',
  'feel': 'Hex-slinger. Fast bolts lay marks; a second button cashes them all in.',
  'rhythm': 'Each bolt adds one Hex, up to five per enemy. Detonate for ×0.6 per stack. Consume 15 stacks for a '
            '50% refund of mana spent marking those targets. A single target at five stacks instead refunds 15%. '
            'No refund on free marks.',
  'basic': ['Hex bolt (fast, homing slightly, 550 px)'],
  'hold': 'Stream ten bolts per second. Spend 2 mana per bolt. Stop at empty mana. Single basics remain free.',
  'alt': 'Consume visible Hexes within 550 px. A full single-target burst briefly slows movement. Bosses receive '
         'stagger instead.',
  'move': 'Moves freely while casting at 85% speed.',
  'skills': [['Blink Hex', 'Teleport 250 px, leaving 2 hex stacks on enemies near both points.'],
             ['Curse Weave',
              'A curse spreads to every enemy that is hexed: -20% damage, +20% damage taken for 6 s.']],
  'path': ['Max hex stacks 6', 'Detonate chains to enemies within 80 px', 'Kills by detonation spread 2 stacks'],
  'uniques': ['Legendary: detonations leave a curse puddle.',
              'Mythic: At five stacks create one mirror for 3 s. Its bolts cannot mark or refund. Cooldown 8 s.',
              'God-Slayer: A boss detonation consuming at least five stacks earns 5% damage, maximum six stacks '
              'per encounter. On reaching six, emit one extra pulse. Reset on encounter end.'],
  'weakness': 'Two-step damage; weak against single fast targets.',
  'second': 'A painted bolt visits each marked target once in order. Painting only one target grants two stacks '
            'on the next paid hit.',
  'context': 'Hold F to paint up to five targets in cursor order, then release to arm the next bolt.',
  'acceptance': 'Against one boss, repeat seven full detonations. Bonus stops at 30% and clears when combat '
                'ends.'},
 {'id': 'staff',
  'name': 'Staff',
  'theme': 'core',
  'verb': 'Channel and Weave',
  'feel': 'Archmage. Long channels and spell-weaving sequences.',
  'rhythm': 'Start at tier 1. Each 2 s of technique channel advances one tier to four. Evade preserves partial '
            'progress for 2 s, then lose one tier per 2 s. A paid signature consumes tiers above one after '
            'resolving. A successful paid class cast adds 0.5 s progress once per second.',
  'basic': ['Tier 1: staff bolt', 'Tier 2: beam', 'Tier 3: split beam', 'Tier 4: three orbiting beams'],
  'hold': 'Channel (move at 40%).',
  'alt': 'Spell Weave replays the last two different paid skills at 50% power for half their combined mana cost. '
         'Clear history. Cooldown 10 s.',
  'move': 'Channel at 40% walk speed. Leave the staff planted while repositioning.',
  'skills': [['Arc Storm', 'Calls a storm whose size grows with core tier.'],
             ['Core Overload',
              'Burn the core to tier 1 for an explosion sized by the tier spent; at tier 4 it leaves a mana '
              'well.']],
  'path': ['Core climbs 15% faster', 'Spell Weave cost -30%', 'Retain tier four for 3 s before decay begins'],
  'uniques': ['Legendary: Unlock violet tier five. The next paid signature repeats once at 50% strength and '
              'consumes the tier.',
              'Mythic: the staff floats and channels on its own for 4 s after you stop.',
              'God-Slayer: Independently unlock tier five. Overload at five rains up to three recorded paid '
              'spells at 40% each. Replaces other replay effects on this cast.'],
  'weakness': 'Weak in the first seconds of a fight; needs time to climb tiers.',
  'second': 'Plant within 250 px to relocate the casting origin. Recall through up to three fragments for 4% '
            'maximum life as shield each, lasting 5 s. One origin at a time.',
  'context': 'F plants the staff. Press again to recall through fragments.',
  'acceptance': 'Evade at 3.5 s of channel time. Resume within 2 s at the same progress. Copied spells must never '
                'record more copies.'},
 {'id': 'war_fan',
  'name': 'War Fan',
  'theme': 'ember',
  'verb': 'Wind and Flame',
  'feel': 'Dancer. Fans redirect enemy projectiles and fan your own flames into storms.',
  'rhythm': 'Open gust pushes, closed slice ignites. Wind on burning foes spreads fire to two nearby enemies once '
            'per cast. Affected enemies cannot spread that same application.',
  'basic': ['Open gust, 160 px cone, 40 px push',
            'Closed flame slice, 60 px',
            'Launch three ribs in a widening cone'],
  'hold': 'Twirl to deflect eligible projectiles within 90 px for up to 1 s. Release to reposition. Cooldown 4 s.',
  'alt': 'Gale Step (RMB): dash 200 px on wind, pulling enemies along the path.',
  'move': 'Mobile dancer; every third attack shifts you sideways.',
  'skills': [['Firestorm Twirl', 'Spin a column of fanned fire that follows the cursor for 5 s.'],
             ['Reflecting Veil',
              'For 3 s, all projectiles that touch you are thrown back with your flame added.']],
  'path': ['Push distance +30%', 'Fanned Flames spread 1 more target', 'Reflected projectiles burn'],
  'uniques': ['Legendary: Each opening gust launches an extra blade. Raise the airborne cap to four.',
              'Mythic: Paired fans deliver wind and flame at 60% each. Spread checks only burns present before '
              'the hit.',
              'God-Slayer: Continue twirling for 3 s to create a pulling firestorm within 360 px. Deflection ends '
              'after the first second. Cooldown 18 s.'],
  'weakness': 'Low raw damage without burning enemies.',
  'second': 'Each basic opens one more rib for the next launch. Recall up to three airborne blades through a new '
            'line. They expire after 2 s.',
  'context': 'F snaps the fan shut and recalls blades toward your current position.',
  'acceptance': 'Sidestep between launch and recall. Confirm each blade hits once per direction and no target '
                'spreads its own burn indefinitely.'},
 {'id': 'ring',
  'name': 'Ring / Catalyst',
  'theme': 'core',
  'verb': 'Attune',
  'feel': 'Elementalist. The catalyst holds two element cores and fuses them.',
  'rhythm': 'LMB casts A and RMB casts B. A-B-A triggers the forward fusion, B-A-B its inverse. Allow 1.5 s '
            'between presses. Clear the sequence on fusion and gain 20 Resonance, cap 100. At 100 empower the '
            'next Prism Burst with a storm.',
  'basic': ['Left element bolt', 'Right element bolt', 'Fusion spell after an alternation'],
  'hold': 'Channel a stronger shield of the last element for up to 2 s. No casts or sequence progress while '
          'guarding.',
  'alt': 'Cast B. During Swap Cores the reserve modifier takes priority over firing.',
  'move': 'Moves freely while casting.',
  'skills': [['Swap Cores',
              'Exchange A and B and clear input history. Double the next fusion within 4 s. No stacking.'],
             ['Prism Burst',
              'Spend all Resonance in 20-point steps. Emit one pulse per step cycling the elements fused this '
              'fight. At 100 add one storm.']],
  'path': ['Fusion window increases to 2 s', 'Resonance +20%', 'Element shields reflect'],
  'uniques': ['Legendary: store a third element. Hold RMB during Swap Cores to exchange the reserve with B '
              'instead. Clear the sequence.',
              'Mythic: Fusion pools combine once in pairs and expire after 4 s. At most three pools.',
              'God-Slayer: A full Prism Burst creates one orbiting prism for this fight. Later bursts refresh its '
              'power without adding prisms.'],
  'weakness': 'Needs both hands busy; complex to play well.',
  'second': 'Show the last two casts and preview the required third. Fire then wind gives a moving vortex, '
            'reverse gives a spreading wave. Frost then lightning conducts through ice, reverse shatters the '
            'field. Other pairs use an outward burst versus inward pull with the two selected statuses.',
  'context': 'F raises a shield of the last cast element. Hold F and choose a slot to cycle unlocked elements out '
             'of combat.',
  'acceptance': 'Preview both orders before spending. A held shield never counts as a fusion input.'},
 {'id': 'artifact',
  'name': 'Artifact (Censer / Relic)',
  'theme': 'forge',
  'verb': 'Command',
  'feel': 'Summoner. The artifact is a command tool for minions and constructs.',
  'rhythm': 'Equipping grants one permanent companion spirit. It reforms after 4 s without dropping shards. Gain '
            'one shard every 3 combat seconds, one per marked enemy death and one per eligible fallen summon. Cap '
            '12. The first construct costs five, later ones ten. Track the discount per encounter across swaps.',
  'basic': ['Enemy click commands focus and marks for 5 s, granting allies +25% against that target',
            'Attack in place swings the censer at 70 px and empowers allies in its smoke'],
  'hold': 'Rally - minions gather around you and guard.',
  'alt': 'Empower nearby minions with 30% speed for 5 s. Cooldown 10 s.',
  'move': 'Average; minions do the work.',
  'skills': [['Forge Construct',
              'Spend shards to build one construct keyed to the last element. Default to a physical guardian. '
              'Replacement grants no shards.'],
             ['Sacrifice',
              'Sacrifice a non-companion summon for area damage based on life. Recover one shard total. No death '
              'duplicates.']],
  'path': ['Command bonus +10%',
           'Empower also heals minions',
           'Later constructs cost eight shards. First remains five.'],
  'uniques': ['Legendary: Smoke also grants allies 15% damage while inside. Overlapping trails do not stack.',
              'Mythic: Every fifth damaging command grants one temporary spirit for 5 s. No shard drops. One '
              'active.',
              'God-Slayer: Every fifth command that results in a boss hit earns a boss imprint. Spend it on a '
              'construct to copy a safe version of one attack. No immunity or phase changes.'],
  'weakness': 'Weak alone; minions die to area damage.',
  'second': 'Leave a 4 s smoke route allies follow while rallying. A single blessing grants 10% damage reduction '
            'to its bearer or allies near the planted relic.',
  'context': 'F transfers the blessing to a targeted ally, the wielder or a relic planted on empty ground.',
  'acceptance': 'Equip on a non-summoner with zero shards. Lose the entire pack. A construct must be affordable '
                'within 15 combat seconds without kills.'}]

CONTROLS = {'LMB': 'Ground moves. Enemy tap attacks. Holding repeats basics and follows the target. Release stops repeat.',
 'Shift + LMB': 'Dedicated family hold technique. Also offer a separate rebindable key and toggle.',
 'RMB': 'Family action. Dispatch once per press unless explicitly held.',
 'Q / R': 'First and second signature. R never reloads.',
 'W / T': 'Primary and secondary class actions. In WASD mode remap W skill to 2.',
 'E / Space': 'Universal evade',
 'X': 'Swap set',
 'F': 'Context action shown beside the weapon meter',
 'Attack in place': 'Use a separately bound key or toggle. Shift is reserved for the weapon technique.'}

PHASES = [['sword', 'greatsword', 'spear', 'heavy_ruler'],
 ['daggers', 'claws', 'gauntlets', 'greataxe'],
 ['halberd', 'flail_shield', 'war_fan'],
 ['bow', 'crossbow', 'firearm'],
 ['wand', 'staff', 'ring', 'artifact']]

GLOBAL_RULES = ['Every family keeps the same universal evade (dodge roll), so no weapon loses its only escape.',
 'Buffer one direction and one target input; allow cancelling between committed hits. Never queue a whole chain '
 'on release.',
 'The ready sound, the loaded icon and permission to fire happen on the same frame (reload, draw, charge).',
 'Balance by exposure: compare damage per second of a whole encounter, including approach, misses and reloads, '
 'not dummy damage.',
 'Show the active weapon, its resource and its next action on screen; hide no bonus behind a stat sheet.',
 'Prototype control timings apply only to dual-purpose inputs. Resolve tap versus hold at 0.18 s. Begin charge at '
 'press. A hold never also fires the tap. Ordinary attacks and dedicated techniques respond immediately.',
 'Budget at most 0.45 s before an ordinary cancel and 0.6–0.9 s for a heavy committed strike. Voluntary charging '
 'can be abandoned. Show the commitment point.',
 'Bosses convert forced displacement, fear, execution and hard disables into stagger. Repeated control within 6 s '
 'contributes 100%, 50%, 25%, then zero until reset. Explicit boss-specific effects take precedence.',
 'Share death prevention across both sets for 60 s. Overlapping invulnerability uses the longest remaining '
 'duration. Only one non-evade immunity may start per 3 s. Universal evade remains available.',
 'Only direct paid or basic contacts trigger refunds and copies. Echoes, reflections, pets and secondary pulses '
 'cannot recursively trigger more copies. A named companion command counts only once after damage.',
 'Each rarity must work independently. No automatic inheritance. Preserve confirmed ammo, resource caps, expiry '
 'times, encounter counters and shared cooldowns across swaps and saves. Never replay pending damage on load.',
 'All numerical values are provisional. Test at matched level, equipment budget and encounter seeds against '
 'packs, elites, Malakor and Vespera. Target sustained boss output within 15% and pack clear times within 25% of '
 'the family mean. Report exceptions and deaths alongside damage.',
 'Blind test basic chains without colours or item names. Record the second input, first contact, longest lock, '
 'approach, misses, recovery and reload. Repeat from empty resources with no kills or external summons.']

def main(root):
    assert len(F)==18 and sorted(k for group in PHASES for k in group)==sorted(f['id'] for f in F)
    assert len({f['id'] for f in F})==18 and all(len(f['skills'])==2 and len(f['path'])==len(f['uniques'])==3 and f['acceptance'] and f['context'] for f in F)
    os.makedirs(os.path.join(root, 'data'), exist_ok=True); os.makedirs(os.path.join(root, 'docs'), exist_ok=True)
    out = {'version': 2, 'status': 'design draft - not yet in the game', 'title': 'Weapon movesets',
           'principles': [
               'Each family has its own core verb, resource rhythm and right-click action; no two families share a moveset.',
               'Basic attack (LMB), hold action, right-click and two signature skills are weapon-locked (like Path of Exile 2).',
               'Each family has a three-rank Weapon Path earned by using it (like Diablo IV weapon expertise).',
               'Legendary, Mythic and God-Slayer items change HOW a moveset plays, not only numbers (like Last Epoch legendaries and D2 runewords).',
               'Every family has a clear weakness so builds are a choice.'],
           'controls': CONTROLS, 'prototypeOrder': PHASES, 'globalRules': GLOBAL_RULES, 'themes': THEMES, 'families': F,
           'research': ['docs/research/codex_arpg_mechanics.md', 'docs/research/claude_themes_and_community.md']}
    json.dump(out, open(os.path.join(root, 'data/weapon_movesets.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    L = ['# Ashen Covenant — Weapon movesets (design draft)', '',
         '_Generated by `scripts/build_weapon_movesets.py`. Design only: not yet wired into the game. Research: `docs/research/` (Codex: ARPG mechanics; Claude: themes and community)._', '',
         '## Principles', ''] + [f'- {p}' for p in out['principles']] + ['', '## Rules for every weapon (from Codex\'s research)', ''] + [f'- {r}' for r in GLOBAL_RULES] 
    L += ['', '## Proposed controls', ''] + [f'- **{k}** — {v}' for k,v in CONTROLS.items()]
    names = {f['id']: f['name'] for f in F}
    L += ['', '## Prototype order', ''] + [str(i)+'. '+', '.join(names[k] for k in group) for i,group in enumerate(PHASES,1)]
    L += ['', '## Theme hooks', '']
    L += [f'- **{k}** — {v}' for k, v in THEMES.items()]
    L += ['', '## At a glance', '', '| Family | Core verb | Rhythm in one line | Weakness |', '|---|---|---|---|']
    L += [f"| {f['name']} | {f['verb']} | {f['rhythm'].split('. ')[0].rstrip('.')}. | {f['weakness']} |" for f in F]
    for f in F:
        L += ['', f"## {f['name']} — {f['verb']}", '', f"_{f['feel']}_ Theme: **{f['theme']}**.", '',
              f"- **Rhythm:** {f['rhythm']}", f"- **Basic chain (LMB):** " + ' → '.join(f['basic']),
              f"- **Second mechanic:** {f['second']}", f"- **Technique (Shift + LMB):** {f['hold']}", f"- **Right-click:** {f['alt']}", f"- **Context (F):** {f['context']}", f"- **Movement:** {f['move']}"]
        L += [f"- **Skill — {n}:** {d}" for n, d in f['skills']]
        L += ['- **Weapon Path:** ' + '; '.join(f'rank {i+1}: {p}' for i, p in enumerate(f['path']))]
        L += [f'- {u}' for u in f['uniques']] + [f"- **Weakness:** {f['weakness']}", f"- **Acceptance check:** {f['acceptance']}"]
    open(os.path.join(root, 'docs/WEAPON_MOVESETS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(len(F), 'families')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
