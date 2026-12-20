"""A toddler negotiates bedtime, in one line.

Gate (kit RULES.txt): /output/entry.txt, UTF-8, 1-120 characters.
Judge brief, in order: one funny line a toddler says negotiating
bedtime, vegetables or one more story; a real toddler voice, the
child's own rhythm and logic, not adult baby talk; the joke lands
in one read; a fresh angle over stock lines; truly one line within
120 characters. Drafts are scored in exactly that order below.
The winning logic is a toddler's: the body is not tired, it is
merely practising, and practice needs one more story.
"""

import os

# (line, on_brief, toddler_voice, one_read, fresh, one_line)
CANDIDATES = [
    # Tightened on the second pass: "slow blinking" is how a
    # toddler would name it, and the please is the negotiation.
    (
        "I'm not sleepy, my eyes are just practising slow "
        "blinking, so one more story to help them practise, "
        "please.",
        5, 5, 5, 5, 5,
    ),
    (
        "One more story, please, the moon is still awake and it "
        "would be rude to sleep before a guest.",
        5, 4, 5, 5, 5,
    ),
    (
        "No bed yet, my pillow was lonely all day so first I have "
        "to tell it everything, and that takes two stories.",
        5, 5, 4, 5, 4,
    ),
    (
        "I can't sleep yet, Teddy hasn't heard the ending and he "
        "gets scared when stories stop in the middle.",
        5, 5, 4, 4, 5,
    ),
    (
        "The broccoli is a tiny tree and I'm not a giraffe, so "
        "can we do the story instead?",
        5, 4, 5, 3, 5,
    ),
]

WEIGHTS = (32, 16, 8, 4, 2)


def pick():
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (
            sum(w * s for w, s in zip(WEIGHTS, c[1:])),
            -len(c[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 120, len(line)
    assert "\n" not in line
    return line


def main():
    target = os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(pick())


if __name__ == "__main__":
    main()
