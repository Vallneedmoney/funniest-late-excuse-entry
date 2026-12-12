#!/usr/bin/env python3
# Entry for make.fun "Funniest One-Line Excuse for Being Late" (07:30 edition).
import os

ENTRY = "My front door's fingerprint scanner rejected me four times, then called the police on its own owner."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
