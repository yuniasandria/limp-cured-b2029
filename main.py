"""Umbrella excuse, one sentence."""
import os

LINE = "You faked a limp with me on the 7:15 bus for 96 mornings to take Mrs Hart's seat, so today I flipped and let you sprint for the doors, cured.\n"

out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w") as f:
    f.write(LINE)
