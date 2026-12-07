"""Indonesia in One Line — entry for make.fun bounty.

Writes the chosen one-line promotion of Indonesia to /output/entry.txt.
The line is at most 280 characters, per the bounty brief.
"""

ENTRY_LINE = (
    # 149 characters — one scene, one invitation: the forest greets you.
    "Ride a wooden klotok up the Sekonyer river and an orangutan comes "
    "to the bank to look at you — in Tanjung Puting, the forest "
    "introduces itself first."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the entry line to the output file as UTF-8 text."""
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


def main() -> None:
    line = ENTRY_LINE
    if not (1 <= len(line) <= 280):
        raise ValueError(
            f"entry line must be 1-280 characters, got {len(line)}"
        )
    write_entry()


if __name__ == "__main__":
    main()
