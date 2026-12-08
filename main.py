#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program (stdlib only).

Writes exactly one sentence to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set, for local verification).
"""
import os

SENTENCE = (
    "Every daily check-in opens a one-day mint window for a mystery badge "
    "that vanishes at midnight, so skipping a day costs a badge no one "
    "can ever mint again."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
