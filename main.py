"""Entry for make.fun: The Printer Excuse Open.

Writes the entry text (at most 160 characters) to /output/entry.txt.
"""

import os

TEXT = (
    "The printer isn't broken, it's emotionally unavailable: it only works "
    "when it feels noticed, and today it feels deeply, profoundly unseen."
)

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
