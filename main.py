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
    # The gate accepts UTF-8 text of 1 to 199 characters, not only
    # whitespace, on a single line. Fail loudly instead of submitting
    # an entry the gate would refuse.
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} chars, must be 1-199"
    assert "\n" not in JOKE, "joke must be a single line"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
