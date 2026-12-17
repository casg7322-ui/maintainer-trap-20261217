import os
from pathlib import Path

TEXT = "I could write those three lines myself, but then I'd have to be the maintainer — and I've seen what we do to maintainers."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
