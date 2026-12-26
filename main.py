"""Santa's backup reindeer entry.

Kevin is not majestic and that is the joke: his one useful trait is
an embarrassment-powered nose, which turns out to be a reliable
navigation light because Kevin is embarrassed essentially always.
One constant line, written the same way every run.
"""

import os

ENTRY = (
    "Meet Kevin, Rudolph's understudy — his nose only glows when he's "
    "embarrassed, which, luckily for Santa, is basically always."
)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
