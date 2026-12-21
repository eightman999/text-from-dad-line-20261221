import os
from pathlib import Path


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    message = "Ok. Also your check-engine light is not a suggestion, and call your mother - she read your 'k' as a medical emergency."
    (output_dir / "entry.txt").write_text(message + "\n")


if __name__ == "__main__":
    main()
