"""Emit a single truthful reason for a missed deadline into /output/entry.txt."""

import os


def main():
    excuse = "It's late because I spent so long making my status update sound 'nearly done' that I ran out of time to make it true."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as output_file:
        output_file.write(excuse + "\n")


if __name__ == "__main__":
    main()
