"""One-line office joke entry for make.fun.

Writes a single one-line joke about office life to /output/entry.txt.
The joke turns on a real office detail (the printer that only jams when
it matters most) and lands its laugh in the last few words.
"""

import os

JOKE = (
    "Our printer only jams when the document is urgent, "
    "which is why IT calls it the most honest employee in the building."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
