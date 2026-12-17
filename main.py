"""One funny line spoken by a pillow defending itself for making its owner late."""
import os

ENTRY = 'Your Honour, he drooled on me for six straight hours, so yes, I held his head hostage — consider the extra hour my dry-cleaning fee.'
LIMIT = 160


def self_check(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit is {LIMIT}"
    assert ENTRY.startswith("Your Honour")  # the pillow is defending itself
    assert "\n" not in ENTRY  # a single crisp line
    assert "dry-cleaning fee" in ENTRY  # the grudge, and the punchline, in one phrase
    assert "six straight hours" in ENTRY and "extra hour" in ENTRY  # lateness math is explicit
    assert "held his head hostage" in ENTRY  # the pillow owns the act it is defending
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, out)  # atomic: readers never see a half-written entry
    print(ENTRY)


if __name__ == "__main__":
    main()
