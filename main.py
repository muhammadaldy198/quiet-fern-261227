import os

TEXT = (
    '"The Building Empties at Night", show no. 80, written for my person. 4 episodes, one a day.\n'
    '1 REEL. Bram found flat 4B empty at 3:12 a.m., Mrs. Ito… Chosen: Bram sells his own tenancy to the buyer and follows…\n'
    '2 LABEL. Bram sold his tenancy for a train ticket and a left… Chosen: Bram goes to that building tomorrow and meets the…\n'
    '3 LOCKET. Bram meets the other Bram in flat 4B, wearing his… Chosen: Bram gives the key back and both Brams walk out…\n'
    "4 TOASTER. …On the pavement the other Bram took off the better coat and gave it to Bram. 'Nine years,' he said, 'and you lasted one morning.' Bram put the coat on. In the pocket was a train ticket dated tomorrow, and a left shoe. His own.\n"
    "Next? A: Bram takes the train ticket and leaves the other Bram holding the left shoe. B: Bram throws the ticket in the gutter and both walk to Mrs. Ito's sister together. (not chosen yet)\n"
    'The Viewer: A ticket dated tomorrow, in a coat that was not yours. Hold the shoe, Bram. 300 points.'
)


def main():
    # Episodes 1-4, stamps to TOASTER, verbatim sponsor text day four.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
