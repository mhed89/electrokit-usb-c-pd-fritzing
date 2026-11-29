#!/usr/bin/env python3
"""Rebuild fritzing/electrokit-usb-c-pd-triggermodul.fzpz from src/.

Usage: python3 scripts/build_fzpz.py

A .fzpz is a flat zip: each .fzp is stored as part.<name>.fzp and each SVG as
svg.<view>.<file>. The output is reproducible (fixed timestamps, sorted entries),
so rebuilding without source changes gives a byte-identical file.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "fritzing" / "electrokit-usb-c-pd-triggermodul.fzpz"
VIEWS = ("breadboard", "schematic", "pcb", "icon")


def main():
    fzps = sorted(SRC.glob("*.fzp"))
    if not fzps:
        raise SystemExit(f"no .fzp files in {SRC}")
    entries = [(f"part.{p.name}", p) for p in fzps]
    for view in VIEWS:
        for svg in sorted((SRC / view).glob("*.svg")):
            entries.append((f"svg.{view}.{svg.name}", svg))

    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for arcname, path in sorted(entries):
            info = zipfile.ZipInfo(arcname, date_time=(2026, 11, 29, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, path.read_bytes())
    print(f"wrote {OUT.relative_to(ROOT)} ({len(entries)} entries, {len(fzps)} parts)")


if __name__ == "__main__":
    main()
