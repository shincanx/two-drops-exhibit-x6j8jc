"""Exhibit 12: a museum placard taped to a shared coffee machine.

The joke is curatorial restraint. Instead of scolding the anonymous
colleague who left two drops in the pot, the note catalogues the
offence like a gallery label: an exhibit number, a title in quotes,
an unknown artist, and a medium line that smuggles the accusation in
as art materials -- coffee and avoidance. "On loan from whoever
emptied the pot" keeps the sting polite and deniable, because a loan
credit is the most respectable sentence in any museum, while here it
quietly names the culprit without naming anyone. The closing pair
borrows the two instructions every gallery visitor already knows by
heart and flips the second one: do not touch the artwork, but do
refill the pot. That reversal is the whole ask, delivered in six
words, each wrapped in a museum-grade "please" that makes the second
one impossible to refuse without looking like a vandal. It stays
family-friendly, and readable in one glance by someone still
half asleep and holding an empty mug. Six angles were drafted for
this note -- museum label, archaeology site report, auction lot,
nature documentary, lost-and-found, and recipe card -- and the label
won because its format is instantly recognised, its accusation hides
inside respectable vocabulary, and its final instruction lands as a
punchline rather than a complaint. The archaeology and auction
versions were close, but both needed a beat longer to decode; the
placard reads itself. Nothing here shouts, which is exactly why it
stings: the machine has been turned into a gallery, the two drops
into a masterpiece, and the person who left them into an artist who
would rather stay unknown than make a fresh pot for everyone else.
The placard never raises its voice; it simply hangs there, framed by
the machine itself, waiting for the artist to come back and sign it
the only way that matters -- with a full pot, brewed for the room.
"""

import os

NOTE = (
    "EXHIBIT 12 — 'Two Drops,' artist unknown. Medium: coffee and "
    "avoidance. On loan from whoever emptied the pot. Please do not "
    "touch. Please do refill."
)


def main():
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
