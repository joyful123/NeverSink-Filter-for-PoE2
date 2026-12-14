#!/usr/bin/env python3
"""Insert CUSTOM/2h-sword-str-overrides.filter into NeverSink filters right before section [[0500]]
(after Exotic Bases, Exceptional Items and Recombinator mods, so valuable bases keep NeverSink's loud styling).
Writes '2H Sword Str Melee - <strictness>.filter' to the repo root. Run again after syncing the fork."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
block = (root / "CUSTOM" / "2h-sword-str-overrides.filter").read_text(encoding="utf-8")
HEADER = "# [[0500]] Rare Item Decorators\n"
for name in ["1-REGULAR", "2-SEMI-STRICT"]:
    src = root / f"NeverSink's filter 2 - {name}.filter"
    text = src.read_text(encoding="utf-8")
    first = text.index(HEADER)                      # table of contents entry
    sec = text.index(HEADER, first + 1)             # real section header
    start = text.rindex("#=====", 0, sec)           # the ==== line above it
    start = text.rindex("\n", 0, start) + 1
    out = text[:start] + block + text[start:]
    (root / f"2H Sword Str Melee - {name}.filter").write_text(out, encoding="utf-8")
    print("wrote", f"2H Sword Str Melee - {name}.filter")
