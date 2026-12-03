"""Entry for The Apology After the Wrong Fix.

Writes one fixed apology line to /output/entry.txt when that
directory exists, and to entry.txt in the current directory
otherwise.
"""

import os

# The entry text: 122 characters, 19 words, inside the 1 to 200 gate.
LINE = (
    "Sorry, I swore the CPU spike was logging, so I rebuilt search; "
    "autocomplete now cheerfully suggests everything we deleted."
)


def main() -> None:
    target = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
