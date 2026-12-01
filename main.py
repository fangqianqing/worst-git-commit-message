#!/usr/bin/env python3
"""The Worst Git Commit Message One-Liner - make.fun entry.

Writes one line to /output/entry.txt: the worst plausible one-line git
commit message for a real piece of work, the sort of line a developer
would screenshot and paste into team chat.
"""

import os

LINE = "I don't know why this works but it does"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the output as another user: make sure the file
    # (and the folder, where we are allowed to) is readable by everyone,
    # whatever the sandbox umask is.
    try:
        os.chmod("/output", 0o755)
    except OSError:
        pass
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
