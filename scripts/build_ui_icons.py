"""Generates the HUD/menu and skill icons as SVG into assets/ui/hud and assets/ui/skills (64x64, gold on dark)."""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '.'
G, D = '#c89b3c', '#1a1612'
def svg(body, bg=True):
    frame = f'<rect x="2" y="2" width="60" height="60" rx="6" fill="#141820" stroke="#6b5a33" stroke-width="2"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{frame}<g fill="none" stroke="{G}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>'
HUD = {
 "bag": '<path d="M18 26h28l-3 26H21z"/><path d="M25 26c0-8 14-8 14 0"/><path d="M24 36h16"/>',
 "character": '<circle cx="32" cy="22" r="8"/><path d="M17 52c2-12 28-12 30 0"/>',
 "skills": '<path d="M16 16h14c2 0 2 2 2 2v32c0-2-2-3-4-3H16z"/><path d="M48 16H34c-2 0-2 2-2 2v32c0-2 2-3 4-3h12z"/>',
 "passives": '<circle cx="32" cy="16" r="5"/><circle cx="18" cy="44" r="5"/><circle cx="46" cy="44" r="5"/><circle cx="32" cy="34" r="4"/><path d="M32 21v9M29 37l-8 4M35 37l8 4"/>',
 "map": '<path d="M12 18l13-5 14 5 13-5v33l-13 5-14-5-13 5z"/><path d="M25 13v33M39 18v33"/>',
 "potion": '<path d="M27 12h10M28 12v10l-9 14c-4 8 2 16 13 16s17-8 13-16l-9-14V12" fill="#7a1b22"/><path d="M22 40h20"/>',
 "pause": '<path d="M25 18v28M39 18v28"/>',
 "slot_empty": '<path d="M24 32h16M32 24v16" stroke="#3a3126"/>',
}
SK = {
 "attack_melee": '<path d="M16 48L44 20"/><path d="M40 16l8 8"/><path d="M14 42l8 8"/>',
 "attack_ranged": '<path d="M18 46A26 26 0 0 1 46 18"/><path d="M18 46L46 18"/><path d="M40 18h6v6"/>',
 "dash_strike": '<path d="M12 32h30"/><path d="M36 22l12 10-12 10"/><path d="M12 24h14M12 40h14" stroke-width="2"/>',
 "whirlwind": '<path d="M32 14a18 18 0 1 1-17 12"/><path d="M15 18v8h8"/><circle cx="32" cy="32" r="5"/>',
 "leap_slam": '<path d="M14 44c6-22 30-22 36 0"/><path d="M12 50h40"/><path d="M44 38l6 6-8 2"/>',
 "volley": '<path d="M14 50L46 16M22 52L50 26M12 40L38 12"/><path d="M40 16h6v6"/>',
 "blink_strike": '<circle cx="20" cy="40" r="6" stroke-dasharray="3 3"/><path d="M28 34l14-14"/><path d="M36 18h8v8"/><path d="M46 38l-6 10" />',
 "frenzy": '<path d="M32 12c10 12 14 18 14 26a14 14 0 0 1-28 0c0-8 4-14 14-26z" fill="#5a1418"/><path d="M26 40l6-8 6 8"/>',
 "nova": '<circle cx="32" cy="32" r="6"/><circle cx="32" cy="32" r="14" stroke-dasharray="4 4"/><circle cx="32" cy="32" r="22"/>',
 "piercing_shot": '<path d="M10 32h44"/><path d="M46 24l8 8-8 8"/><path d="M22 26v12M32 26v12" stroke-width="2"/>',
 "chain": '<path d="M12 18l10 10-6 4 12 14-4 4 16 6-8-12 6-2-10-14 6-4z"/>',
 "rain": '<path d="M16 26a10 10 0 0 1 18-8 8 8 0 0 1 14 8z"/><path d="M22 34l-3 8M32 34l-3 8M42 34l-3 8M27 46l-2 6M37 46l-2 6"/>',
 "orbit": '<circle cx="32" cy="32" r="5"/><ellipse cx="32" cy="32" rx="20" ry="12"/><circle cx="52" cy="32" r="3" fill="#c89b3c"/><circle cx="12" cy="32" r="3" fill="#c89b3c"/>',
 "evade": '<path d="M14 44c8 4 20 4 30-6"/><path d="M38 34l8 2-2 8"/><circle cx="22" cy="22" r="6"/>',
}
for d, items in (("hud", HUD), ("skills", SK)):
    os.makedirs(os.path.join(root, 'assets', 'ui', d), exist_ok=True)
    for k, body in items.items(): open(os.path.join(root, 'assets', 'ui', d, k + '.svg'), 'w').write(svg(body))
print(len(HUD), 'hud icons,', len(SK), 'skill icons')

