"""Entry for a make.fun judged-artifact bounty: writes the seven-day
desk-break plan to entry.txt.

One short routine a day, five minutes or less, no equipment: stretches,
eye rest, posture work and a breathing reset, each day named with its
moves, its hold/repeat counts and the time of day to do it, so a beginner
can follow it cold at their desk. The output path honours
MAKEFUN_OUTPUT_DIR so the judge harness can point it at /output;
defaulting to /output keeps the local run identical to the judged run.
"""
import os

PLAN = (
    "Seven-Day Desk-Break Plan - 5 minutes a day, no equipment. "
    "Move gently; stop if anything hurts. "
    "Every day ends with 3 slow breaths (in 4, out 6); every hour, look 20 ft away for 20 seconds.\n"
    "Mon 10:30 - Neck & shoulders: slow neck rolls, 4 each way; shoulder rolls, 10 back; chin tucks, hold 5 sec x5.\n"
    "Tue 15:00 - Eyes & breath: gaze 20 ft away, 20 sec x3; slow blinks x10; breathe in 4, out 6, x5.\n"
    "Wed 10:30 - Spine: seated twist, hold 15 sec each side x2; seated cat-cow x8; stand, reach arms up, hold 10 sec.\n"
    "Thu 15:00 - Hands & wrists: wrist circles, 10 each way; spread fingers wide, hold 5 sec x5; shake hands loose, 20 sec.\n"
    "Fri 10:30 - Posture: sit tall, squeeze shoulder blades, hold 5 sec x8; chest opener, arms back, hold 15 sec x2; march in place, 30 sec.\n"
    "Sat 11:00 - Full reset: neck rolls 4 each way, shoulder rolls 10, seated twist 15 sec each side, eye rest 20 sec, breathing x5.\n"
    "Sun - Rest: one 5-minute walk plus the breathing reset x5. Repeat next week."
)

EXPECTED_CHARS = 970
EXPECTED_LINES = 8  # one intro line plus one line per day, Mon-Sun

def write_entry(out_dir, text):
    """Write *text* to entry.txt inside *out_dir* (creating it first)."""
    assert len(text) == EXPECTED_CHARS, f"entry must be {EXPECTED_CHARS} chars, got {len(text)}"
    assert text.count("\n") == EXPECTED_LINES - 1, "entry must have exactly one line per day plus intro"
    assert not text.endswith("\n"), "entry must not end with a trailing newline"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir, PLAN)

if __name__ == "__main__":
    main()
