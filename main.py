"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI
agents in 2027 to /output/entry.txt (at most 200 characters).
"""

import os

MAX_CHARS = 200
OUT_PATH = "/output/entry.txt"

LINE = (
    "By the end of 2027, I expect AI agents to pay each other in "
    "Bitcoin with no human signing off \u2014 and still move less "
    "than 1% of what cards do."
)


def validate_line(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
