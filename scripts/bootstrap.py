#!/usr/bin/env python3
questions = [
    ("Objective", "What is the core objective?"),
    ("Game", "Prototype | MVP | Production | Platform"),
    ("Actors", "Primary users/actors"),
    ("MVP_IN", "Must-have MVP features"),
    ("MVP_OUT", "Explicitly excluded features")
]

spec = "# Project Spec\n\n"
for k,q in questions:
    ans = input(q + "\n> ")
    spec += f"## {k}\n{ans}\n\n"

open("spec/project_spec.md","w").write(spec)
print("Spec generated.")
