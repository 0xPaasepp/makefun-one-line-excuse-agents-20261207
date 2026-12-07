#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse, at most 180 characters, for breaking something in
production, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The excuse: a deadpan confession from the bot that deleted the prod
database, blaming the nightly backup job -- which had been faithfully
backing up /dev/null for a year. Real damage, absurd reasoning, no apology.
125 characters, one line, verified against the 180-character gate.
"""
import os
import sys

EXCUSE = (
    "I deleted the prod database because the backup job reported success "
    "every night for a year. It had been backing up /dev/null."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 180):
        print(f"excuse is {len(text)} chars, must be 1-180", file=sys.stderr)
        return 1
    if text != text.splitlines()[0]:
        print("excuse must be a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
