# SPDX-License-Identifier: MIT
import os

# Golden Hand Cream: hand-cream class. One 50g tube bottle:
# 47.5g cream base + 2.5g fragrance (5%, 50 drops).
RECIPE = (
    "Golden Hand Cream, a J'adore-inspired scented hand cream "
    "for one 50g tube bottle: spoon 47.5g unscented cream base "
    "into a bowl, then count in 2.5g fragrance oils (5%, 50 "
    "drops) base first: musk 4, vanilla 4, cedar 1, blackberry 1; "
    "then heart: jasmine 5, lily-of-the-valley 2, tuberose 2, "
    "freesia 2, rose 5, orchid 2, plum 2, violet 2; then top "
    "last: pear 5, melon 2, magnolia 2, peach 2, mandarin 2, "
    "bergamot 2. Fold slowly 1 minute, spoon into the tube. Rest "
    "cool and dark 7 days; sniff-test day 3, jasmine should bloom "
    "first. Massage a pea-size dab over hands and wrists: pear "
    "sparkles, jasmine-rose blooms, musk-vanilla-cedar trails 6-8 "
    "hours on skin. Patch test a dab rubbed on your inner "
    "forearm, wait 24 hours, skip broken skin, wash off if it "
    "itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