# Armor slot icons (item art placeholders until real armor art exists) + settings gear
ITEMS = {
 "helm": '<path d="M16 38c0-14 7-22 16-22s16 8 16 22v8H38V34H26v12H16z"/><path d="M32 16v10"/>',
 "chest": '<path d="M22 14l10 6 10-6 8 6-4 10v20H18V30l-4-10z"/><path d="M32 20v30M24 34h16"/>',
 "gloves": '<path d="M22 50V30l-4-8 4-2 4 6V14h4v14-16h4v16-14h4v16-10h4v22l-4 10z"/>',
 "boots": '<path d="M20 12h12v26l14 4c3 1 4 4 4 8H20z"/><path d="M20 26h12"/>',
 "cloak": '<path d="M24 12h16l4 6 6 32-10-4-8 6-8-6-10 4 6-32z"/><path d="M28 12c0 6 8 6 8 0"/>',
 "ring": '<circle cx="32" cy="38" r="12"/><path d="M26 22l6-8 6 8-6 6z" fill="#c89b3c"/>',
 "amulet": '<path d="M14 12c4 14 10 20 18 22 8-2 14-8 18-22"/><path d="M32 34l7 8-7 10-7-10z" fill="#7a1b22"/>',
}
os.makedirs(os.path.join(root, 'assets', 'ui', 'items'), exist_ok=True)
for k, body in ITEMS.items(): open(os.path.join(root, 'assets', 'ui', 'items', k + '.svg'), 'w').write(svg(body, bg=False))
open(os.path.join(root, 'assets', 'ui', 'hud', 'settings.svg'), 'w').write(svg('<circle cx="32" cy="32" r="8"/><path d="M32 12v8M32 44v8M12 32h8M44 32h8M18 18l6 6M40 40l6 6M46 18l-6 6M18 46l6-6"/>'))
open(os.path.join(root, 'assets', 'ui', 'hud', 'swap.svg'), 'w').write(svg('<path d="M16 24h28l-6-6M48 40H20l6 6"/>'))
print(len(ITEMS), 'item icons')

# Element variants of the generated skill icons. Keep the artwork transparent.
import copy
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from html import escape

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
base = Path(root)
skill_dir = base / "assets/ui/skills"
element_dir = skill_dir / "elements"
element_dir.mkdir(parents=True, exist_ok=True)
elements = ("physical", "fire", "frost", "storm", "blood", "void", "holy", "poison")
library = json.loads((base / "data/skill_runtime.json").read_text(encoding="utf-8-sig"))

def tag(name):
    return f"{{{NS}}}{name}"

def tinted_icon(path, color):
    original = ET.parse(path).getroot()
    root_svg = ET.Element(tag("svg"), {"viewBox": "0 0 64 64", "width": "64", "height": "64"})
    defs = ET.SubElement(root_svg, tag("defs"))
    glow = ET.SubElement(defs, tag("filter"), {"id": "glow", "x": "-50%", "y": "-50%", "width": "200%", "height": "200%", "color-interpolation-filters": "sRGB"})
    ET.SubElement(glow, tag("feGaussianBlur"), {"stdDeviation": "2.5"})
    art = ET.Element(tag("g"))
    for child in original:
        # The first rectangle is the shared opaque icon frame.
        if child.tag == tag("rect") and child.get("x") == "2" and child.get("width") == "60":
            continue
        shape = copy.deepcopy(child)
        for node in shape.iter():
            for attr in ("fill", "stroke"):
                value = node.get(attr)
                if value and value != "none":
                    node.set(attr, color)
        art.append(shape)
    halo = copy.deepcopy(art)
    halo.set("filter", "url(#glow)")
    halo.set("opacity", "0.7")
    root_svg.append(halo)
    root_svg.append(art)
    return ET.tostring(root_svg, encoding="unicode")

icons = sorted(skill_dir.glob("*.svg"))
for icon in icons:
    for element in elements:
        color = library["elements"][element]["color"]
        (element_dir / f"{icon.stem}_{element}.svg").write_text(tinted_icon(icon, color), encoding="utf-8")

head = """<!doctype html>
<html lang="en"><meta charset="utf-8"><title>Element skill icons</title>
<style>body{background:#141820;color:#e2dcd0;font:14px system-ui;margin:24px}table{border-collapse:collapse}th,td{padding:6px 10px;text-align:center;border-bottom:1px solid #343943}th:first-child{text-align:left}img{width:48px;height:48px;display:block}thead{position:sticky;top:0;background:#141820}</style>
<h1>Element skill icons</h1><table><thead><tr><th>Mechanic</th>"""
sheet = [head, *(f"<th>{e.title()}</th>" for e in elements), "</tr></thead><tbody>"]
for icon in icons:
    sheet.append(f"<tr><th>{escape(icon.stem)}</th>")
    for element in elements:
        filename = f"{icon.stem}_{element}.svg"
        sheet.append(f'<td><img loading="lazy" src="../assets/ui/skills/elements/{escape(filename)}" alt="{escape(icon.stem)} {element}"></td>')
    sheet.append("</tr>")
sheet.append("</tbody></table></html>")
(base / "docs/element_icon_sheet.html").write_text("".join(sheet), encoding="utf-8")
print(f"Generated {len(icons) * len(elements)} element icons and contact sheet")
