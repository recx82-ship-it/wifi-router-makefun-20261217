"""One Line: Your Wi-Fi Router Finally Confesses — make.fun entry.

Revision note: the first draft blamed a vague "understanding" with the
microwave. This version sharpens it to a specific nightly time and a
deadpan motive — the router would rather quit than lose to a burrito.
"""

LINE = (
    "I don't die at 9:47pm by accident — that's when your neighbor "
    "starts his microwave and I refuse to lose another argument to a burrito."
)
MAX_CHARS = 180


def validate(line=LINE):
    """Check the entry is a single, non-empty line within the char cap."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS}-char cap")
    return True


def write_entry():
    """Write LINE to /output/entry.txt, falling back to ./entry.txt."""
    validate()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return "./entry.txt"


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
