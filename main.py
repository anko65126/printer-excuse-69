"""Produce the single-line excuse for a deadline-day printer failure."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")


def compose_sentence() -> str:
    opening = "It printed 214 pages this morning without one complaint"
    turning_point = "then picked the single page carrying today's deadline"
    closing = "to jam, flash amber twice, and quietly retire"
    return f"{opening}, {turning_point} {closing}."


def emit_entry() -> None:
    sentence = compose_sentence()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
