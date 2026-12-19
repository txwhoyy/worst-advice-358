"""Worst-advice one-liner entry: writes the single line to /output/entry.txt."""

import os

ENTRY = (
    "Uncle said never rent a ladder, so I climbed our 9-foot fig tree "
    "in loafers and paid $412 to fix the ankle I landed on."
)


def main():
    # Guard the gate locally: one line, at most 140 characters.
    assert "\n" not in ENTRY and len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
