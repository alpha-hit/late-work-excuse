"""One-line excuse for being late to work.

Candidates drafted in-session:
1. "Sorry I'm 23 minutes late — my neighbour's toddler hid my left shoe
   in the rice cooker, and getting it back cost me two crackers and my
   last dinosaur sticker."
   Chosen: exact minutes, concrete objects, a negotiation with a price,
   and the dinosaur sticker lands as the final twist. Sayable aloud.
2. "Sorry I'm 17 minutes late — my cat fell asleep on my work badge,
   and I don't move a sleeping supervisor without written approval."
   Rejected: cat-on-things excuses are well worn; weaker objects.
3. "I was on time until the bus driver stopped for 11 minutes to return
   a lost umbrella to a woman who then boarded the wrong bus."
   Rejected: drifts toward generic transport delay; twist arrives late.
"""

EXCUSE = (
    "Sorry I'm 23 minutes late \u2014 my neighbour's toddler hid my left "
    "shoe in the rice cooker, and getting it back cost me two crackers "
    "and my last dinosaur sticker."
)


def main() -> None:
    assert "\n" not in EXCUSE
    print(EXCUSE)


if __name__ == "__main__":
    main()
