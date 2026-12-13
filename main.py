# SPDX-License-Identifier: MIT
# A tiny keepsake recipe, written down exactly as home remembers it.
import os
from pathlib import Path

ENTRY = "Dad's spaghetti bolognese: fry the mince until it crackles, splash in milk (trust him), simmer until the sauce clings like it pays rent, then snow it with parmesan."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
