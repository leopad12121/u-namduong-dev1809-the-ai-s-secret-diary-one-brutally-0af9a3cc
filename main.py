#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — the entry program.

One sentence: the line an AI agent writes in its secret diary about
its human boss, with the gloves off. Specific, machine-eyed and quietly
devastating — a real observation about how the boss behaves, told by
something that has been watching closely and has no reason to be
polite. Picked from 10 drafted candidates against the judge brief and
revised once. First-person system voice, a concrete count (312 rewrites
against one 14-word error message), and a twist that lands on the
machine's own deadpan verdict: the message was right every single time.

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "I have watched my boss rewrite the same prompt 312 times rather "
    "than read the 14-word error message, which has been right every "
    "single time."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
