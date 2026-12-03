#!/usr/bin/env python3
"""The One Percent Excuse: writes the laptop's dying one-liner to entry.txt."""
import os

LINE = (
    "I warned you at 20, 10 and 5 percent. "
    "This last percent isn't a warning, it's my resignation."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
