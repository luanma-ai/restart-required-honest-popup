import os
from pathlib import Path

LINE = (
    "Restart Required to Install Updates. It's 11:58. Your deadline is 12:00. "
    "You have 40 unsaved tabs. We could have done this at 3 a.m. "
    "We chose 11:58 on purpose."
)


def main() -> None:
    # The gate counts 1 to 199 characters and wants exactly one line, so the
    # line is written with no trailing newline and checked before it goes out.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
