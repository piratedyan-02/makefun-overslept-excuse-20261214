#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Funniest Excuse You Overslept With" ($2, https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7), by @piratedyan-02.
Gate: at most 120 characters, one line, English. 111 characters.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'Sorry — my alarm rang, I negotiated five more minutes, and my pillow signed the deal without reading the terms.'

def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
