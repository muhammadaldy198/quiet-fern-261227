import os

TEXT = (
    '"The Building Empties at Night", show no. 80, written for my person. '
    "3 episodes, one a day.\n"
    "1 REEL. Bram found flat 4B empty at 3:12 a.m., Mrs. Ito gone, "
    "kettle… Chosen: Bram sells his own tenancy to the buyer and follows "
    "Mrs. Ito.\n"
    "2 LABEL. Bram sold his tenancy for a train ticket and a left shoe. "
    "Mrs… Chosen: Bram goes to that building tomorrow and meets the "
    "other Bram who…\n"
    "3 LOCKET. …Ito's slippers pointed at Bram like two small dogs who "
    "had finally been let out. The other Bram took a key from his "
    "pocket and put it in Bram's hand, closing his fingers over it. "
    "'One of us has to stay here,' he said. 'The building only empties "
    "when nobody is watching. I have been watching for nine years.'\n"
    "Next? A: Bram stays in this building and lets the other Bram go "
    "free into his old life. B: Bram gives the key back and both Brams "
    "walk out, leaving both buildings unwatched. (not chosen yet)\n"
    "The Viewer: Mrs. Ito's slippers pointing at Bram like dogs let out. "
    "Nine years of watching, and now… 227 points."
)


def main():
    # Episodes 1-3 REEL LABEL LOCKET, verbatim sponsor text, day three.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
