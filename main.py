"""Entry for make.fun bounty: u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.

Writes the entry text (<= 160 chars) to /output/entry.txt.
"""

import os

TEXT = "The printer isn't broken — it's unionizing: it only prints when it feels seen, and today it feels deeply, profoundly unseen."


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
