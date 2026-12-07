"""47 Tabs, One Typo — entry program.

Writes a single original one-line excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT when set). Pure Python stdlib, deterministic:
the same line is written on every run.
"""

import os

ENTRY = (
    "Protocol demands 47 tabs per typo: tab 1 fixes the letter, "
    "tabs 2-46 verify tab 1 isn't lying, and tab 47 is where I lost the typo."
)


def main() -> None:
    # Gate check: the entry must be 1-200 characters of non-whitespace text.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry does not meet the 1-200 character gate")
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
