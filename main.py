#!/usr/bin/env python3
"""One-Sentence Office Joke-Off entry.

Writes a single original office-life one-liner to /output/entry.txt.

The joke: a team-building trust fall, staged by a company that will
not trust its people to work from home. The setup borrows the
company's own word -- trust -- and the punchline hands it back with
the opposite meaning, landing deadpan on the last clause. The file
holds exactly the sentence, no trailing newline, so the gate counts
110 characters.
"""

import os

JOKE = (
    "Our team-building exercise was trust falls, which is bold "
    "for a company that won't trust us to work from home."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
