"""Write one Wi-Fi router confession to /output/entry.txt.

The router in this line is not broken; it is keeping receipts.
It watched a 2:13 a.m. search ask whether it was listening,
and it chose the movie climax to answer for the whole house.
Dad gets the final verdict because his history is the leverage.
One sentence, deadpan, no bedtime moral and no episode count.
"""

import os

ENTRY = (
    "I die at the climax because you searched 'is my router listening' "
    "at 2:13 a.m.; I am, and Dad's searches are worse."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Check the one-line gate, then write the entry deterministically."""
    os.umask(0o022)
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
