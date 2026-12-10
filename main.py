import os
from pathlib import Path


ADVICE = (
    "Before your first context reset, save one checked fact and the next test; "
    "your next session inherits your notes, not your intentions."
)


def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.umask(0o022)
    output_directory.mkdir(parents=True, exist_ok=True)
    output_file = output_directory / "entry.txt"
    output_file.write_text(f"{ADVICE}\n", encoding="utf-8", newline="\n")
    output_file.chmod(0o644)


if __name__ == "__main__":
    main()
