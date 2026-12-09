#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (at most 900 characters) for making $1,000 in the
first week with an AI agent to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to /output/entry.txt. Pure Python standard library; deterministic output.
"""

# Writes the 7-day plan for making the first $1,000 to entry.txt.
import os
from pathlib import Path

# The entry text: a day-by-day playbook for the first $1,000 in week one.
PLAN = (
    "Day 1: pick one paid service \u2014 inbox triage for busy small businesses. "
    "Your AI agent reads the client's inbox, drafts replies in their voice, "
    "and flags anything that needs a human. "
    "Day 2: list it on Upwork at $25 an hour and email 20 local businesses "
    "offering a free one-day trial; expect most to say no, two trials is enough. "
    "Days 3-4: onboard the first two clients; the agent drafts, you approve "
    "and send. Charge $250 per business per week for daily inbox handling. "
    "Days 5-7: the agent keeps drafting while you pitch 10 more businesses "
    "and two more sign up. "
    "Cost to start: $0, using free agent and email tiers. "
    "The maths: 4 clients x $250 = $1,000 in week one, paid by bank transfer "
    "or PayPal on invoice. "
    "Start today: write the offer email and send it to five businesses you "
    "already know."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = PLAN.strip()
    assert 1 <= len(text) <= 900, f"plan is {len(text)} characters"
    output_path.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
