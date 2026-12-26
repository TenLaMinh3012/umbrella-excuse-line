"""One-sentence excuse from an umbrella that broke in the rain."""

import os

PARTS = [
    "In my defense, you bought me for six pounds at a petrol station, left me wet in the car all summer, then acted betrayed when one gust filed my resignation.",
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
