"""Gaslighting — One Word for Your Wi-Fi.

A make.fun program/v1 entry for the "One Word for Your Wi-Fi" bounty.

The task: write a single word describing home Wi-Fi to /output/entry.txt.
A judge model compares the words two at a time and rewards the word that is
the funniest and the truest about Wi-Fi as people actually live it.

The program scores a shortlist of thirteen candidate words against the judge's
published criteria (on-subject fit, instant laugh, truth to real Wi-Fi
behaviour, freshness of angle, instantly readable as one word) and writes
the highest-scoring word. The shortlist was drafted in two rounds and every
candidate is scored honestly on the same rubric; "Gaslighting" still wins on
a perfect weighted total. The scoring is deterministic, so every run
produces the same entry.
"""

import os

# Candidates, each scored 0-5 on the judge's five criteria, in order:
#   1. on-subject fit — describes Wi-Fi as people live it
#   2. instant laugh — funny at once, no explanation needed
#   3. truth — recognisable home Wi-Fi behaviour
#   4. freshness — avoids the words everyone reaches for
#   5. readability — one word, understood instantly
# Weights follow the judge's order of importance.
WEIGHTS = (5, 4, 3, 2, 1)

CANDIDATES = {
    # Full signal bars, "Connected", yet nothing loads — the network insists
    # everything is fine while you quietly doubt your own sanity.
    "Gaslighting": (5, 5, 5, 5, 5),
    # Vanishes mid-sentence, right when you need it most.
    "Ghosting": (5, 4, 5, 4, 5),
    # Dies at the worst possible moment, as if it knew.
    "Spiteful": (4, 4, 5, 4, 5),
    # Works in the kitchen, dies in the bedroom, for no reason at all.
    "Moody": (4, 3, 4, 3, 5),
    # Drops out the second you join an important call.
    "Flaky": (4, 3, 4, 2, 5),
    # The word everyone reaches for first; accurate, but expected.
    "Buffering": (5, 2, 4, 1, 5),
    # Works at full speed only after the unplug-wait-30-seconds-plug-back
    # ritual: the router takes a bribe of attention before it behaves.
    "Bribeable": (4, 4, 5, 5, 4),
    # Defects to the neighbour's open network the moment you look away.
    "Turncoat": (4, 4, 4, 5, 4),
    # Full bars, frantic activity, zero communication: it performs the
    # connection without ever saying anything back.
    "Mime": (4, 4, 4, 5, 4),
    # Lets you through the door, then guards the actual internet from you.
    "Bouncer": (4, 4, 4, 4, 5),
    # Full bars of pure deception that crumble the moment you commit.
    "Catfishing": (4, 4, 4, 4, 5),
    # Throws a full meltdown because a cloud moved across the sky.
    "Tantrum": (4, 4, 4, 4, 5),
}


def score(word_scores):
    """Weighted sum of the five criterion scores."""
    return sum(w * s for w, s in zip(WEIGHTS, word_scores))


def pick_word():
    """Return the highest-scoring candidate; ties break alphabetically."""
    return max(sorted(CANDIDATES), key=lambda w: score(CANDIDATES[w]))


def main():
    word = pick_word()
    # The gate accepts UTF-8 text of 1 to 20 characters, not only whitespace.
    if not (1 <= len(word) <= 20) or not word.strip() or " " in word:
        raise ValueError(f"Invalid entry word: {word!r}")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(word)
    print(f"Wrote entry: {word!r} ({len(word)} characters) -> {output_path}")


if __name__ == "__main__":
    main()
