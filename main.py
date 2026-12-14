"""Name a tiny holiday for today: Second-Sock Amnesty Day, celebrated today."""

import os
from pathlib import Path

ENTRY = (
    "Second-Sock Amnesty Day: wear the lone sock with a mismatched "
    "partner, forgive the dryer, and call one lost thing found enough."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
