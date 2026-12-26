"""One-sentence excuse from an umbrella that broke in the rain."""

import os

PARTS = [
    "I did not break, I retired mid-puddle after you sprinted for the bus holding me like a sword and the wind finally accepted my two weeks' notice.",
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
