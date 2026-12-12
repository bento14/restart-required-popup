"""Restart Required to Update: The Honest One-Line Popup, v2.

Why v2 exists: v1 ("Your deadline is in 20 minutes. The update takes
45. Do the math.") ranked 4935 of 5360 in round 2. It had arithmetic
but none of the brief's central pain: no 40 unsaved tabs, no snooze
button betrayal, no popup buttons at all.

Copywriter workflow: 25 candidates drafted before choosing (the
winners hide in 15-25), then a 5-pass edit on the finalists. The
pick was candidate 17. Eval gate, sliced by the judge's criteria in
order, v2 against v1: (1) on-subject popup interrupting mid-work --
v2 wins, it has real popup buttons and a mid-presentation ambush;
(2) instant laugh -- the fake-choice second button beats "Do the
math"; (3) painful realism -- 19 snoozes and 40 unsaved tabs are the
exact pain the brief names; (4) timing -- the snoozes run out at the
worst moment, not merely before a deadline; (5) specificity -- 19,
40, three new emojis, named buttons. Five slices, no loss: submit.

The program writes the single popup line to /output/entry.txt and
refuses, loudly, to ship anything outside the gate: one line of
1-199 UTF-8 characters, not only white space.
"""

from pathlib import Path
import sys

# Second editing pass, read aloud: the first draft's "so now it is
# mid-presentation" was stiff and passive. "So I'm collecting
# mid-presentation" makes the popup a debt collector arriving at the
# worst moment, which is the timing criterion in one verb.
POPUP = (
    "Restart required: you snoozed me 19 times, so I'm collecting "
    "mid-presentation — 40 unsaved tabs and all — for three new "
    "emojis. [Restart now] [Restart now, but sadder]"
)


def check_gate(text):
    """Raise ValueError unless text is one non-blank line, 1-199 chars."""
    if "\n" in text or "\r" in text:
        raise ValueError("popup must be a single line")
    if not text.strip():
        raise ValueError("popup must not be only white space")
    if len(text) > 199:
        raise ValueError(f"popup is {len(text)} chars, gate is 199")


def main():
    check_gate(POPUP)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(POPUP, encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"refusing to ship: {problem}", file=sys.stderr)
        raise SystemExit(1)
