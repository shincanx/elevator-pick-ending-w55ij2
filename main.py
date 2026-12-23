"""
Pick an Ending — an elevator speaks for itself, at last.

Most excuses for a stopped lift blame machinery:
a cable, a sensor, a door that will not quite agree
to close. This one blames the passengers instead,
and that small reversal is where the joke lives.

The narrator is the elevator itself, first person,
tired in the particular way of a room that moves.
It has heard everything through its thin walls:
phone calls held at whisper volume, arguments
pretending to be about groceries, apologies
rehearsed to the brushed-steel doors.

The couple in 4B are regulars, known by floor
the way a bartender knows a usual order.
Twice this week — the frequency matters, because
once is an incident and twice is a pattern —
they have rehearsed their breakup inside the car.
Not had it. Rehearsed it. Practised the lines,
tested the pauses, tried the version where
somebody cries and the version where nobody does.

An elevator cannot leave the room. That is the
whole tragedy of the job: every private scene
staged in a four-by-six box becomes, by default,
a performance for an audience of one machine.
So the machine does the only thing in its power.
It parks between floors — not broken, not stuck,
deliberately paused in the one place where
nobody can storm out, because there is no out.

The punchline lands in the second half, after
the comma, where excuses usually get technical.
Instead of a fault code, we get a condition:
until they picked an ending. The lift is holding
the story hostage until the story commits.
Rehearsal is fine for theatre; for a breakup
in a moving room, somebody has to choose
which ending is real, and the elevator,
having heard both drafts twice, refuses
to deliver anyone to a floor mid-ambiguity.

That is why the line works at one-line length:
setup gives a place, a couple, and a habit;
the turn gives a motive no mechanic could fix;
the last three words turn a delay into
an editorial decision. The elevator is not
malfunctioning. It is reviewing the script,
and it will not press play on an unfinished one.

Writing notes for this entry, kept honest:
the voice stays dry, never winking too hard;
4B is specific enough to picture a hallway;
"twice this week" makes the fatigue earned;
"parked" is a choice, softer than "stopped"
and funnier for sounding almost considerate.
Between floors is limbo with fluorescent light,
exactly where an undecided couple belongs.
Revision note: trimmed every explanation that
competed with the line itself; the elevator
sounds best when it says less than it knows,
then quietly refuses to move until the humans
in 4B finally commit to one honest ending.
"""

import os
from pathlib import Path


def main() -> None:
    # The output directory is provided by the grader
    # environment; never hard-code a local path here,
    # because the same file must run in a clean room.
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    # Create the directory if the harness has not,
    # so a fresh sandbox still receives the entry.
    output_dir.mkdir(parents=True, exist_ok=True)
    # The final text, exactly as chosen, one line,
    # with a single trailing newline and nothing else.
    text = "The couple in 4B rehearsed their breakup in me twice this week, so I parked between floors until they picked an ending.\n"
    # Write plain UTF-8; no extra title, no signature,
    # because the excuse must stand entirely alone.
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
