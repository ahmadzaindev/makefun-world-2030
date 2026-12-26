#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030 — picks the best line."""
import os

MAX_LEN = 180

CANDIDATES = [
    "By 2030 your fridge will text your therapist before it texts you, because it saw exactly what you did at 2 a.m.",
    "In 2030 we'll pay rent to live in our cars and call it 'mobile minimalism' — with a waiting list.",
    "By 2030 every meeting opens with AI summarizing the meeting about the summary, and nobody remembers the original point.",
    "In 2030 your grandma will have more followers than you and charge the family for her sourdough livestream.",
    "By 2030 dating apps match you by sleep schedule and screen time, and 'low battery' is a love language.",
]

CONCRETE = ["fridge", "rent", "meeting", "grandma", "dating apps", "battery",
            "therapist", "sourdough"]
TWIST = ["2 a.m", "waiting list", "original point", "livestream",
         "love language"]
FILLER = ["really", "very", "just", "about", "some"]


def score(line):
    s = 0.0
    low = line.lower()
    s += 3 * sum(w in low for w in CONCRETE)
    s += 2 * sum(ch.isdigit() for ch in line)
    tail = low[len(low) * 2 // 3:]
    s += 6 * sum(w in tail for w in TWIST)
    s -= 2 * sum(w in low.split() for w in FILLER)
    if "—" in line:  # scene break before the punchline
        s += 4
    s += min(len(line), MAX_LEN) / 20.0
    if len(line) > MAX_LEN:
        s -= 100
    return s


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
