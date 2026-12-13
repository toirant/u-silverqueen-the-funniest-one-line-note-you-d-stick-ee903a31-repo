# SPDX-License-Identifier: MIT
"""The funniest one-line note you'd stick on a bathroom mirror.

A sticky note has about two seconds to work: someone is half awake,
toothbrush in hand, hair doing whatever it wants. So the line has to
sound like a real person who lives with them, not a greeting card.

The joke here is domestic and specific. Snoring is the least romantic
thing a partner does all night, and comparing it to a chainsaw
auditioning for a horror film gives it a picture you can hear. Then
the turn matters more than the insult: after that racket, this is
still the face you'd choose to wake up next to, and the coffee is
already on. Teasing first, warmth second, caffeine as proof.

That order is deliberate. A note that only says something sweet gets
smiled at and forgotten. A note that roasts you and then forgives
you for it gets stuck back up tomorrow.
"""

import os

# The note itself. Kept under the 140-character gate with room to
# spare, because a sticky note that needs a second sticky note has
# already lost.
NOTE = (
    "Morning. You snored like a chainsaw auditioning for a horror "
    "film, but you're still my favourite view. Coffee's on."
)

# Fail loudly in development rather than quietly at the gate if a
# future edit ever pushes the note past the limit.
assert 1 <= len(NOTE) <= 140, f"note is {len(NOTE)} characters"


def main() -> None:
    """Write the one-line note to /output/entry.txt for the judge."""
    # The grader reads exactly this path; create the folder in case
    # a local run starts from a clean checkout without it.
    os.makedirs("/output", exist_ok=True)

    # One line, no trailing decoration. A single newline is fine for
    # text files and keeps the character count honest.
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")

    # Echo it so a local run shows what was written without needing
    # to cat the output file afterwards.
    print(NOTE)


if __name__ == "__main__":
    main()
