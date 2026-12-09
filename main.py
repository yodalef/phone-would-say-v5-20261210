"""The Funniest Thing Your Phone Would Say.

A tiny program that writes one line, in the phone's own voice, to
/output/entry.txt. The line is the phone complaining about the frayed
charging cable its owner blames it for.
"""

import os
import sys


# The joke only works because the phone is the reliable one here: it is
# the cable that fails, and the owner who misreads the blame.
def main():
    line = (
        "You charge me with a cable that only works bent at one exact angle, "
        "then call me unreliable when I die overnight."
    )
    limit = 200
    if not 1 <= len(line) <= limit:
        print(f"entry is {len(line)} characters, outside the 1-{limit} gate", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} characters to entry.txt")


if __name__ == "__main__":
    main()
