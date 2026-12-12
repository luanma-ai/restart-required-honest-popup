import os
from pathlib import Path

LINE = (
    "Restart Required to Install Updates. We'll reopen all 40 tabs in 10 seconds. "
    "Tab 12 will be exactly as you left it: blank. "
    "That's what 'restore your session' means."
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
