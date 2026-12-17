"""Write one funny excuse for eating the last Christmas cookie."""

from pathlib import Path


LINE = (
    "The cookie filed for asylum from my brother, "
    "and I granted it the only safe place I had: my stomach."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the excuse to the grader's output file and print it."""
    if len(LINE) > 120:
        raise ValueError(f"Excuse is {len(LINE)} characters; limit is 120")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
