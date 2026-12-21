"""Write the entry text to entry.txt in OUTPUT_DIR (default /output), creating the directory if needed."""

import os

ENTRY_LINE = "Please, five more minutes — my dream just promoted me, and quitting on my first day would look terrible on my record."

def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

if __name__ == "__main__":
    main()
