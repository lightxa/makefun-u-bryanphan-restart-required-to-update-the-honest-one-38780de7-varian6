"""Honest restart popup, variant 6: the live demo ambush."""

from pathlib import Path

LINE = (
    "Restart required: we waited until your live demo to 200 clients, "
    "cursor hovering over Pay now, to rename Settings to Settings (New) "
    "and move the search bar two inches left."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
