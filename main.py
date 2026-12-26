"""Alarm clock excuse note: one line, in the clock's own voice.

Draft one frames the morning as an employment dispute. The clock
did its job at six, was dismissed for it, and was only rehired
once being late needed paperwork.
"""

from pathlib import Path

NOTE = (
    "He is late because I woke him at six, he fired me at 6:01, "
    "rehired me at 9:15, and now wants this in writing."
)


def gate_check(line: str) -> None:
    """Hold the line to the gate: 1-200 characters, a single line."""
    assert 1 <= len(line) <= 200, f"{len(line)} characters"
    assert line.strip() == line and "\n" not in line
    assert line.endswith(".") and line.count(".") == 1


def emit() -> Path:
    gate_check(NOTE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(NOTE, encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
    print(NOTE)
