"""Build the playable runtime subset from the generated skill library."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = json.loads((ROOT / "data/skill_library.json").read_text(encoding="utf-8"))
    runtime = dict(source)
    for key in ("skills", "modifiers", "fusions"):
        runtime[key] = [entry for entry in source[key] if entry.get("testPool") is True]
    # Merged spells reference their two halves; keep those even when they are not in the test pool.
    keep = {sk["id"] for sk in runtime["skills"]}
    need = {part for sk in runtime["skills"] if sk.get("kind") == "merge" for part in sk["parts"]}
    runtime["skills"] += [sk for sk in source["skills"] if sk["id"] in need - keep]
    # Counts and spellbook totals describe the full design catalogue.
    destination = ROOT / "data/skill_runtime.json"
    destination.write_text(json.dumps(runtime, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {destination}: {len(runtime['skills'])} skills, "
          f"{len(runtime['modifiers'])} modifiers, {len(runtime['fusions'])} fusions")


if __name__ == "__main__":
    main()
