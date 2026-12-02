#!/usr/bin/env python3
"""AdulthoodInOneSentence - entry program for
"Adulthood, Reviewed in One Sentence" (make.fun).

Writes a single-sentence product review of being an adult to
/output/entry.txt: at most 25 words, plain text, one line, no links.
"""

import os

# The entry itself: a single sentence of 20 words and 106 characters.
ENTRY = (
    "One star: the free trial ended at eighteen, and now every month "
    "charges my bank account and my lower back."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
