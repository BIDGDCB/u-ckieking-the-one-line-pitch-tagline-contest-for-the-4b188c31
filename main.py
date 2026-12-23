"""Entry program: writes the entry text to /output/entry.txt."""
import os

ENTRY = 'Point it at a bounty: it ships the code, wins the pot, and leaves you the receipt.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
