#!/usr/bin/env python3
"""Insert CUSTOM/parifat-overrides.filter into NeverSink filters right after the OVERRIDE waypoint.
Writes 'Parifat - <strictness>.filter' to the repo root. Run again after syncing the fork."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
block = (root / "CUSTOM" / "parifat-overrides.filter").read_text(encoding="utf-8")
marker = '# !! Waypoint c0.start : "Start - Override ALL rules" : "Gold"\n'
for name in ["1-REGULAR", "2-SEMI-STRICT"]:
    src = root / f"NeverSink's filter 2 - {name}.filter"
    text = src.read_text(encoding="utf-8")
    assert marker in text, f"override marker not found in {src.name}"
    out = text.replace(marker, marker + "\n" + block, 1)
    (root / f"Parifat - {name}.filter").write_text(out, encoding="utf-8")
    print("wrote", f"Parifat - {name}.filter")
