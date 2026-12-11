"""Three of the five trustees say yes, and the board issues one short code.

Run:  python release.py --centre 214 --yes 1 3 4

Those numbers are the trustees who replied YES on WhatsApp. Two of them is not
enough, and the script will say so.

The code is everything the centre needs. It is 32 bytes - 52 characters - so it
can go over SMS, or be read out on a phone call.
"""

import argparse
import hashlib
import hmac
import json
import os
import time

import crypto


def load_share(number):
    blob = open(f"data/trustees/trustee-{number}.share", "rb").read()
    return (blob[0], blob[1:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--centre", type=int, required=True)
    ap.add_argument("--yes", type=int, nargs="+", default=[])
    args = ap.parse_args()

    if len(args.yes) < 3:
        print(f"{len(args.yes)} trustee(s) said yes. Three are needed.")
        print("Nothing released. The paper stays locked.")
        return

    state = json.load(open("data/centres.json"))
    centre = next(c for c in state["centres"] if c["id"] == args.centre)

    release_key = crypto.combine([load_share(n) for n in args.yes[:3]])
    key = crypto.derive(release_key, f"centre-{args.centre}")

    payload = (args.centre.to_bytes(2, "big")
               + centre["seed"].to_bytes(4, "big")
               + key
               + int(time.time()).to_bytes(4, "big"))
    payload += hmac.new(key, payload, hashlib.sha256).digest()[:6]

    code = crypto.to_text(payload)
    shown = " ".join(code[i:i + 4] for i in range(0, len(code), 4))

    # a sanity check on the board's side: this key really does open that file
    blob = open(f"data/dist/centre-{args.centre:03d}.paper.enc", "rb").read()
    opens = len(crypto.decrypt(key, blob)) > 0

    print(f"Trustees yes  : {', '.join(str(n) for n in args.yes[:3])}")
    print(f"Release key   : rebuilt from 3 shares")
    print(f"Centre key    : {key.hex()}")
    print(f"Code          : {shown}")
    print(f"Size          : {len(payload)} bytes, {len(code)} characters")
    print(f"Opens the file: {'yes' if opens else 'NO'}")

    os.makedirs("data/release", exist_ok=True)
    with open(f"data/release/centre-{args.centre:03d}.code.txt", "w") as f:
        f.write(code + "\n")


if __name__ == "__main__":
    main()
