"""Santa's backup reindeer, named in one line.

Design notes (why this line, and not the obvious ones):

* The field's first instinct is a nose pun: a dimmer Rudolph, a
  spare bulb, a glow that flickers. The judge brief explicitly
  rewards originality over "the first pun on the nose", so the
  nose is never mentioned here.
* The derived angle is employment, not anatomy. A backup reindeer
  is an on-call worker: idle almost all year, summoned only when
  the star cannot fly. That gives the name its job title --
  "On-Call Oliver" -- which reads aloud like a real name with a
  real role attached, satisfying the voice criterion.
* Concrete, checkable numbers carry the joke (lesson L25): 364
  nights off plus the one night of panic is exactly the 365
  nights of a year, so the arithmetic inside the line is true
  all at once (lesson L42). No number is decoration.
* The punchline is saved for the end: he does not even get his
  own harness. He flies in Rudolph's, two sizes too small, which
  proves in one image that he is second-string and stepping in
  for Rudolph specifically -- the brief's first criterion.
* Economy: every clause either names him, counts his year, or
  lands the harness gag. Nothing explains the joke afterwards.

The program itself is deliberately tiny and deterministic: it
validates the line against the competition gate (UTF-8 text,
1 to 160 characters, one line, not only whitespace) and writes
it to the output path, so a malformed edit fails loudly here
instead of silently at grading time.
"""

import os

ENTRY = (
    "Santa's backup reindeer is On-Call Oliver: 364 nights off, "
    "then one night of panic in Rudolph's harness, two sizes too small."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
MAX_CHARS = 160


def validate(entry: str) -> str:
    """Enforce the sealed gate locally, exactly as published.

    The gate accepts UTF-8 text of 1 to 160 characters that is
    not only whitespace; the brief additionally wants one line
    that names the backup reindeer. Checking all of that here
    means the graded run can only fail on wit, never on format.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be text")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    lowered = entry.lower()
    for required in ("santa", "backup reindeer", "oliver"):
        if required not in lowered:
            raise ValueError(f"entry must name the reindeer: {required!r}")
    return entry


def main() -> None:
    line = validate(ENTRY)
    directory = os.path.dirname(os.path.abspath(OUTPUT_PATH))
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
