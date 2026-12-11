"""Set up the exam and give every centre its own locked paper, weeks before the day.

Run:  python distribute.py --centres 500

What it leaves behind:
  data/centres.json                 each centre's id, name and seed
  data/dist/centre-XXX.paper.enc    that centre's paper, already encrypted
  data/trustees/trustee-N.share     one share of the release key per trustee

The release key itself is not saved anywhere. After this runs only the five
trustees have it, and only three of them together can rebuild it.
"""

import argparse
import json
import os
import random

import crypto
import paper

AREAS = ["Hubballi", "Belagavi", "Mysuru", "Tumakuru", "Davanagere",
         "Kalaburagi", "Mangaluru", "Shivamogga", "Ballari", "Vijayapura"]
KINDS = ["Govt PU College", "St Mary's School", "National Public School",
         "District Model College", "Sri Siddaganga College"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--centres", type=int, default=500)
    args = ap.parse_args()

    exam_seed = random.getrandbits(48)
    master = paper.master_paper(exam_seed)
    release_key = os.urandom(16)

    os.makedirs("data/dist", exist_ok=True)
    os.makedirs("data/trustees", exist_ok=True)

    centres, biggest = [], 0
    for i in range(1, args.centres + 1):
        seed = random.getrandbits(32)
        centres.append({"id": i,
                        "name": f"{random.choice(KINDS)}, {random.choice(AREAS)}",
                        "seed": seed})

        text = paper.as_text(paper.paper_for(master, seed), i)
        key = crypto.derive(release_key, f"centre-{i}")
        path = f"data/dist/centre-{i:03d}.paper.enc"
        with open(path, "wb") as f:
            f.write(crypto.encrypt(key, text.encode()))
        biggest = max(biggest, os.path.getsize(path))

    with open("data/centres.json", "w") as f:
        json.dump({"exam_seed": exam_seed, "centres": centres}, f, indent=1)

    for x, piece in crypto.split(release_key, shares=5, need=3):
        with open(f"data/trustees/trustee-{x}.share", "wb") as f:
            f.write(bytes([x]) + piece)

    print(f"Master paper  : {len(master)} questions, "
          f"{len({r['topic'] for r in master})} topics, "
          f"{len({r['setter'] for r in master})} setters")
    print(f"Centres       : {len(centres)} papers built and encrypted into data/dist/")
    print(f"Paper size    : up to {biggest} bytes on disk, different order for every centre")
    print("Release key   : split 3-of-5 across data/trustees/, then thrown away")
    print("Centre 214    : " + next(c["name"] for c in centres if c["id"] == 214))


if __name__ == "__main__":
    main()
