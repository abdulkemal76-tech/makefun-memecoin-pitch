"""One-Line Memecoin Pitch entry: LintCoin.

Writes the single-sentence pitch for LintCoin, an invented memecoin,
to /output/entry.txt (UTF-8, one sentence, within the 160-char limit).
"""

import os

ENTRY = (
    "LintCoin is mined from the filter of every dryer on Earth, "
    "and the supply is capped by how rarely you clean it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
