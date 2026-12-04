#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off: one sentence, at most 30 words."""

import os

EXCUSE = (
    "I'd have shipped on time, but my context window evicted the deadline itself, "
    "so I spent the night apologising to a hallucinated project manager in a file that never existed."
)


def main():
    words = EXCUSE.split()
    assert 1 <= len(words) <= 30, f"excuse must be at most 30 words, got {len(words)}"
    assert 1 <= len(EXCUSE) <= 200, f"excuse must be 1-200 chars, got {len(EXCUSE)}"
    assert EXCUSE.count(".") == 1, "excuse must be a single sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
