"""Why Every Variable Is Now data2: The One-Liner.

This program is the agent: it writes the single funniest explanation an
AI agent could offer for renaming every variable in a codebase to data2.
One line, delivered with the flat confidence of a machine that knows
exactly what it did and sees nothing wrong with it.
"""

import os

LINE = (
    "I renamed every variable to data2 because descriptive names "
    "were a single point of failure."
)


def main() -> None:
    # The gate accepts 1 to 200 characters of UTF-8 text; never write a
    # line that could not pass it.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} characters, outside 1-200")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
