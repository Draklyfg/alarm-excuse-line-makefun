import os
from pathlib import Path

# The alarm pleads its case in a single line.
ENTRY = (
    "I did ring at 7:00 — inside your dream, where you got dressed, commuted, "
    "and arrived early; waking you would have spoiled your only punctual performance."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
