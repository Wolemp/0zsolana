"""Offline consistency checks. --rpc rechecks key evidence on Solana mainnet."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal as D
import json
import os
from pathlib import Path
import time
import urllib.request

HERE = Path(__file__).resolve().parent
MINT = "GnFMf6JVRhAqPbA9r8yW16xycynKNkXfbaYbusLEpump"


def read(stem):
    with (HERE / (stem + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def verify():
    changes = read("balances")
    by_address = defaultdict(list)
    for r in changes:
        by_address[r["address"]].append(r)
    assert len({(r["signature"], r["address"]) for r in changes}) == len(changes)
    for a in read("coverage"):
        rows = by_address[a["address"]]
        assert len(rows) == int(a["transactions"])
        assert sum(int(r["signed"]) for r in rows) == int(a["signed"])
        for token in ("sol", "usdc", "usdt", "zreal"):
            values = [D(r[token + "_delta"]) for r in rows]
            assert sum(v for v in values if v > 0) == D(a[token + "_up"])
            assert -sum(v for v in values if v < 0) == D(a[token + "_down"])
    ata = read("zreal_events")
    for r in read("zreal_ata"):
        if r["scope"] == "checked":
            rows = [v for v in ata if v["ata"] == r["ata"]]
            assert len(rows) == int(r["references"])
            assert sum(D(v["zreal_delta"]) for v in rows) == D(r["net_zreal"])
    for prefix, delta in [("53q5wUj", "-2.083463529"), ("7PwmbVP", "6.146303231")]:
        rows = next(v for k, v in by_address.items() if k.startswith(prefix))
        assert sum(D(r["sol_delta"]) for r in rows) == D(delta)
        assert not any(D(r["zreal_delta"]) for r in rows)
    for r in read("icons"):
        if r["sha256"]:
            assert min(int(r[k]) for k in ("ref_hash", "teaser_hash")) > 10
            assert min(D(r[k]) for k in ("ref_rgb", "teaser_rgb")) > 12
    print("OK", sum(bool(v) for v in by_address.values()), "active addresses,", len(set(r["signature"] for r in changes)), "transactions")


def replay():
    key = os.environ.get("HELIUS_API_KEY")
    endpoint = "https://mainnet.helius-rpc.com/?api-key=" + key if key else "https://api.mainnet-beta.solana.com"
    evidence = read("evidence")
    balances = read("balances")
    for r in evidence:
        payload = dict(jsonrpc="2.0", id=1, method="getTransaction",
                       params=[r["signature"], dict(encoding="jsonParsed", commitment="finalized",
                                                     maxSupportedTransactionVersion=1)])
        request = urllib.request.Request(endpoint, data=json.dumps(payload).encode(),
                                         headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                t = json.load(response)["result"]
        except Exception:
            raise SystemExit("RPC request failed for " + r["signature"]) from None
        assert t and not t["meta"]["err"] and t["slot"] == int(r["slot"])
        assert t["transaction"]["signatures"][0] == r["signature"]
        keys = t["transaction"]["message"]["accountKeys"]
        assert [k["pubkey"] for k in keys if k["signer"]] == r["signers"].split(",")
        assert t["meta"]["fee"] == int(r["fee_lamports"])
        for row in balances:
            if row["signature"] != r["signature"]:
                continue
            a = row["address"]
            sol = sum(y-x for k, x, y in zip(keys, t["meta"]["preBalances"], t["meta"]["postBalances"])
                      if k["pubkey"] == a)
            assert D(row["sol_delta"]) * 10**9 == sol
            for token, field in [(MINT, "zreal"), ("EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v", "usdc"),
                                 ("Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB", "usdt")]:
                amount = sum(sign * int(x["uiTokenAmount"]["amount"])
                             for prefix, sign in (("pre", -1), ("post", 1))
                             for x in t["meta"][prefix + "TokenBalances"]
                             if x["mint"] == token and x.get("owner") == a)
                assert D(row[field + "_delta"]) * 10**6 == amount
        time.sleep(.4)
    print("RPC OK", len(evidence))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rpc", action="store_true")
    opts = parser.parse_args()
    verify()
    if opts.rpc:
        replay()
