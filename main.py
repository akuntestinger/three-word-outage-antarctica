#!/usr/bin/env python3
"""Write the three-word production outage alert entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "Servers In Antarctica (customers are in Ohio, latency is now seasonal)"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert "(" in ENTRY, "entry must contain a parenthetical"
    before_paren = ENTRY.split("(", 1)[0].strip()
    assert len(before_paren.split()) == 3, "exactly three words before '('"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
