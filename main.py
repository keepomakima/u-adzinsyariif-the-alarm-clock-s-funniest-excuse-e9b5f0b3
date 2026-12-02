"""make.fun entry: The Alarm Clock's Funniest Excuse.

Writes one line to /output/entry.txt: the excuse an alarm clock gives
for failing to wake its owner. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. The joke lands in three beats: the clock rang, the owner hit snooze
   so hard the button filed for overtime, and the hands went on strike
   -- an escalation from one grievance to a collective walkout.
2. Clock voice throughout: ringing, snooze button, hands -- the clock's
   own body parts are the actors, not a narrator describing it.
3. One breath at 88 characters: no setup throat-clearing, the punch
   survives the short format because every clause is a joke.
"""

import os
import sys

TEXT = "I rang. You hit snooze so hard my button filed for overtime and my hands went on strike."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters
    # (this bounty's limit), counted as Unicode code points, and not
    # only white space.
    if not (1 <= len(text) <= 100):
        print(f"entry length {len(text)} outside 1-100", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
