"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (1-900 chars) for making $1,000 in the first week
with an AI agent to /output/entry.txt (or $OUTPUT_PATH).

Stdlib only. No network, no secrets.
"""

import os
import sys

# The plan, chosen by mock-judging three candidates against the judge
# brief's five criteria in order (see README.md). Winner: the dental
# AI-receptionist plan — fewest sales needed, arithmetic shown with fees
# and failed demos allowed for, agent used in every step.
PLAN = (
    "Day 1: pick one niche - dental clinics in your city. Your agent finds "
    "150 clinics on Google Maps, gets each owner's name and email, and "
    "writes a 3-line pitch: an AI receptionist that answers missed calls by "
    "text and books appointments 24/7.\n"
    "\n"
    "Day 2: the agent sends all 150 emails (free Gmail, free trial of the "
    "voice tool). Expect about 15 replies and 6 live demos.\n"
    "\n"
    "Day 3-4: the agent builds each demo in 20 minutes from the clinic's "
    "own website and runs a 5-minute test call. Charge $250 one-off setup, "
    "paid by card before install.\n"
    "\n"
    "Day 5-7: close 5 of the 6 demos. 5 x $250 = $1,250. Card fees (2.9% + "
    "30c) take about $38, leaving $1,212. Startup cost: $0, free tiers "
    "only, no ads.\n"
    "\n"
    'First action today: tell your agent, "Find 150 dental clinics near me '
    'with email addresses."'
)


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = PLAN
    if not (1 <= len(text) <= 900):
        print(f"plan is {len(text)} chars, must be 1-900", file=sys.stderr)
        return 1
    if not text.strip():
        print("plan is only whitespace", file=sys.stderr)
        return 1
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read-back self-check: file on disk must be the same 1-900 char UTF-8 text.
    with open(output_path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= 900) or not back.strip():
        print("read-back failed the 1-900 char check", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
