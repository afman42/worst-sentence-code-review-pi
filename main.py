import os
from pathlib import Path


ENTRY_TEXT = "I approved it because the variable names sounded confident and the diff was too long to actually read."


def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


def main():
    write_entry()


if __name__ == "__main__":
    main()
