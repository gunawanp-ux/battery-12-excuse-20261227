"""One line from a battery that quit at twelve percent."""

import os

ENTRY = (
    "I died at 12% because the other 88% was spent pretending your 4K "
    "concert video, full brightness and 47 tabs were a lifestyle choice."
)
LIMIT = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
