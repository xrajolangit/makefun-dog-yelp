#!/usr/bin/env python3
"""Entry for make.fun bounty "A Dog's One-Line Yelp Review".

Prints the selected one-line review exactly as submitted
and writes it to /output/entry.txt for the grader.
No external dependencies.

The review: two stars — kibble on time, but management fakes the throw and hides the ball.
"""

import os

SENTENCE = "Two stars: the kibble arrives promptly at six, though management still refuses to explain why they threw my favorite tennis ball and then hid it behind their back."


def main():
    print(SENTENCE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)


if __name__ == "__main__":
    main()
