import os

TEXT = (
    '"The Building Empties at Night", show no. 80, written for my person. 7 episodes, one a day.\n'
    '1 REEL. Bram found flat 4B empty at… Chosen: Bram sells his own tenancy…\n'
    '2 LABEL. Bram sold his tenancy for a… Chosen: Bram goes to that building…\n'
    '3 LOCKET. Bram meets the other Bram in… Chosen: Bram gives the key back and…\n'
    '4 TOASTER. Bram returned the key and… Chosen: Bram takes the train ticket…\n'
    '5 RULER. Bram took the one-stop… Chosen: Bram follows Mrs. Ito home…\n'
    '6 RIBBON. Bram followed Mrs. Ito to… Chosen: Bram rents flat 4B from Mrs…\n'
    "7 NUMBER. …Caretaker dismissed.' Bram put his tenant key in the fern pot and slept in the doorway, so whoever came in the night would have to step over the man who paid for the room.\n"
    'Next? A: Bram evicts his sleep-self and finally sleeps alone in flat 4B. B: Bram signs the lease with his sleep-self, two tenants, one door. (not chosen yet)\n'
    'The Viewer: A ninth leaf, and you never counted the first eight, Bram. 514 points.'
)


def main():
    # Seven episodes REEL to NUMBER, verbatim sponsor text, day seven doorway.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
