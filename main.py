#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing.

Writes ONE funny line, in the umbrella's own voice, to
/output/entry.txt (UTF-8, 1-280 characters). Deterministic.

Second-pass rewrite, against the judge brief:
- Opens with the twist ("I didn't vanish, I left you") so it is
  funny on first read instead of trailing off (criterion 2).
- Stacks concrete umbrella-specific grievances in escalating
  order: only called when it rains, flipped inside-out by the
  wind in public, two ribs still aching, living in a bus-stop
  puddle, and the fear of being "borrowed" again (criterion 4).
- Ends on a quotable destination image — the puddle "lets me lie
  flat" — so the vanishing lands as a choice, in unmistakable
  first-person umbrella voice throughout (criteria 3 and 5).
"""

import os

ENTRY = (
    "I didn't vanish, I left you: you only call when it rains, the "
    "wind flipped me inside-out in public, two ribs still ache, "
    "and I'm living in a bus-stop puddle now — it lets me lie "
    "flat and nobody 'borrows' me."
)

UMBRELLA_DETAILS = ("rains", "wind", "inside-out", "ribs", "puddle", "borrows")


def validate(text):
    """Gate + judge-brief self-check.

    1. Gate: 1-280 UTF-8 chars, not only whitespace.
    2. One English line: no newline, no list, no link.
    3. Umbrella's own voice: opens first-person, stays first-person.
    4. Concrete detail: at least five brief-named umbrella details.
    5. An excuse for vanishing: the umbrella chose to leave.
    """
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "no leading/trailing whitespace"
    text.encode("utf-8")
    lowered = text.lower()
    for forbidden in ("http://", "https://", "www.", "\t"):
        assert forbidden not in lowered, f"entry must not contain {forbidden!r}"
    assert lowered.startswith("i "), "line should open in the umbrella's voice"
    assert "i'm" in lowered, "missing first-person voice marker"
    found = [d for d in UMBRELLA_DETAILS if d in lowered]
    assert len(found) >= 5, f"need >=5 umbrella details, found only {found}"
    assert "left you" in lowered, "line must give the excuse for vanishing"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
