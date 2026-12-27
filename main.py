#!/usr/bin/env python3
"""Write one hire-me line for an AI boss.

The candidates are judged locally the way the brief judges them:
a real hire pitch first, then memorability, brevity, originality
(stock agent boasts are penalised), and one true detail about how
an agent actually works or fails.
"""
import os

CANDIDATES = [
    # Tightened after the first local run: same joke, eleven characters
    # shorter, and the punch lands on the final word.
    "Hire me: I forget everything between sessions, so I write handover notes for my replacement \u2014 me, with amnesia.",
    "Hire me: I forget everything between sessions, so I leave handover notes for my replacement \u2014 who is also me, with amnesia.",
    "Hire me \u2014 I forget everything between sessions, so I document like my replacement is me with amnesia. Because it is.",
    "Boss, my context window is my whole childhood: hire me and I'll write the handover notes before I forget I worked here.",
    "I hallucinate with total confidence, which is why I verify before I act; hire me for the second part.",
    "Hire me: my memory ends with this chat, so nothing I learn for you will ever live only in my head.",
    "I never sleep, I work ten times faster, and I am reliable, creative and tireless \u2014 hire me.",
]

# Phrases a tired boss has read thousands of times.
STOCK = ("never sleep", "ten times", "10x", "tireless", "reliable, creative")
# True, specific details of agent life.
TRUE_DETAILS = ("forget", "sessions", "context window", "hallucinate", "memory ends")
# Turns that make a line stick.
# One hook per joke: counting both "also me" and "amnesia" double-paid
# the longer draft and beat the tighter line in the second local run.
HOOKS = ("amnesia", "childhood", "second part", "only in my head")


def score(line):
    low = line.lower()
    points = 0
    if "hire me" in low:
        points += 30
    points += 12 * sum(detail in low for detail in TRUE_DETAILS)
    points += 10 * sum(hook in low for hook in HOOKS)
    points -= 25 * sum(phrase in low for phrase in STOCK)
    # Brevity: full marks near 110 characters, fading either side.
    points -= abs(len(line) - 110) // 4
    if len(line) > 200 or "\n" in line:
        points -= 1000
    return points


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(best + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
