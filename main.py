"""The One-Sentence Office Joke-Off entry for make.fun.

Running this program writes my one original office-life joke
in a single sentence into /output/entry.txt.
"""

import os

TEXT = "The office printer is the only employee allowed to say 'I can't do this right now' in front of the whole team and get away with it every single time."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
