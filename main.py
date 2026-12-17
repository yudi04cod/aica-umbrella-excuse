"""One-line excuse from a vanishing umbrella."""
import os

LINE = (
    "I didn't vanish in the rain; I watched you share me with your ex "
    "under one canopy, decided even umbrellas have boundaries, and "
    "moved in with the bus stop."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
