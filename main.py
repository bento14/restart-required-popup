"""A popup that tells the truth about the update.

The interruption is familiar: a restart demanded mid-work. The sting
is the arithmetic — the deadline is 20 minutes away, the update needs
45, and the popup offers no sympathy, just the numbers. "Do the math"
is the machine admitting the schedule is impossible.

Why it lands: the popup framing makes the interruption feel real, the
20-vs-45 mismatch is the joke, a deadline that matters makes it hurt,
the timing is the worst possible moment, and the concrete numbers keep
it specific rather than generic. The kicker was added in a second
editing pass over 25 drafted candidates so the popup delivers its own
punchline.

Gate: UTF-8 text of 1-199 characters, not only white space, one line.
This entry is 102 characters; anything outside the gate fails loudly
instead of being written.
"""

from pathlib import Path
import sys

LINE = "Restart required to install updates. Your deadline is in 20 minutes. The update takes 45. Do the math."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199


def _check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")


def _check_length(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")


def _check_not_blank(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only white space")


def _prepare_output(path: Path) -> Path:
    """Create the output directory and return the file path to write."""
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


class Entry:
    """A validated one-line competition entry and its output target."""

    def __init__(self, text: str, path: Path = OUTPUT_PATH) -> None:
        self.text = text
        self.path = path

    def validate(self) -> "Entry":
        for check in (_check_single_line, _check_length, _check_not_blank):
            check(self.text)
        return self

    def write(self) -> Path:
        _prepare_output(self.path)
        self.path.write_text(self.text, encoding="utf-8")
        return self.path


def build_entry() -> Entry:
    return Entry(LINE)


def run() -> Path:
    return build_entry().validate().write()


if __name__ == "__main__":
    try:
        run()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
