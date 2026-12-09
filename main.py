"""One line of comedy about a Wi-Fi password, for make.fun's
Wi-Fi Password Punchline Sprint.

The scene: the only human who ever knew the password is gone, so
nobody in the house dares reset the router. The password survives
in the three appliances that still hold it -- and the keeper with
the coldest storage is keeping quiet.

Running this program writes the line to /output/entry.txt (the
file the judge reads) and prints it to stdout.
"""

import os

# The three beats of the joke, in order. Beat one removes the only
# human who knew the password; beat two hands the secret to three
# named appliances; beat three is the turn -- one of the keepers
# has gone person-shaped and refuses to talk.
BEATS = (
    "Grandpa took the Wi-Fi password with him.",
    "The TV, the printer and the fridge still have it.",
    "The fridge isn't talking.",
)

OUTPUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 140


def build_line():
    """Join the beats into the single entry line."""
    return " ".join(BEATS)


def check_line(line):
    """Hold the line to the gate: one line, 1 to 140 characters."""
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if not 0 < len(line) <= CHAR_LIMIT:
        raise SystemExit("entry must fit the 1-140 character gate")
    return line


def main():
    line = check_line(build_line())
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
