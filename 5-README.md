# Ghost Paper

A working demo of the exam system: papers are built per centre and shipped
locked weeks early, opened on exam morning with a 52-character code that three
of five trustees release, and traced back to the centre if they leak.

The whole trick: **the paper never travels on exam morning. Only a code does.**

That is `python demo.py` running end to end:

![demo](demo.png)

## What's in here

| File | What it does |
|---|---|
| `bank.py` | 200 questions, 10 topics, tagged by setter and difficulty |
| `paper.py` | picks the 90 questions for the exam, then shuffles them per centre |
| `crypto.py` | the lock, and the 3-of-5 key split |
| `distribute.py` | builds all 500 papers and writes them out locked |
| `release.py` | three trustees say yes, it prints that centre's code |
| `open_paper.py` | the centre side. Works offline |
| `leak_check.py` | feed it a leaked paper, it names the centre |
| `demo.py` | runs all of it in one go |

Python 3 only. No pip install, no internet.

## Run it

```
python demo.py
```

That walks through the full story in about a second. To do the steps one at a
time:

```
python distribute.py --centres 500
python release.py --centre 214 --yes 1 3 4
python open_paper.py --centre 214 --code-file data/release/centre-214.code.txt
python leak_check.py leaked.txt
```

`--yes 1 3 4` means trustees 1, 3 and 4 replied YES on WhatsApp. Try `--yes 1 2`
and it refuses.

## The four things it proves

**1. The paper is already at the centre, locked.**
`distribute.py` builds 500 papers, encrypts each one with its own key, and writes
it to `data/dist/`. That happens weeks early. On exam morning nothing big has to
move.

**2. One trustee can't open it, three can.**
The release key is split into five shares, one per trustee, using Shamir's
secret sharing. Any three rebuild it. Any two get noise. That's real maths, not
"the server says yes" - see `combine()` in `crypto.py`, about 12 lines.

**3. The centre needs 32 bytes, not a megabyte.**
The code is centre id, seed, key and time: 32 bytes, 52 characters. It fits in
an SMS, and someone can read it out on a phone call. That's the answer to "a
fifth of the centres have no internet".

**4. A leak points at one centre.**
Every centre gets the same 90 questions in a different order. Content tells you
nothing, because it's identical everywhere. Order tells you everything, because
it isn't. `leak_check.py` rebuilds all 500 papers, checks which order the leak
follows, and prints a confidence number.

## What the judges will ask

**"What if the centre has no internet that morning?"**
It doesn't need it. The paper is on its disk, locked. It needs 52 characters,
over SMS or read out on a call. Everything after that runs offline.

**"Can one trustee open the paper alone?"**
No. One share is 16 random-looking bytes. You need three.

**"What stops a centre opening it the night before?"**
It has an encrypted file and no key. The key is in the code, and the code is
only issued after three trustees approve.

**"How do you know which centre leaked it?"**
Same 90 questions everywhere, different order at every centre. 500 centres,
500 orders. The leak follows one order.

**"What if they edited the paper before leaking it?"**
It still names the centre, and it tells you how many lines were changed. The
order of the rest is untouched, so the match still holds.

**"How sure are you?"**
The confidence is how well the order matches, plus how far ahead it is of the
next centre. A clean match against a centre 40 points behind it comes out around
85 to 90 percent.

**"Why not just watermark every paper?"**
You can, and we do - the order is the watermark. It costs nothing, it's
invisible when you read the paper, and it survives a photocopy.

## What's real and what's demo

Real: the 3-of-5 split, per-centre keys, the encryption, the order fingerprint,
the confidence scoring.

Demo-level, and easy to swap:

- The lock is a keystream plus an HMAC written from the standard library, so
  there's nothing to install. For production, replace `encrypt`/`decrypt` in
  `crypto.py` with AES-GCM and keep the rest.
- The trustees reply as numbers on the command line. In the real thing the
  WhatsApp bot collects the YES replies and calls `release.py`.
- The bank is 200 questions. Same code runs with 3,000.

Everything the demo writes goes into `data/`. Delete that folder and run
`demo.py` again for a fresh exam.
