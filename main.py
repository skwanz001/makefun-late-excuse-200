"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = (
    "Sorry, I arrived at the wrong funeral, got seated with the family, "
    "and by the eulogy, leaving felt ruder than being late here "
    "\u2014 so I stayed and cried for a man named Greg."
)


def check(line: str) -> str:
    """Enforce the gate: one line, 1 to 200 characters, not blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200 or not line.strip():
        raise ValueError("entry must be 1 to 200 non-blank characters")
    return line


def main() -> None:
    entry = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
