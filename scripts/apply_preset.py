#!/usr/bin/env python3
import sys, json

preset = sys.argv[1]
data = json.load(open("presets/presets.json"))

p = data[preset]
with open("spec/project_spec.md","a") as f:
    f.write("\n## Tech Stack & Constraints\n")
    for k,v in p.items():
        f.write(f"- {k}: {v}\n")

print("Preset applied.")
