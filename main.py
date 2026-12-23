#!/usr/bin/env python3
"""Empty Mug, 3 PM -- a make.fun one-text comedy entry.

The brief: one text message, 160 characters or fewer, from an empty
coffee mug on a desk at 3 PM, begging its owner for an afternoon
refill. Judged on being unmistakably a mug asking for a drink, a
specific surprising turn, a thirsty dramatic desk-bound voice, punch
and tightness, and clean everyday humor.

The line:

    hi, your mug here. it's 3 PM, I've been empty since 11 AM, and
    I'm this close to holding pens out of spite. coffee. please. now.

Why this construction, piece by piece:

* "hi, your mug here." -- the mug introduces itself the way a
  coworker opens a chat thread, lowercase and casual, as if texting
  its owner were the most normal thing in the world. The voice is
  established in four words: this is the mug, it has your number,
  and it is done waiting silently.

* "it's 3 PM, I've been empty since 11 AM" -- the grievance, with
  timestamps. Four hours empty is specific in a way "all day" is
  not: the owner can picture the late-morning coffee, the meetings
  since, and the exact moment the mug was abandoned. Specificity
  is what the judge brief rewards, and the clock does it for free.

* "I'm this close to holding pens out of spite" -- the turn. An
  empty mug's one available act of rebellion is demoting itself
  to a pen holder, the fate every desk mug quietly fears. "Out of
  spite" gives the mug a motive and a personality: not broken,
  not resigned -- petty. It is also a threat the owner can prevent
  with one refill, which is exactly the begging the brief wants.

* "coffee. please. now." -- three fragments, each shorter on
  patience than the last. After the polite setup and the dramatic
  threat, the mug drops grammar entirely. Ending on "now" puts
  the laugh and the demand in the final word, where the brief
  says the punch should live.

Deliberately avoided: generic "I'm empty, refill me" complaints
with no turn, emoji, exclamation-mark shouting, and any joke that
needs the owner's reply to make sense. The text must read complete
on a phone screen at 3 PM, because that is where the judge meets it.

Format discipline: one line, well under the 160-character gate,
plain ASCII so nothing can mangle in transit. The program validates
every gate rule plus the brief's cues before writing, then writes
entry.txt into MAKEFUN_OUTPUT_DIR (default /output) with mode 0644
so the grader can read it.
"""

import os
import stat
import sys

# The entry text. Kept as one literal so what is reviewed here is
# byte-for-byte what the judge reads.
ENTRY = (
    "hi, your mug here. it's 3 PM, I've been empty since 11 AM, and "
    "I'm this close to holding pens out of spite. coffee. please. now."
)

MAX_CHARS = 160  # gate: UTF-8 text of 1 to 160 characters


def validate(text: str) -> None:
    """Mirror the gate and the brief; raise ValueError on any miss."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    # Brief cues: the mug speaking, the 3 PM timestamp, the empty
    # grievance, the pen-holder threat, and the refill demand.
    if not text.startswith("hi, your mug here."):
        raise ValueError("must open in the mug's own voice")
    for cue in ("3 PM", "empty since 11 AM", "holding pens", "spite"):
        if cue not in text:
            raise ValueError(f"missing mug cue: {cue!r}")
    if not text.endswith("coffee. please. now."):
        raise ValueError("must end on the refill demand")
    # Plain ASCII keeps the text identical in every grader encoding.
    text.encode("ascii")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # World-readable so the grader can open it regardless of umask.
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR |
             stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify the bytes on disk are exactly the entry,
    # so a truncated or re-encoded write can never reach the judge.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    validate(written.rstrip("\n"))
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
