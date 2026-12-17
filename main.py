"""One funny line spoken by a pillow defending itself for making its owner late."""
import os

ENTRY = 'Sorry he is late, I am just a pillow and I was very comfortable this morning.'
LIMIT = 160


def self_check(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit is {LIMIT}"
    assert "pillow" in ENTRY.lower() or "I" in ENTRY
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
