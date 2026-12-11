#!/usr/bin/env python3
"""Write the letter to /output/entry.txt."""

import os

LETTER = "Hey. I know how that feels — the sick stomach, the replaying it, the voice saying you're stupid. You're not. You're just new, and new costs something. I did the same thing once, and the only thing that saved me was this: I wrote down exactly what I did, in one sentence, and I read it out loud to one person. Saying it out loud took the shame out of it. The money's gone, but the sentence is yours now, and it will keep you from paying for the same lesson twice. You're still here. That's the part that matters."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
