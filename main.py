#!/usr/bin/env python3
"""Name Santa's backup reindeer in one line.

Fresh angle for the resubmission: not an on-call understudy, but an
insurance deductible. A backup you only get to use after paying the
first chunk of damage yourself is exactly how a second-string
reindeer would work in Santa's operation -- and the $500 figure
makes the arrangement concrete instead of a generic pun.
"""

# The single deliverable line, measured by the validator below.
LINE = (
    "Deductible — Santa's backup reindeer, "
    "called only after the first $500 of sleigh damage."
)

# Gate from the competition brief: UTF-8 text, 1 to 160 characters,
# not only white space, delivered as one line.
MAX_CHARS = 160
MIN_CHARS = 1


def render() -> str:
    """Return the naming line exactly as it should be judged."""
    return LINE


def validate(text: str) -> str:
    """Enforce every limit in the brief before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 160 characters that
    is not only white space. The brief also demands exactly one
    line, so embedded newlines and surrounding padding are refused
    here rather than silently shipped to the judge.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if text != text.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if the line is not encodable
    return text


def main() -> None:
    """Write the validated line to /output/entry.txt and echo it."""
    import os

    text = validate(render())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
