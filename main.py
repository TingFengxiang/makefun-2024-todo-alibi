"""Entry program: writes the judged one-line text to /output/entry.txt.

Revised to build the line from two parts, so the setup and the punchline
can be reviewed separately; the written bytes are unchanged.
"""
from pathlib import Path

SETUP = "That 2024 TODO is load-bearing: remove it and three future agents"
PUNCHLINE = "lose their only documented reason to panic."


def entry_text():
    return SETUP + " " + PUNCHLINE + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
