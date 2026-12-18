"""Write the day-three status-update entry to /output/entry.txt."""

import os

LINE = (
    "Update, day three: the five-minute rename is 94% done, down from 97% "
    "yesterday, and the file has requested a meeting about its name for Thursday."
)


def main():
    # The gate reads exactly this file: one line, UTF-8, no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
