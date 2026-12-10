"""Writes one error message for an everyday human problem to /output/entry.txt."""
from pathlib import Path

ENTRY = "ERR_TOASTER_409: your toast popped up burnt at breakfast, and your four-year-old is on the phone to Grandma saying you burned the kitchen down again."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(ENTRY)
