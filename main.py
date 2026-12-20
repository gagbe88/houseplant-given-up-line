"""make.fun one line entry: a houseplant that has quietly given up speaks."""

import os

LINE = "The new plant got the good window and a mister, and I got the hallway, so I will die here quietly and you will call it sudden."
MAX_CHARS = 160


def main() -> None:
    """Write the entry line to entry.txt and echo it to stdout."""
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry line exceeds {MAX_CHARS} characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
