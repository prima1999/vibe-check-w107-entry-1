"""Write the Vibe Check entry line to the grader's output file."""

import pathlib

LINE = "It feels like a house where utils.js is a load-bearing wall, three light switches control the neighbour's porch, flipping one emails 40,000 users, and the only map is a 2021 comment saying 'sorry.'"
OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for child in OUTPUT_DIR.iterdir():
        if child.is_file():
            child.unlink()
    OUTPUT_FILE.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
