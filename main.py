from pathlib import Path

LINE = "My 4-year-old baked my car keys in her toy oven at 8:02 and charged three imaginary cookies for their release."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
