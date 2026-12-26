from pathlib import Path

# The bargain, the deadline, and the threat, all muttered before coffee:
# quiet till 7:04, or exile to the drawer of dead batteries and good intentions.
LINE = "Deal: quiet till 7:04, or the drawer with the dead batteries and my unused gym card."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
