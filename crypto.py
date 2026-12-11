"""The two bits of cryptography, written out in full so nothing is hidden.

1. A keystream cipher: encrypt = plaintext XOR keystream, plus a tag so a wrong
   key or a changed file is caught.
2. Shamir's secret sharing: split a key into 5 pieces, any 3 rebuild it.

For a real deployment you would swap the cipher for AES-GCM from the
`cryptography` package and keep everything else exactly the same.
"""

import hashlib
import hmac
import os


# --------------------------------------------------------------- the cipher
# The keystream is HMAC-SHA256 in counter mode: same key and nonce, same stream.

def _keystream(key, nonce, length):
    out = b""
    counter = 0
    while len(out) < length:
        out += hmac.new(key, nonce + counter.to_bytes(4, "big"), hashlib.sha256).digest()
        counter += 1
    return out[:length]


def encrypt(key, data):
    nonce = os.urandom(16)
    body = bytes(a ^ b for a, b in zip(data, _keystream(key, nonce, len(data))))
    tag = hmac.new(key, b"tag" + nonce + body, hashlib.sha256).digest()[:16]
    return nonce + tag + body


def decrypt(key, blob):
    nonce, tag, body = blob[:16], blob[16:32], blob[32:]
    want = hmac.new(key, b"tag" + nonce + body, hashlib.sha256).digest()[:16]
    if not hmac.compare_digest(tag, want):
        raise ValueError("this key does not open this file")
    return bytes(a ^ b for a, b in zip(body, _keystream(key, nonce, len(body))))


def derive(key, label):
    """A separate key for each centre, so one centre's key opens one file only."""
    return hmac.new(key, label.encode(), hashlib.sha256).digest()[:16]


# ------------------------------------------------- Shamir secret sharing
# Arithmetic in GF(256), one byte at a time, using the AES polynomial 0x11b.

def _mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        if a & 0x100:
            a ^= 0x11b
        b >>= 1
    return out


def _div(a, b):
    for x in range(1, 256):
        if _mul(b, x) == a:
            return x
    raise ZeroDivisionError


def split(secret, shares=5, need=3):
    """Return `shares` pieces. Any `need` of them rebuild the secret, fewer cannot."""
    # one random line per byte of the secret, with that secret byte as the constant term
    lines = [[byte] + [os.urandom(1)[0] for _ in range(need - 1)] for byte in secret]

    pieces = []
    for x in range(1, shares + 1):
        piece = bytearray()
        for coeffs in lines:
            value = 0
            for c in reversed(coeffs):
                value = _mul(value, x) ^ c
            piece.append(value)
        pieces.append((x, bytes(piece)))
    return pieces


def combine(pieces):
    """Rebuild the secret from any `need` pieces by interpolating back to zero."""
    size = len(pieces[0][1])
    secret = bytearray(size)
    for i in range(size):
        total = 0
        for xj, piece in pieces:
            num, den = 1, 1
            for xm, _ in pieces:
                if xm != xj:
                    num = _mul(num, xm)
                    den = _mul(den, xm ^ xj)
            total ^= _mul(piece[i], _div(num, den))
        secret[i] = total
    return bytes(secret)


# ------------------------------------- reading a code out over a phone call
# Crockford base32: no I, L, O or U, so nothing looks like a 1 or a 0 out loud.

ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def to_text(data):
    bits = "".join(f"{byte:08b}" for byte in data)
    bits += "0" * (-len(bits) % 5)
    return "".join(ALPHABET[int(bits[i:i + 5], 2)] for i in range(0, len(bits), 5))


def from_text(text):
    clean = "".join(text.split()).upper().replace("-", "")
    clean = clean.replace("O", "0").replace("I", "1").replace("L", "1")
    bits = "".join(f"{ALPHABET.index(ch):05b}" for ch in clean)
    usable = len(bits) - len(bits) % 8
    return bytes(int(bits[i:i + 8], 2) for i in range(0, usable, 8))
