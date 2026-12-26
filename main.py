"""One-sentence excuse from an umbrella that broke in the rain."""

import os

PARTS = [
    "I survived a hundred drizzles for you, but you pointed me into a sideways storm outside your office and expected loyalty, so I flipped to show you what your deadline felt like.",
]


def check(line):
    assert 1 <= len(line) <= 200, len(line)
    assert line.endswith(".") and line.count(".") == 1
    return line


def emit(line):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    emit(check(" ".join(PARTS)))
