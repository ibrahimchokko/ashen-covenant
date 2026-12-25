# World pass | Level design brief

Design only. Wait for user approval before rendering work. Codex owns paths and encounter visibility, Claude owns rendering and UI review. Use [regions](WORLD_REGIONS.md) for geography and [Act II](ACT2_PLAN.md) for the playable sequence.

## First playable comparison

Start with Ashfall Road approaching the Broken Gate and the last font through the Martyr Crypt into the Vein Sanctum. Capture the same walk and fight before and after. Keep collision, spawn points, camera limits and loot unchanged. Use Dota 2 as a reference for separating travel lanes from dense edges and Last Epoch for reading combat over textured floors. Build original silhouettes and materials.

| Biome and route | Grass and foliage | Light and ambience |
|---|---|---|
| I · Follow watchtower gaps to the split gate. A fallen pine frames the optional trench. | Bent wet grass on verges, black pine clusters behind ruins, bare muddy wheel tracks | Cool rain light, warm beacon pools, rain on timber giving way to wind at the gate |
| II · Frame the three fonts between pillars, then reveal the crypt arch and open onto the dais. | Reeds along drowned steps, moss at waterlines, bare marble in the sanctum | Low blue reflections, steady ivory candles, drips and distant voices. Reserve moving crimson for danger |
| III · Sight the leaning tower across each bridge. Pause between construct packs at core overlooks. | Grass through brass joints, ivy along outer rails, clear bridge centres | Diffuse storm sky, warm brass edges, gear ticks and distant thunder without full-screen flashes |
| IV · Use chain pylons to count progress across the bridge toward the forge. | Scorched tufts in refuge cracks only, fractured basalt along exposed edges | Slag lights cliff faces below the deck. Keep the deck matte. Chain strain yields to furnace rumble |
| V · Align broken monoliths toward each rift, then reveal the final court in silence. | Sparse pale blades at anchored islands, empty shard edges and court | Soft rim light against a dark sea, distant stone resonance fading as each rift closes |

## Placement and approval checks

- Alternate sheltered departure, narrow approach, open pack fight, quiet sightline and arena. Show the next landmark or its framing cue at every fork. Side paths terminate in a visible reward or shortcut.
- Keep the central 60% of walkable paths free of tall props. Fade foreground cover over actors and pickups. Keep boss floors clear of swaying plants, sharp shadows and moving reflections. Draw danger outlines above ground decoration. Pair colour with shape.
- At 82%, 92% and 102% zoom, check both routes in motion and greyscale. Require zero hidden exits, pickups or broken warning outlines through a full cleave, slam and Vespera hazard cycle. Test the linen hero and a fully armoured hero with five summons.
- Compare three identical 60-second runs per slice on the same device. Target at most 10% increase in median of run-level p95 frame times. Reduce distant foliage and particles first. Reduced motion disables sway and weather streaks. Ambient sound ducks under attack cues and never carries required information alone.
- Review the two slices with the user before extending across Acts I and II. Acts III–V remain art direction until their layouts are playable.

## Level design review | First two routes only

**Retain the current density for user review.** The main lanes read clearly in the seven [matched views](../review/world_pass/index.html). I compared the 92% pairs, colour and greyscale combat sheets and placement rules. The measurements below use painted path widths as proxies for travel lanes. They do not certify every projected prop or side path in motion.

### Ashfall Road to Broken Gate

- **Grass and props.** The dark pine line and verge clumps frame the brighter paving. Thinning east of x = 2080 lets the forge and gate take over as landmarks. In view 3 the pine beside the lit beacon crowds the left edge of the spur, but the flame and approach remain distinct. Keep the gap open. Omit the fallen pine while there is no trench destination.
- **Central 60%.** The broadest paving placement band extends 93 px either side of the road centre. Its middle 60% extends 55.8 px each way. Grass roots start at least 56 px out. The signs sit 72 px out and the added pine stands stay off the main lane in views 1–4. This leaves little margin for leaning grass at the widest points. No tall prop visibly splits the centre.
- **Malakor.** The grass exclusion around (2380, 950) leaves the fight open. The gate and forge frame the cleave and slam. One risk remains. Puddle centres can reach x = 2460 inside the arena and can emit animated rings. The painted highlights are static. Check the rings against the cleave edge during rain. If they compete, suppress arena ripples first and keep the road texture.

### Sunken Nave through Martyr Crypt to Vein Sanctum

- **Reeds and props.** View 5 gains a readable shoreline without a continuous reed wall. Ivory lamps distinguish the pillars from the red font. In view 6 the pillar overlaps the hero beside the font. The fade helps, but the silhouette loses contrast. Check a pickup at the pillar base while crossing behind it before adding any more props.
- **Central 60%.** The runner spans y = 876–1024. Its middle 88.8 px runs from y = 905.6 to 994.4. The pillars flank that strip in views 6–7. Even the nearest pool edges are hundreds of pixels away. The runner ends at x = 2120, giving a clear transition onto marble. The stills do not establish continuous clearance on every turn through the crypt.
- **Vespera.** No reeds or pool reflections cross the dais. The quieter marble surround separates the runner from the fixed gold circle. Sweep, pulse and ring remain distinguishable in the stills. Check the expanding ring as it crosses the gold rim in greyscale.

### Remaining approval checks

Claude reports 99.2% minimum cleave outline visibility and 100% for the other sampled warnings. The cleave figure alone cannot establish an unbroken outline. Walk both routes at 82%, 92% and 102% with a linen hero and an armoured hero with five summons. Check the two overlaps above, exits, pickups and full boss cycles in motion. Record any lost outline by zoom and location. The reported p95 changes (+4.4% and −2.9%) meet the budget before sound. Combined performance with sound remains unverified here. Hold expansion until the user reviews both routes.
