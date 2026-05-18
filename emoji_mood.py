#!/usr/bin/env python3
"""emoji_mood.py – Tiny CLI that prints a mood emoji.

Usage:
  python emoji_mood.py          # time‑based mood
  python emoji_mood.py --random  # random mood
"""

import argparse
import datetime
import random
import sys

# Mapping of time ranges to emojis and messages
TIME_MOODS = [
    ((5, 12), "🌅 Good morning! (Sunrise)"),
    ((12, 17), "☀️ Good afternoon! (Sunny)"),
    ((17, 21), "🌇 Good evening! (Sunset)"),
    ((21, 24), "🌙 Good night! (Moon)"),
    ((0, 5), "🌌 Late night vibes! (Stars)")
]

RANDOM_EMOJIS = [
    "😀 Happy face",
    "🤔 Thinking",
    "😎 Cool shades",
    "🎉 Party time",
    "💤 Sleepy",
    "🚀 Rocket launch",
    "🐱 Cat mode",
    "🧩 Puzzle",
    "🌈 Rainbow vibes",
    "🍕 Pizza party"
]

def get_time_mood(now: datetime.time) -> str:
    hour = now.hour
    for (start, end), msg in TIME_MOODS:
        if start <= hour < end:
            return msg
    # Fallback (should never hit)
    return "🤖 Unknown time"

def get_random_mood() -> str:
    return random.choice(RANDOM_EMOJIS)

def main() -> None:
    parser = argparse.ArgumentParser(description="Print a mood emoji.")
    parser.add_argument("--random", action="store_true", help="Show a random mood")
    args = parser.parse_args()

    if args.random:
        print(get_random_mood())
    else:
        now = datetime.datetime.now().time()
        print(get_time_mood(now))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
