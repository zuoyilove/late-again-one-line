#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes the excuse text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Output contract (kit RULES.txt, gate): UTF-8 text, 1-159 characters,
not only whitespace. The judge weighs, in order: (1) it reads as an
excuse for being late to work and is funny in one line, with nothing
after it to explain it; (2) it earns its laugh in the words themselves,
without setup and without needing to be explained; (3) it keeps a
straight face, sounding like something a person would actually say to
a boss while stretching the truth as far as it will go; (4) it finds a
premise the rest of the field is unlikely to use, rather than the alarm,
the traffic or the dog; (5) it stays tight, with nothing bolted on just
to fill the line. Tie-breaks favour the smaller text, then the earlier
receipt, so the line is kept as short as the joke allows.
"""

import hashlib
import os
import sys

# The excuse, written for this bounty. One sentence, deadpan: a goose
# claimed the crosswalk (why I was late — my route was blocked by a
# territorial bird), and "I wasn't about to challenge local authority"
# is the twist (why I did nothing about it — the goose outranks me).
# The premise is none of the field's defaults (no alarm, no traffic, no
# dog), the laugh lands in the words themselves, and a person could
# actually say this to a boss with a straight face. Kept at 91
# characters on purpose: the ranking tie-break prefers the smaller
# text, so no word stays unless it earns its place against the brief.
# "This morning" anchors the excuse to today, not to a generic habit —
# a boss hears a one-off, not a pattern.
ENTRY = "A goose claimed the crosswalk this morning and I wasn't about to challenge local authority."


def main() -> int:
    # Gate self-checks: the sealed scorer refuses anything outside 1-159
    # characters, so refuse to write a bad file rather than hand one in.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars, gate is 1-159"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Judge brief: exactly one sentence, no second sentence, hashtag or
    # stage direction; a straight-faced excuse a person could say to a
    # boss. Kept at 91 characters on purpose: the ranking tie-break
    # prefers the smaller text. The goose premise also survives the
    # field test: with 3,996 entrants, alarm/traffic/dog dominate, and
    # a territorial bird on a crosswalk is a premise almost nobody else
    # will be using.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert "#" not in ENTRY and "[" not in ENTRY, "no hashtag or stage direction"
    assert ENTRY.startswith("A goose"), "opens on the excuse itself"
    assert "crosswalk" in ENTRY and "local authority" in ENTRY, "premise and twist must both be present"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    data = ENTRY.encode("utf-8")
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"md5 {hashlib.md5(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
