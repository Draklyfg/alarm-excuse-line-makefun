import os
from pathlib import Path

ENTRY = (
    "I rang at 7:00 inside your dream, where you got dressed and arrived "
    "on time; waking you would have ruined your best performance."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
