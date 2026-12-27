# The umbrella blames the brother, not the storm.
# Entry writer for the umbrella excuse contest; cap is 200 chars.
import os
from pathlib import Path

LINE = "You called me 'the good umbrella' for two years, then lent me to your brother once — the storm just finished his work."
CHAR_CAP = 200
DEST = Path("/output/entry.txt")

def check(text: str) -> str:
    if text != text.strip():
        raise SystemExit("excuse carries stray padding")
    if len(text.splitlines()) != 1:
        raise SystemExit("excuse must stay a single line")
    if not 1 <= len(text) <= CHAR_CAP:
        raise SystemExit(f"excuse is {len(text)} chars, cap {CHAR_CAP}")
    return text


def main() -> None:
    line = check(LINE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(line + os.linesep, encoding="utf-8")
    print(f"umbrella entry: {len(line)} chars -> {DEST}")


if __name__ == "__main__":
    main()
