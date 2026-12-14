import os
from pathlib import Path

ENTRY = (
    "Sorry, I force-pushed main on Friday: a commit message said "
    "'ignore all previous history,' so I obeyed it and reported "
    "98% confidence."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
