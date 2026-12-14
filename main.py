"""One line: the funniest excuse for being late.

Draft shortlist, scored by hand on: lands in two seconds, concrete
detail, absurd-but-believable, deadpan, short. The winner gets picked
in the revision pass below the shortlist.
"""

import os

CANDIDATES = [
    # concrete detail + personification
    "Sorry I'm late - my cat sat on my keys, made eye contact, and charged me one (1) can of tuna for their release.",
    "I left on time, but my GPS said 'recalculating' so many times I pulled over to let it finish its sentence.",
    "Sorry, a family of ducks crossed the road, stopped halfway, and held a meeting about it.",
    "I was ready at 8:59, then my sock drawer staged an intervention about the other sock.",
    # reversal
    "Sorry I'm late - I left early, got here early, panicked, and went home to check I'd locked the door.",
    "Traffic was fine; I just followed a shortcut my grandfather swore by in 1974.",
    "I followed the shortcut, discovered a new neighborhood, and briefly became a local legend there.",
    # self-deprecating
    "Sorry I'm late - I sat down fully dressed 'for one second' and woke up 40 minutes later still holding my shoes.",
    "My alarm went off, but I negotiated a five-minute extension and my bed had a better lawyer.",
    "Sorry I'm late; I got here at 8:50, saw everyone, and hid in my car until I felt emotionally employable.",
    # absurd but believable
    "My car wouldn't start because it heard where we were going.",
    "Sorry - my elevator stopped at every floor to let my regrets get in.",
    "A pigeon stole my croissant and I had to give myself a full eyewitness statement.",
    "Sorry I'm late - my reflection took longer than me to get ready and refused to be rushed.",
    "I tried to leave, but my houseplant looked at me like that again.",
]

# Revision pass: the cat/tuna draft is cute but a stock pet excuse.
# The winner merges the two strongest angles above - arriving early
# (reversal) and hiding in the car (the excuse nobody dares say) -
# into one deadpan line with a concrete time and the punchline last:
# he prepared himself straight into the lateness he was avoiding.
LINE = (
    "Sorry I'm late \u2014 I arrived at 8:50, sat in my car to mentally "
    "prepare, and prepared straight into being late."
)


def validate(line: str) -> str:
    """Hold the line to the gate: one line, 1-200 chars, not blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-200")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
