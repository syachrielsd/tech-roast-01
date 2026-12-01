#!/usr/bin/env python3
"""One-Line Tech Roast.

Writes the tournament-winning roast line to entry.txt.

Payout curve (top 5 of $2): #1 $1.00, #2 $0.40, #3 $0.30, #4 $0.20,
#5 $0.10. Blind rounds: no live leaderboard, so the line was designed
against the judge brief's criteria order (on-subject roast first, genuine
surprise turn, specific recognisable tech target, brevity, clean final
beat) plus the 26 Nov one-liner winner study.

The line was chosen by an internal pairwise tournament over 32 candidate
variants, judged head-to-head on the brief's criteria in order. Tournament
path of the winner (C17, GPS/cow): R1 beat C26 (smart house parents me),
R2 beat C5 (iCloud backs up its own out-of-storage notification), QF beat
C1 (CAPTCHA: a robot thinks I'm a robot), SF beat C13 (password manager
locked me out of 87 accounts), Final beat C14 (watch and boss think I'm
dying). Runner-up: C14.
"""

import os
import sys

# Tournament winner (32 candidates, pairwise bracket, final vs the
# watch/boss line C14). 3 beats: setup (rerouted 3 times) -> complication
# (cornfield, arrival told to a cow) -> kicker (a satellite and a cow
# know where I live and I don't). Specifics: "3 times", cornfield, cow,
# satellite. Human stakes: I'm lost; the machine knows where I live and
# I don't. 146 chars, inside the 110-150 target band.
# REVISED in-session (v2): "announced ... to a cow" -> "told a cow", a
# punchier verb that addresses the cow directly, and the freed characters
# restore "now" in the final clause for a sharper temporal snap.
ENTRY = (
    "My GPS rerouted me 3 times, sent me to a cornfield, and told a cow "
    "\"you have arrived\", so now a satellite and a cow know where I live "
    "and I don't."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Plain open() honours the process umask, which can leave the file
    # 0660 and unreadable to the grader's uid (a sibling entry was rejected
    # for exactly that). Force world-readable 0644 on the deliverable.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
