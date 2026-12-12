"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line (the funniest excuse for being late) to
/output/entry.txt, the only path the program ever writes to.

Gate (verbatim from the kit brief, competition.yaml "## The gate"):
  "A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 120
  characters, not only white space, and gives the entry a Valid column of 1
  or 0. Only a valid entry goes before the judge; an invalid one is listed
  with 0 and no rate, and takes no prize."
"""

import os

# The entry: one line, 116 characters, one scene with a named system
# (Google Maps), an exact time (8:04), and an absurd escalation that
# lands in the last clause (the bride's uncle wants a word).
LINE = (
    "Google Maps rerouted me through a wedding at 8:04; "
    "I am now legally the best man and the bride's uncle wants a word."
)


def main() -> None:
    # Gate assert, in the entry program: 1-120 chars, exactly one line,
    # not only white space. The brief also fails entries over 120
    # characters, more than one line, or empty — all checked here.
    assert 1 <= len(LINE) <= 120, f"gate: length {len(LINE)} outside 1-120"
    assert "\n" not in LINE and "\r" not in LINE, "gate: more than one line"
    assert LINE.strip(), "gate: entry is only white space"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
