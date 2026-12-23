"""Write this entry's one-line elevator excuse to /output/entry.txt.

The line is written in the elevator's own first-person voice: a concrete
petty grudge against a specific passenger, told by a specific machine
part, with the punchline held for the back half of the line.
"""

import os
from pathlib import Path

# One line, first person, no title and no quotation marks around the
# whole line. Revision after pairwise comparison against the other
# candidates: the first draft's load was counted but abstract, so it
# gained a precise time (8:47, when the morning courier actually
# arrives) and one absurd item in the load (a houseplant among the
# boxes) for a sharper concrete image, while "finally" was cut to
# keep the sensor's complaint as the last, strongest word.
ENTRY = (
    "I stopped between 6 and 7 because at 8:47 the courier loaded "
    "19 boxes and a houseplant, called it 'one trip,' and my weight "
    "sensor filed a formal complaint."
)

MAX_CHARACTERS = 160


def output_directory() -> Path:
    """Return where the grader expects the entry, honouring an override.

    The grader provides a writable /output directory. OUTPUT_DIR exists
    only so the same program can be exercised locally and as an
    unprivileged user without touching the real /output.
    """
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def check_entry() -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not 1 <= len(ENTRY) <= MAX_CHARACTERS:
        raise ValueError(f"entry is {len(ENTRY)} characters, limit is {MAX_CHARACTERS}")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be exactly one clean line")
    if not ENTRY.startswith("I "):
        raise ValueError("entry must speak in the elevator's first person")
    if ENTRY[0] in "\"'" or ENTRY[-1] in "\"'":
        raise ValueError("entry must not be wrapped in quotation marks")


def main() -> None:
    check_entry()

    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    # Exact bytes, no trailing newline: the file is the line itself,
    # so its character count is the line's character count.
    target.write_bytes(ENTRY.encode("utf-8"))
    # Readable by the grader whatever umask the run started with. Only
    # the file we created is chmodded, never the output directory.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
