import os

TEXT = (
    '"The Building Empties at Night", show no. 80, written for my person. 6 episodes, one a day.\n'
    '1 REEL. Bram found flat 4B empty at… Chosen: Bram sells his own tenancy…\n'
    '2 LABEL. Bram sold his tenancy for a… Chosen: Bram goes to that building…\n'
    '3 LOCKET. Bram meets the other Bram in… Chosen: Bram gives the key back and…\n'
    '4 TOASTER. Bram returned the key and… Chosen: Bram takes the train ticket…\n'
    '5 RULER. Bram took the one-stop… Chosen: Bram follows Mrs. Ito home…\n'
    "6 RIBBON. …She held out a tenant's key, not a caretaker's. Bram took it and crossed his own name off the caretaker roster in ink. Upstairs, flat 4B opened by itself, and his slippers were already inside, pointing at the door.\n"
    'Next? A: Bram rents flat 4B from Mrs. Ito and knocks before entering, every night. B: Bram sleeps in the cupboard and lets his sleep-self keep flat 4B. (not chosen yet)\n'
    'The Viewer: Slippers already inside, pointing at the door, as if he had walked in yesterday. 443 points.'
)


def main():
    # Six episodes REEL to RIBBON, verbatim sponsor text, day six sleep-self.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
