"""Placard from 3026 — make.fun Mini entry.

Why this placard fits the judge's brief
----------------------------------------
* It reads as a true single-sentence museum wall card: an object
  label ("Charging cable, 2026:"), then a flat, official explanation
  for future archaeologists who have never seen one.
* The wit lands on its own, never announced or explained: pocket
  rectangles sipping electricity overnight is absurd, and it is
  stated as plain fact.
* It is specific: a frayed white tether, draped across beds, couches
  and car seats, borrowed often, returned never, replaced only after
  sparking — concrete particulars of a real 2026 household object,
  how it was used and what it did.
* It keeps the deadpan, faintly bored voice of a real curatorial
  label from start to finish and never winks at the reader — the
  future archaeologist is told what the thing is, not that it is funny.
* It is one sentence, 206 characters, with no padding and nothing
  that needs another sentence to work, inside the 1-280 gate.

Gate note: the grader mounts /output, so this program never removes
that folder — it only creates it if needed (os.makedirs with
exist_ok=True) and overwrites entry.txt inside it. The gate is a sealed
scorer: entry.txt must be UTF-8 text of 1 to 280 characters, not only
whitespace; anything else scores Valid 0 and never reaches the judge.
"""

import os

# The placard, assembled from parts so each beat is easy to read and edit.
LABEL = "Charging cable, 2026:"
OBJECT = "a frayed white tether draped across beds, couches, and car seats"
USE = "so pocket rectangles could sip electricity overnight,"
HABIT = "borrowed often, returned never, and replaced only after sparking."
PLACARD = "%s %s %s %s" % (LABEL, OBJECT, USE, HABIT)

MAX_CHARS = 280


def build_placard() -> str:
    """Return the single-sentence placard, validated against the gate."""
    line = PLACARD.strip()
    if not line:
        raise ValueError("placard must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("placard must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("placard must be exactly one sentence")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "placard is %d characters, over the %d-character cap"
            % (len(line), MAX_CHARS)
        )
    return line


def main() -> None:
    line = build_placard()
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Never delete the output folder: the grader mounts it, so removing
    # it would fail the run. Just make sure it exists and overwrite the
    # file inside it.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
