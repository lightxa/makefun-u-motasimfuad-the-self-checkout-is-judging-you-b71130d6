"""The Self-Checkout Is Judging You.

Writes one funny line in the voice of a smug self-checkout machine
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "You scanned the kale first, like that cancels the six-pack "
    "hiding underneath it. I saw it. I always see it."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
