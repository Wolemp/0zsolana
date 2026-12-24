"""Extract Pump CreateEvent keys from a successful jsonParsed transaction."""
import base64
import re
import sys
import json

PUMP = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"
TAG = bytes([27, 114, 169, 77, 222, 235, 99, 118])


def address(raw):
    alph = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    n = int.from_bytes(raw, "big")
    out = ""
    while n:
        n, d = divmod(n, 58)
        out = alph[d] + out
    return "1" * (len(raw) - len(raw.lstrip(b"\0"))) + out


def decode(tx):
    if tx["meta"]["err"] is not None:
        return []
    stack, rows = [], []
    for line in tx["meta"].get("logMessages") or []:
        call = re.fullmatch(r"Program (\w+) invoke \[(\d+)\]", line)
        if call:
            depth = int(call[2])
            stack = stack[:depth - 1] + [call[1]]
            continue
        if re.match(r"Program \w+ (?:success|failed:)", line):
            if stack:
                stack.pop()
            continue
        if not stack or stack[-1] != PUMP or not line.startswith("Program data: "):
            continue
        raw = base64.b64decode(line[14:], validate=True)
        if raw[:8] != TAG:
            continue
        i = 8
        for _ in range(3):
            i += 4 + int.from_bytes(raw[i:i+4], "little")
        if i + 128 > len(raw):
            continue
        keys = [address(raw[j:j+32]) for j in range(i, i+128, 32)]
        rows.append(dict(zip(["mint", "bonding_curve", "user", "creator"], keys)))
    return rows


if __name__ == "__main__":
    data = json.load(sys.stdin)
    print(json.dumps(decode(data.get("result", data)), indent=2))
