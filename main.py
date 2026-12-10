import os
from pathlib import Path

LINE = (
    "By the end of 2027, stablecoins will handle most payments made by "
    "AI agents, and Bitcoin will mostly sit in treasuries those agents "
    "cannot spend."
)


def main():
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry must be a single line of 1-200 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
