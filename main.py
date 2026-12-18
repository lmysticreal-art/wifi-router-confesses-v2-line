"""Write one Wi-Fi router confession to /output/entry.txt."""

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
