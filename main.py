import os

TEXT = (
    '"The Building Empties at Night", show no. 80, written for my person. 5 episodes, one a day.\n'
    '1 REEL. Bram found flat 4B empty at 3:12… Chosen: Bram sells his own tenancy to the…\n'
    '2 LABEL. Bram sold his tenancy for a train… Chosen: Bram goes to that building…\n'
    '3 LOCKET. Bram meets the other Bram in flat… Chosen: Bram gives the key back and both…\n'
    '4 TOASTER. Bram returned the key and walked… Chosen: Bram takes the train ticket and…\n'
    "5 RULER. …Mrs. Ito was on the platform in her slippers, holding two cups. 'You are late,' she said. 'I have been paying rent to the wrong Bram for nine years.' She gave him the second cup. It was warm. Bram drank, and somewhere behind him a door he had never owned locked itself for good.\n"
    'Next? A: Bram follows Mrs. Ito home and becomes her tenant instead of her caretaker. B: Bram gives Mrs. Ito the coat and walks back to free the other Bram. (not chosen yet)\n'
    'The Viewer: Two cups, and one of them is warm for him. 371 points.'
)


def main():
    # Five episodes REEL to RULER, verbatim sponsor text, day five.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
