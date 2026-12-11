"""Turning a seed into a paper.

One master paper is picked for the whole exam: 90 questions, 9 from each of the
10 topics, split 4 easy / 3 medium / 2 hard per topic, and no setter appearing
more than 6 times.

Every centre gets those same 90 questions, in a different order. The order is
the fingerprint - it is what tells you later which centre a paper came from.
"""

import random

import bank

PER_TOPIC = {"easy": 4, "medium": 3, "hard": 2}
SETTER_CAP = 6


def master_paper(exam_seed):
    """Pick the 90 questions for this exam. Same seed always gives the same paper."""
    rows = bank.load()
    rng = random.Random(exam_seed)
    chosen, used = [], {}

    for topic in sorted({r["topic"] for r in rows}):
        for level, want in PER_TOPIC.items():
            pool = [r for r in rows if r["topic"] == topic and r["level"] == level]
            rng.shuffle(pool)
            taken = 0
            for row in pool:
                if taken == want:
                    break
                if used.get(row["setter"], 0) >= SETTER_CAP:
                    continue
                chosen.append(row)
                used[row["setter"]] = used.get(row["setter"], 0) + 1
                taken += 1

    return chosen


def paper_for(master, seed):
    """The same questions as every other centre, shuffled by this centre's seed."""
    paper = list(master)
    random.Random(seed).shuffle(paper)
    return paper


def as_text(paper, centre_id):
    lines = [f"GHOST PAPER - CENTRE {centre_id}", ""]
    for number, row in enumerate(paper, 1):
        lines.append(f"{number}. {row['text']}")
    return "\n".join(lines) + "\n"


def normalise(line):
    return " ".join(line.lower().replace("?", "").replace(".", "").split())


def parse(text):
    """Read a leaked paper back into a list of question lines."""
    out = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.upper().startswith("GHOST PAPER"):
            continue
        head, _, rest = line.partition(". ")
        if head.isdigit() and rest:
            line = rest
        else:
            head, _, rest = line.partition(") ")
            if head.isdigit() and rest:
                line = rest
        out.append(normalise(line))
    return out
