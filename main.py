"""One-line entry for make.fun: One Line to Your Boss You'd Never Send.

Writes the chosen line (114 characters, one line, no trailing newline)
to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = "You pinged me at 2 a.m. for a 'quick question,' then asked the all-hands why I look tired. I was up answering you."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
