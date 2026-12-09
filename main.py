#!/usr/bin/env python3
"""Entry for make.fun bounty "A Dog's One-Line Yelp Review".

Prints the selected one-line review exactly as submitted
and writes it to /output/entry.txt for the grader.
No external dependencies.

The review: five stars for belly rubs, one star for smelling like other dogs.
"""

import os

SENTENCE = "Five stars for the belly rubs, one star because the human left for eight hours and came back smelling like other dogs."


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
