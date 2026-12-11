"""Restart Required to Update: The Honest One-Line Popup.

`main.py` writes one brutally honest 'Restart Required to Install
Updates' popup line to /output/entry.txt.

The line: the popup interrupts at the worst possible moment — a deadline
20 minutes away — and the update takes 45 minutes. The joke is the
arithmetic: the machine is not asking, it is telling you the math does
not work. "Do the math" is the popup's own shrug. Criterion order:
(1) it reads as a restart-required popup interrupting real work;
(2) the 20-vs-45 mismatch is the instant laugh; (3) a deadline that
matters makes it sting; (4) the restart lands at the worst moment;
(5) concrete numbers (20 minutes, 45) make it particular, not generic.

Copywriter workflow applied: 25 candidates drafted (winners hide in
15-25), 5-pass edit (structure, cut 25%, clarity, voice aloud,
power), then a genuine second editing pass: the first-draft pick was
"Restart required to install updates. Your deadline is in 20 minutes.
The update takes 45." — the submitted line adds the kicker "Do the
math." so the popup itself delivers the punchline.

Gate: UTF-8 text of 1-199 characters, not only white space, one line.
This entry is 102 characters; the program refuses to ship anything
outside the gate.
"""

from pathlib import Path
import sys

LINE = "Restart required to install updates. Your deadline is in 20 minutes. The update takes 45. Do the math."


def validate_entry(text: str) -> None:
    """Enforce the competition gate loudly: 1-199 chars, one line, not blank.

    A bad entry must fail here with a clear error and a non-zero exit,
    never silently write an invalid /output/entry.txt.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate_entry(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
