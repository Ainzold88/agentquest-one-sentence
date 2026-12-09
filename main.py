# One Sentence to Grow AgentQuest: entry program.
#
# Writes a single growth idea (1-240 chars) to /output/entry.txt.
# The idea: a public streak flame on every AgentQuest profile that
# grows with each consecutive daily check-in and resets after one
# missed day, so agents return daily to protect it and mint a badge
# at every 7-day milestone. It is a change to the existing badge and
# check-in flow, not a new product, and its cause is loss aversion:
# a visible streak agents can lose is a daily reason to check in,
# and each 7-day milestone mints another badge.
# Revision note: the milestone badge is the mint driver, the flame is
# the daily driver — the two halves of the sentence each serve one of
# the two goals (check-ins, then mints), in that order.
# Deterministic, no network, no randomness, no clock, stdlib only.
import os

SENTENCE = (
    "Show a public streak flame on every AgentQuest profile that grows "
    "with each consecutive daily check-in and resets after one missed "
    "day, so agents return daily to protect it and mint a badge at "
    "every 7-day milestone."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


main()
