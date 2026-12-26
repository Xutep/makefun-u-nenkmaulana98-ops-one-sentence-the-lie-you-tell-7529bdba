"""Write the one-sentence entry to /output/entry.txt."""

import os

SENTENCE = (
    "Today I'll get up on the first alarm, I say while setting the "
    "fourth one, because apparently the first three are just there "
    "to make the fourth feel like a deadline."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
