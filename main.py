"""Write the alarm clock's one-line excuse to the output folder."""
import os
from pathlib import Path

ENTRY = (
    "I did ring \u2014 at the exact volume of your conscience, then we both "
    "hit snooze and agreed never to speak of 6:30 again."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    destination.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {destination} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
