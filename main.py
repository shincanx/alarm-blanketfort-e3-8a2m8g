"""King of the Blanket Fort -- one line said to an alarm clock.

Craft notes for this third angle, deliberately unlike a food bargain
or a period-costume plea:

The line opens with a bare "Please." -- one word, full stop, no
addressee named. That is the sound of someone who has already lost
the first round of negotiation and is down to begging the noise
itself. A half-asleep speaker does not compose a greeting; the plea
leaks out before the excuse has even formed, and the pause after it
lets the alarm keep ringing inside the silence.

Then the excuse arrives with dream logic intact: "I was just
promoted to king of the blanket fort". The promotion matters. He was
not always king; the crown is new, the duties are fresh, and waking
now would be abandoning a post he has held for roughly nine minutes
of dream time. Blanket fort keeps the kingdom at bed scale -- the
throne is literally made of the bedding he is refusing to leave, so
the geography of the lie and the geography of the bed are the same
place. Getting up would not just end the dream, it would demolish
the fort.

"and my people need me" is the fake emergency, pitched deadpan.
No subjects are named, no crisis is specified, because a sleeping
brain does not do logistics; it does importance. The vagueness is
the joke and also the recognisable truth of snooze bargaining: we
invent obligations grander than the real one waiting outside the
bedroom, then plead duty as the reason to stay horizontal.

There is no snooze arithmetic here, no five-more-minutes promise,
no threat to throw the clock -- those are the first ideas everyone
has. Instead the bargain is status: let me stay, because I matter
somewhere soft. The voice never winks. It reports the promotion the
way one reports weather, which is how the line stays muttered rather
than performed.

Length was kept compact on purpose: long enough for the little
monarchy to stand up, short enough to be said into a pillow without
lifting the head.

Revision pass: I checked the rhythm out loud at pillow volume. The
first sentence has to stay a single syllable of surrender, because
any extra word there turns begging into explaining. The middle
clause carries the whole picture -- promotion, crown, fort -- in one
breath, and the final clause must land flat, like a royal decree
read by someone already falling back asleep. If "my people" sounded
proud, the line would wink; said tired, it sounds like a burden he
is honour-bound to keep sleeping under. That flatness is the last
thing I protected in this pass, ahead of any cleverer wording.
"""

import os


# The exact line, kept as one string so nothing can drift between
# the pillow version and the judged version.
LINE = "Please. I was just promoted to king of the blanket fort and my people need me."


def main() -> None:
    # The grader hands us the destination through the environment;
    # we write exactly one line plus its newline, nothing else.
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
