#!/usr/bin/env python3
"""One-line excuse for being late to work (<=140 chars) -> /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my smart alarm snoozed itself, then filed a ticket "
    "saying I was the one who needed rebooting."
)
MAX_CHARS = 140


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"char cap exceeded: {len(LINE)} > {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
