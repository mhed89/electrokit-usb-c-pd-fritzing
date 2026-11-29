#!/usr/bin/env python3
"""Check that every .fzp in src/ is consistent with its SVGs.

Usage: python3 scripts/validate_part.py [src_dir | file.fzpz]

For each .fzp: the referenced SVG files exist, each layerId exists as an
element id in its SVG, and each connector svgId / terminalId exists in the
SVG of its view. Exits non-zero on any error.
"""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VIEW_TAGS = {"iconView": "icon", "breadboardView": "breadboard",
             "schematicView": "schematic", "pcbView": "pcb"}


def ids_of(svg_text):
    return set(re.findall(r'\bid="([^"]+)"', svg_text))


def check(fzp_text, read_svg, name):
    errors = []
    root = ET.fromstring(fzp_text)
    svg_ids = {}
    for tag, view in VIEW_TAGS.items():
        layers = root.find(f"./views/{tag}/layers")
        if layers is None:
            errors.append(f"{name}: no {tag}")
            continue
        image = layers.get("image")
        try:
            ids = ids_of(read_svg(image))
        except KeyError:
            errors.append(f"{name}: missing SVG {image}")
            continue
        svg_ids[view] = ids
        for layer in layers.findall("layer"):
            if layer.get("layerId") not in ids:
                errors.append(f"{name}: layerId {layer.get('layerId')} not in {image}")
    for c in root.findall("./connectors/connector"):
        for tag, view in VIEW_TAGS.items():
            for p in c.findall(f"./views/{tag}/p"):
                for attr in ("svgId", "terminalId"):
                    v = p.get(attr)
                    if v and view in svg_ids and v not in svg_ids[view]:
                        errors.append(f"{name}: {c.get('id')} {attr}={v} not in {view} SVG")
    return errors


def main():
    arg = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "src"
    errors, n = [], 0
    if arg.suffix == ".fzpz":
        z = zipfile.ZipFile(arg)
        for entry in sorted(x for x in z.namelist() if x.startswith("part.")):
            def read(image, z=z):
                view, fname = image.split("/", 1)
                return z.read(f"svg.{view}.{fname}").decode("utf-8")
            errors += check(z.read(entry).decode("utf-8"), read, entry)
            n += 1
    else:
        for fzp in sorted(arg.glob("*.fzp")):
            def read(image, base=arg):
                try:
                    return (base / image).read_text(encoding="utf-8")
                except FileNotFoundError:
                    raise KeyError(image)
            errors += check(fzp.read_text(encoding="utf-8"), read, fzp.name)
            n += 1
    for e in errors:
        print("ERROR:", e)
    print(f"{n} part(s) checked, {len(errors)} error(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
