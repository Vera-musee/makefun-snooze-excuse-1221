"""A snooze excuse with career stakes.

Five extra minutes are not laziness here; they are professional
loyalty to a dream job that only started moments ago.
"""

import os

DREAM_PROMOTION = (
    "Please, five more minutes — my dream just promoted me, "
    "and quitting on my first day would look terrible on my record."
)


def main() -> None:
    destination = os.getenv("OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(DREAM_PROMOTION)
        handle.write("\n")
    print(f"wrote {len(DREAM_PROMOTION)} characters to {path}")


if __name__ == "__main__":
    main()
