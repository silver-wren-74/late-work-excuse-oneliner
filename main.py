import os

LINE = (
    "Sorry, a goose claimed my parking spot at 8:47, won a nine-minute "
    "staredown, and is still guarding it—ask him."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
