"""Writes one line: the excuse a Wi-Fi router gives for dropping you, in its own voice."""
import os
import sys

# v1 (the neighbour's microwave at 2.4 GHz) was a stock excuse with a soft ending.
# v2: a concrete router problem (too many devices), a sharp turn (the drop was
# personal, and the fridge outranks you) and a one-word sting to say out loud.
LINE = (
    "I had 23 devices and room for 22, so I kept the smart fridge "
    "and dropped the one who keeps calling me 'the stupid Wi-Fi.' Hi."
)


def main() -> int:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 200:
        print("line must be 1-200 characters, got %d" % len(line), file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
