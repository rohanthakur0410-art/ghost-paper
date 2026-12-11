"""Feed it a leaked paper. It tells you which centre it came from, and how sure it is.

Run:  python leak_check.py leaked.txt

How it works: every centre's paper is rebuilt from its seed, and the leaked
paper is compared against all of them by order. The centre whose order the leak
follows is the answer. The confidence is how well it matches, plus how far
ahead it is of the next centre.
"""

import argparse
import bisect
import json

import paper


def longest_run(numbers):
    """Longest run of the leaked lines that still appears in the same order."""
    tails = []
    for value in numbers:
        spot = bisect.bisect_left(tails, value)
        if spot == len(tails):
            tails.append(value)
        else:
            tails[spot] = value
    return len(tails)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    args = ap.parse_args()

    state = json.load(open("data/centres.json"))
    master = paper.master_paper(state["exam_seed"])
    where = {paper.normalise(row["text"]): i for i, row in enumerate(master)}

    leaked = paper.parse(open(args.file).read())
    known = [line for line in leaked if line in where]
    edited = len(leaked) - len(known)

    if not known:
        print("None of these lines are in this exam's paper. Wrong exam, or not a paper.")
        return

    scores = []
    for centre in state["centres"]:
        order = paper.paper_for(master, centre["seed"])
        position = {paper.normalise(row["text"]): i for i, row in enumerate(order)}
        scores.append((longest_run([position[line] for line in known]) / len(known), centre))
    scores.sort(key=lambda pair: pair[0], reverse=True)

    best, centre = scores[0]
    second = scores[1][0]
    confidence = 0.6 * best + 0.4 * (best - second) / best

    if edited:
        print(f"Leaked lines  : {len(leaked)} ({edited} of them are not in this exam's paper)")
    else:
        print(f"Leaked lines  : {len(leaked)}")
    print(f"Centres tried : {len(scores)}")
    print(f"Best match    : centre {centre['id']}, {centre['name']}")
    print(f"Order match   : {round(best * len(known))} of {len(known)} lines follow that centre's order "
          f"({round(best * 100)}%)")
    print(f"Runner-up     : centre {scores[1][1]['id']} at {round(second * 100)}%")
    print(f"Confidence    : {round(confidence * 100)}%")
    if edited:
        print(f"Also          : {edited} line(s) were typed in or changed after printing")


if __name__ == "__main__":
    main()
