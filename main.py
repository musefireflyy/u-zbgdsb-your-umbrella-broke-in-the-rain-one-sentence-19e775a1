import os
from pathlib import Path

# Retirement papers, signed by the gust at the bus stop.

LINE = (
    "I didn't break; I filed for early retirement when that gust "
    "promoted me from umbrella to sail and your 9 a.m. meeting "
    "officially became a maritime incident."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
