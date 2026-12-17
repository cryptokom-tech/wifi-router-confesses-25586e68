"""One Line: Your Wi-Fi Router Finally Confesses — make.fun entry.

A home Wi-Fi router finally confesses why it dies at the worst moment
every night. The confession is a deadpan grudge: three years of carrying
the household's 3 a.m. doomscroll, answered tonight by the router putting
itself on airplane mode. One sentence, no buffering, bandwidth or
firmware cliche, and no reboot joke.
"""

import os

ENTRY = (
    "I've carried your 3 a.m. doomscroll for three years; "
    "tonight I finally put myself on airplane mode."
)


def checked(text: str) -> str:
    """Hold the line to the gate: 1 to 280 characters of real text."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 280:
        raise ValueError("entry must be at most 280 characters, got %d" % len(line))
    return line


def main() -> None:
    text = checked(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
