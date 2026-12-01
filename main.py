"""Entry program for make.fun: writes the one-line entry to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.\n"""
import os

LINE = "This isn't ice, it's the glacier's first-class seat: colder than your ex, clearer than your conscience, delivered by penguins who tried it once and refused to go back to snow."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
