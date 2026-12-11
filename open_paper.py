"""The centre side. No internet, no board, no WhatsApp.

The centre already has its encrypted paper on disk. It types the code it got
over SMS or read out on the phone, and the paper opens.

Run:  python open_paper.py --centre 214 --code "ABCD EFGH ..."
   or python open_paper.py --centre 214 --code-file data/release/centre-214.code.txt
"""

import argparse
import hashlib
import hmac
import time

import crypto


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--centre", type=int, required=True)
    ap.add_argument("--code")
    ap.add_argument("--code-file")
    ap.add_argument("--show", type=int, default=10, help="how many questions to print")
    ap.add_argument("--out", help="write the whole paper to this file")
    args = ap.parse_args()

    code = args.code or open(args.code_file).read()
    raw = crypto.from_text(code)

    centre = int.from_bytes(raw[0:2], "big")
    seed = int.from_bytes(raw[2:6], "big")
    key = raw[6:22]
    issued = int.from_bytes(raw[22:26], "big")
    check = raw[26:32]

    if centre != args.centre:
        print(f"This code is for centre {centre}, not centre {args.centre}.")
        return

    want = hmac.new(key, raw[0:26], hashlib.sha256).digest()[:6]
    if not hmac.compare_digest(check, want):
        print("That code was typed wrong or was changed on the way. Ask for it again.")
        return

    blob = open(f"data/dist/centre-{centre:03d}.paper.enc", "rb").read()
    try:
        text = crypto.decrypt(key, blob).decode()
    except ValueError:
        print("The key in this code does not open this centre's file.")
        return

    print(f"Centre {centre} unlocked. Code issued {time.strftime('%d %b %Y %H:%M', time.localtime(issued))}.")
    print(f"Seed {seed}. Paper rebuilt from the file already on this machine.\n")

    lines = text.splitlines()
    for line in lines[:2 + args.show]:
        print(line)
    if len(lines) > 2 + args.show:
        print(f"... {len(lines) - 2 - args.show} more lines")

    if args.out:
        with open(args.out, "w") as f:
            f.write(text)


if __name__ == "__main__":
    main()
