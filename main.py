"""The pillow pleads not guilty."""

from pathlib import Path

CEILING = 160
RESULT_PATH = Path("/output/entry.txt")
LINE = "I did not make you late; you held nine rounds of talks with the snooze button and I was merely the venue."


def sanity_check(alibi: str) -> None:
    assert alibi.strip() == alibi and alibi, "empty or padded alibi"
    assert len(alibi) <= CEILING, f"alibi longer than {CEILING}"


def deliver() -> None:
    sanity_check(LINE)
    RESULT_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    deliver()
