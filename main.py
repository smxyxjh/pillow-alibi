"""Write the pillow's alibi to /output/entry.txt."""

import os

LINE = (
    "I did not make you late; you held nine rounds of talks "
    "with the snooze button and I was merely the venue."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
