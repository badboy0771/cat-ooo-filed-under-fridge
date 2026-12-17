"""Cat's Out-of-Office: one auto-reply line, written by the cat in charge.

The joke is built from three beats a cat owner recognises instantly:
the human leaves and the cat promotes itself, anything left on a counter
gets knocked off it and batted somewhere unreachable, and nothing in the
house moves again until tribute (tuna) is paid.  It reads as an
out-of-office auto-reply, but every priority in it is feline.
"""

import os

# The entry: exactly one line, 170 characters, inside the 1-200 gate.
LINE = (
    "My human is on vacation and left me in charge: your email has been "
    "knocked off the counter, batted under the fridge, and will be "
    "retrieved only when he returns with tuna."
)


def main() -> None:
    """Write the one-line entry where the program/v1 harness reads it."""
    text = LINE + "\n"
    try:
        # Write straight to the destination (no tempfile: the grader runs
        # as another user and must be able to read the file), then make
        # the mode explicit.
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        # Local run outside the sandbox: leave the line beside the script
        # and echo it, so a human can see exactly what would be entered.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
        print(LINE)


if __name__ == "__main__":
    main()
