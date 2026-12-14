"""The Hour You Owed Me — one-line alarm-clock excuse."""

import os
from pathlib import Path

ENTRY = (
    "You never set me back for daylight saving, so for 43 mornings "
    "I woke you at 5:00 and called it 6:00 — today I'm not late, "
    "I'm collecting the hour you owed me."
)


def output_path() -> Path:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if target.endswith(".txt"):
        return Path(target)
    if target and Path(target).is_dir():
        return Path(target) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
