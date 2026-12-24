"""Washing machine sock excuse: writes the one-line entry."""

from pathlib import Path

LINE = (
    "For nine years you have patted the dryer, thanked it, and left me "
    "full of wet towels overnight. I kept the blue gym sock as severance pay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE, "entry must be one line"
    out_dir = Path("/output")
    if not out_dir.parent.exists():
        out_dir = Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
