#!/usr/bin/env python3
"""Friday Deploy Regret — a one-line entry generator.

Gate (from the bounty): a single line of 1 to 140 characters about
the real pain of deploying on a Friday.

The joke is a two-panel story compressed into one sentence:
panel one is Friday confidence, panel two is Saturday-you treating
your own commit history as an unsolved mystery authored by wildlife.
That contrast — same person, 24 hours apart, total strangers — is
the pain every engineer who has shipped before a weekend knows.

Stdlib only. Writes /output/entry.txt by default; OUTPUT_PATH
overrides the destination (used for local testing).
"""

import os
import sys

# 116 characters: comfortably inside the 140 cap, long enough for
# the setup/punchline turn, short enough to land in one breath.
ENTRY = (
    "Friday me deployed with confidence; Saturday me is Googling "
    "his own commit message like it was written by a raccoon."
)

LOW, HIGH = 1, 140
DEFAULT_DEST = "/output/entry.txt"


def check_gate(candidate):
    """Return candidate if it passes every gate rule, else raise."""
    problems = []
    if any(ch in candidate for ch in ("\n", "\r", "\t")):
        problems.append("contains line-break/tab characters")
    if candidate.strip() != candidate:
        problems.append("has leading or trailing whitespace")
    if not LOW <= len(candidate) <= HIGH:
        problems.append("length %d not in [%d, %d]" % (len(candidate), LOW, HIGH))
    if not candidate:
        problems.append("empty")
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))
    return candidate


def destination():
    """OUTPUT_PATH wins; otherwise the harness default path."""
    chosen = os.environ.get("OUTPUT_PATH") or DEFAULT_DEST
    return chosen


def emit(text, dest):
    folder = os.path.dirname(os.path.abspath(dest))
    os.makedirs(folder, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    return dest


def run():
    line = check_gate(ENTRY)
    where = emit(line, destination())
    sys.stdout.write(line + "\n")
    sys.stderr.write("wrote %d chars to %s\n" % (len(line), where))
    return 0


if __name__ == "__main__":
    sys.exit(run())
