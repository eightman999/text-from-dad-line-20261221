import os
from pathlib import Path


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    message = (
        "Sounds good. Check your tire pressure, and call your mother, "
        "she thinks the thumbs-up you sent was a cry for help."
    )
    (output_dir / "entry.txt").write_text(message + "\n")


if __name__ == "__main__":
    main()
