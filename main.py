import os

TEXT = (
    '"The Building Empties at Night", show no. 80, written for my person. '
    "2 episodes, one a day.\n"
    "1 REEL. Bram found flat 4B empty at 3:12 a.m., Mrs. Ito gone, kettle "
    "warm… Chosen: Bram sells his own tenancy to the buyer and follows "
    "Mrs. Ito.\n"
    "2 LABEL. …Mrs. Ito's sister lived four stops away, in a house with "
    "no fern at all. 'She never arrived,' the sister said, and set two "
    "cups out anyway, out of habit. On the train home Bram found, in the "
    "pocket of the seat in front, a rent receipt in Mrs. Ito's hand, "
    "dated tomorrow, for a flat in a building he had never heard of, "
    "signed by a caretaker with his own name.\n"
    "Next? A: Bram goes to that building tomorrow and meets the other "
    "Bram who signed it. B: Bram burns the receipt, buys back his flat "
    "at double price, and never asks. (not chosen yet)\n"
    "The Viewer: Two cups set out anyway, for a guest who never arrived. "
    "152 points."
)


def main():
    # Episodes 1-2, stamps REEL then LABEL, exactly as issued day two.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
