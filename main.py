#!/usr/bin/env python3
"""Vibe Check entry (u-pucuys-vibe-check-d15fe71b).

The whole codebase is this one file, and its whole job is to write one
sentence about itself to /output/entry.txt. No imports, no functions,
no dependencies: just the line, written out, exactly as it stands.

The line is deterministic by construction: a fixed string constant, no
input, no randomness, no clock, no network. Two runs write byte-identical
output, and the gate (UTF-8, 1-199 characters, not only whitespace) passes
with 112 characters on a single line.
"""

LINE = "This program imports nothing, calls nothing, and prints the only sentence it knows like it wrote the dictionary."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
