"""Santa's excuse for the wrong gift: one funny line to /output/entry.txt."""
import os

LINE = (
    "Ho ho ho — the elves labelled every box 'definitely not socks' at "
    "3 a.m., so congratulations, and frankly this one's on management."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
