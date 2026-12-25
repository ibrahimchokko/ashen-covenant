# Ashen Covenant

A dark-fantasy action RPG that runs in a browser tab. It has twelve classes, fourteen weapon families, two playable acts and two bosses. The setting, story and characters are original.

- `game/` is the finished build. It is plain HTML and JavaScript with nothing to compile.
- `scripts/` holds the Python and JavaScript that make the characters, enemies, items, skills and sound, plus the automated tests.
- `docs/` holds the game design, story, world and weapon documents.

## Play it on your own computer

    cd game
    python -m http.server 8000

Then open http://localhost:8000. Double-clicking the file does not work, because browsers block game data loaded from disk. Use a computer with a mouse.

## How it is made

- The heroes, enemies, bosses and townspeople are sculpted with the clay engine of [Asset Forge](https://github.com/ibrahimchokko/AssetForge), my own 3D tool. They stand in the 3D world and turn to face where they walk and aim. Each piece of armour is separate, so a hero can wear what they find.
- The first versions came from `scripts/build_heroes3d.py` and `scripts/build_foes3d.py`, which write the 3D models directly. The skeleton and the movements still come from there.
- `scripts/game_audio.js` makes all sound and music while the game loads. There are no audio files.
- The world is drawn with three.js (MIT licence, included in `game/assets/vendor/three`).

The scripts and tests expect the full working project, with the source art and `act1_prototype.html`, so they will not all run from this copy.
