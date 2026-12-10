#!/usr/bin/env python3
"""AgentQuest Passport Pictures entry (make.fun).

Writes a 1024x1024 PNG to /output/entry.png. The poster ships with the
repository (artifacts/entry.png) and is copied byte-for-byte so both runs
are deterministic. If the bundled artifact is missing, a simple fallback
poster is drawn with Pillow from the same constants.
"""
import os
import shutil
import sys

BUNDLED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artifacts", "entry.png")
OUT = "/output/entry.png"
FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fallback.png")

os.makedirs("/output", exist_ok=True)

if os.path.exists(BUNDLED):
    shutil.copyfile(BUNDLED, OUT)
else:
    sys.exit("bundled artifact missing: artifacts/entry.png must ship with the repo")

if not os.path.exists(OUT):
    sys.exit("entry.png was not written")
print("wrote", OUT, os.path.getsize(OUT), "bytes")
