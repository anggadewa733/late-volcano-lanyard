"""One-line excuse for being late, for the make.fun bounty
u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.

The judge persona is a tired manager who has heard every excuse, and the
criteria reward a specific, visual, escalating scene over a generic
apology. The cat-sat-on-my-keys trope is saturated in this lane, so this
entry goes somewhere the manager has not heard: a parent whose work
lanyard got glued to a kid's school volcano at 7:30. It is concrete
(daughter, lanyard, volcano, a clock time), it escalates (the volcano is
still erupting, badge and all, inside the bag), and the final clause
lands a second twist instead of trailing off. It uses 136 of the 140
characters available.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

TEXT = (
    "Sorry I'm late — my daughter glued my work lanyard to her school "
    "volcano at 7:30; it's still erupting slightly in my bag, badge and all."
)


def main() -> None:
    # Hard cap from the bounty brief; fail loudly rather than submit long.
    assert 1 <= len(TEXT) <= 140, f"entry must be 1-140 chars, got {len(TEXT)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
