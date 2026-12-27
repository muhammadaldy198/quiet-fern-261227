import os

TEXT = (
    '"The Building Empties at Night", show no. 80, written for my person. '
    "1 episode, one a day.\n"
    "1 REEL. …Bram found flat 4B empty again, bed made, kettle warm, and "
    "Mrs. Ito's slippers pointing at the door like two small dogs waiting "
    "to be let out. On the kitchen table sat her rent, exact to the coin, "
    "and a note in her hand: 'Gone to live with my sister. Do not water "
    "the fern.' Bram had watered that fern for nine years. He did the one "
    "thing his lease forbids: he signed the empty flat over to himself, "
    "in ink, as tenant of record, so the building could not be sold out "
    "from under the sleepers who remained. Then the fern, unwatered for "
    "the first time, dropped one leaf onto the signature, and every door "
    "on the fourth floor unlocked itself at once.\n"
    "Next? A: Bram moves into 4B and lets the remaining tenants vote on "
    "his rent. B: Bram sells his own tenancy to the buyer and follows "
    "Mrs. Ito. (not chosen yet)\n"
    "The Viewer: Two small dogs at the door, and a fern nobody is allowed "
    "to water. 75 points."
)


def main():
    # Episode 1 of the series, exactly as issued after the first day.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
