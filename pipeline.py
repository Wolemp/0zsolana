# -*- coding: utf-8 -*-
"""$ZReaL top-100 holder fund-flow clustering. Public on-chain data only.
The RPC endpoint (and its key) is read at run time from the environment-side helper; nothing secret is written out.
Stages are cached under ./cache so the run can be resumed.
"""
import sys, os, json, time, csv, datetime, threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get("RPC_HELPER_DIR", "."))
import helius  # noqa: E402  your own module exposing rpc(method, params) for a Solana RPC with DAS (not included)

MINT = "GnFMf6JVRhAqPbA9r8yW16xycynKNkXfbaYbusLEpump"
DECIMALS = 6
CACHE = os.path.join(HERE, "cache")
OUT = os.path.join(HERE, "out")
os.makedirs(CACHE, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

SYSTEM = "11111111111111111111111111111111"
PLAIN_PROGRAMS = {
    SYSTEM,
    "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA",
    "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb",
    "ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL",
    "ComputeBudget111111111111111111111111111111",
    "MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr",
    "Memo1UhkJRfHyvLMcVucJwxXeuD728EqVDDwQDxFMNo",
}
# Known centralized-exchange / service hot wallets (label only says "CEX" where the exact venue is not certain).
CEX = {
    "9WzDXwBbmkg8ZTbNMqUxvQRAyrZzDsGYdLVL9zYtAWWM": "CEX hot wallet (Binance)",
    "5tzFkiKscXHK5ZXCGbXZxdw7gTjjD1mBwuoFbhUvuAi9": "CEX hot wallet (Binance)",
    "2ojv9BAiHUrvsm9gxDe7fJSzbNZSJcxZvf8dqmWGHG8S": "CEX hot wallet (Binance)",
    "AC5RDfQFmDS1deWZos921JfqscXdByf8BKHs5ACWjtW2": "CEX hot wallet (Bybit)",
    "9obNtb5GyUe4ikrMRRFc8Wn7tcMcKgWi2HX863mp1y2J": "CEX hot wallet",
    "ASTyfSima4LLAdDgoFGkgqoKowG1LZFDr9fAQrg7iaJZ": "CEX hot wallet (MEXC)",
    "AobVSwdW9BbpMdJvTqeCN4hPAmh4rHm7vwLnQ5ATSyrS": "CEX hot wallet",
    "H8sMJSCQxfKiFTCfDR3DUMLPwcRbM61LGFJ8N4dK3WjS": "CEX hot wallet (Coinbase)",
    "GJRs4FwHtemZ5ZE9x3FNvJ8TMwitKTh21yxdRPqn7npE": "CEX hot wallet (Coinbase)",
    "2AQdpHJ2JpcEgPiATUXjQxA8QmafFegfQwSLWSprPicm": "CEX hot wallet (Coinbase)",
    "u6PJ8DtQuPFnfmwHbGFULQ4u4EgjDiyYKjVEsynXq2w": "CEX hot wallet (Gate)",
    "5VCwKtCXgCJ6kit5FybXjvriW3xELsFDhYrPSqtJNmcD": "CEX hot wallet (OKX)",
    "FWznbcNXWQuHTawe9RxvQ2LdCENssh12dsznf4RiouN5": "CEX hot wallet (Kraken)",
    "BmFdpraQhkiDQE6SnfG5omcA1VwzqfXrwtNYBwWTymy6": "CEX hot wallet (KuCoin)",
    "A77HErqtfN1hLLpvZ9pCtu66FEtM8BveoaKbbMoZ4RiR": "CEX hot wallet (Bitget)",
    "88xTWZMeKfiTgbfEmPLdsUCQcZinwUfk25EBQZ21XMAZ": "CEX hot wallet (HTX)",
    "6FEVkH17P9y8Q9aCkDdPcMDjvj7SVxrTETaYEm8f51Jy": "CEX hot wallet (Crypto.com)",
    "G2YxRa6wt1qePMwfJzdXZG62ej4qaTC7YURzuh2Lwd3t": "instant-swap service",
    "AxiomRXZAq1Jgjj9pHmNqVP7Lhu67wLXZJZbaK87TTSk": "trading terminal routing",
    "1nc1nerator11111111111111111111111111111111": "burn address",
}
INFRA = set(getattr(helius, 'KNOWN', {})) - set(CEX)
MIN_SOL_LINK = 10_000_000      # 0.01 SOL: smaller plain transfers are treated as dust
MIN_FUND = 1_000_000           # 0.001 SOL: first-funder threshold
MOVE_SOL = 100_000             # 0.0001 SOL: 14-day "move" threshold for SOL balance change
HUB_SIGS_24H = 1000            # >=1000 signatures inside 24h => high-activity service, not used as a link
WORKERS = 14
_lock = threading.Lock()


def jload(name, default=None):
    p = os.path.join(CACHE, name)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return default


def jsave(name, obj):
    p = os.path.join(CACHE, name)
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(obj, f)
    os.replace(p + ".tmp", p)


def log(*a):
    print(datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%S"), *a, flush=True)


def rpc(method, params):
    return helius.rpc(method, params)


def pmap(fn, items, label=""):
    out = [None] * len(items)
    done = [0]

    def run(i):
        try:
            out[i] = fn(items[i])
        except Exception as e:  # keep going; the caller sees None
            out[i] = None
            with _lock:
                print("  fail", label, str(e)[:100].replace("api-key", "k"), flush=True)
        with _lock:
            done[0] += 1
            if done[0] % 500 == 0:
                log(f"  {label} {done[0]}/{len(items)}")

    with ThreadPoolExecutor(WORKERS) as ex:
        list(ex.map(run, range(len(items))))
    return out


# ---------------------------------------------------------------- stage 1: holders
def stage_holders():
    h = jload("holders.json")
    if h:
        return h
    accts, page = [], 1
    while True:
        res = rpc("getTokenAccounts", {"mint": MINT, "page": page, "limit": 1000,
                                       "options": {"showZeroBalance": False}})
        batch = (res or {}).get("token_accounts", [])
        accts.extend(batch)
        if len(batch) < 1000:
            break
        page += 1
    supply = int(rpc("getTokenSupply", [MINT])["value"]["amount"])
    by = defaultdict(lambda: {"amount": 0, "tas": []})
    for a in accts:
        by[a["owner"]]["amount"] += int(a.get("amount", 0))
        by[a["owner"]]["tas"].append(a["address"])
    owners = sorted(by, key=lambda o: -by[o]["amount"])
    h = {"taken_at": int(time.time()), "slot": rpc("getSlot", []), "supply": supply,
         "n_token_accounts": len(accts), "n_owners": len(owners),
         "owners": {o: by[o] for o in owners}, "order": owners}
    jsave("holders.json", h)
    return h


def account_infos(addrs):
    """address -> {owner program, lamports, executable} (None when the account does not exist)."""
    cache = jload("acct.json", {})
    need = [a for a in addrs if a not in cache]
    chunks = [need[i:i + 100] for i in range(0, len(need), 100)]

    def one(ch):
        r = rpc("getMultipleAccounts", [ch, {"encoding": "base64", "dataSlice": {"offset": 0, "length": 0}}])
        return r["value"]

    for ch, vals in zip(chunks, pmap(one, chunks, "acct")):
        if vals is None:
            continue
        for a, v in zip(ch, vals):
            cache[a] = None if v is None else {"owner": v["owner"], "lamports": v["lamports"],
                                                 "exec": v["executable"]}
    jsave("acct.json", cache)
    return cache


_P = 2 ** 255 - 19
_D = (-121665 * pow(121666, _P - 2, _P)) % _P
_B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def on_curve(addr):
    """True when the address is a valid ed25519 public key (a keypair wallet); False for program-derived addresses."""
    n = 0
    for ch in addr:
        n = n * 58 + _B58.index(ch)
    raw = n.to_bytes(32, "big")
    y = int.from_bytes(raw, "little") & ((1 << 255) - 1)
    if y >= _P:
        return False
    u, v = (y * y - 1) % _P, (_D * y * y + 1) % _P
    x2 = u * pow(v, _P - 2, _P) % _P
    if x2 == 0:
        return True
    return pow(x2, (_P - 1) // 2, _P) == 1


def is_wallet(info, addr=None):
    if addr is not None and (addr in INFRA or not on_curve(addr)):
        return False
    return info is None or (info["owner"] == SYSTEM and not info["exec"])


# ---------------------------------------------------------------- signatures / transactions
def sigs_all(addr, max_pages=15, until_time=None):
    out, before = [], None
    for _ in range(max_pages):
        opt = {"limit": 1000}
        if before:
            opt["before"] = before
        r = rpc("getSignaturesForAddress", [addr, opt]) or []
        out.extend(r)
        if len(r) < 1000:
            return out, False
        before = r[-1]["signature"]
        if until_time and (r[-1].get("blockTime") or 0) < until_time:
            return out, True
    return out, True


TX = {}
TXF = os.path.join(CACHE, "tx.jsonl")


def load_tx():
    if os.path.exists(TXF):
        with open(TXF, encoding="utf-8") as f:
            for line in f:
                try:
                    d = json.loads(line)
                    TX[d["sig"]] = d
                except Exception:
                    pass


def compact(sig, tx):
    if not tx:
        return {"sig": sig, "missing": True}
    meta = tx.get("meta") or {}
    msg = tx["transaction"]["message"]
    keys = [k["pubkey"] if isinstance(k, dict) else k for k in msg["accountKeys"]]
    signers = [k["pubkey"] for k in msg["accountKeys"] if isinstance(k, dict) and k.get("signer")]
    pre, post = meta.get("preBalances") or [], meta.get("postBalances") or []
    sold = {keys[i]: post[i] - pre[i] for i in range(min(len(keys), len(pre), len(post))) if post[i] != pre[i]}
    ta_owner, ta_mint = {}, {}
    zd, other = defaultdict(int), set()
    for side, sign in ((meta.get("preTokenBalances") or [], -1), (meta.get("postTokenBalances") or [], 1)):
        for b in side:
            idx = b.get("accountIndex")
            if idx is None or idx >= len(keys):
                continue
            ta_owner[keys[idx]] = b.get("owner")
            ta_mint[keys[idx]] = b.get("mint")
    acc = defaultdict(int)
    for side, sign in ((meta.get("preTokenBalances") or [], -1), (meta.get("postTokenBalances") or [], 1)):
        for b in side:
            acc[(b.get("owner"), b.get("mint"))] += sign * int(b["uiTokenAmount"]["amount"])
    for (o, m), d in acc.items():
        if d == 0 or not o:
            continue
        if m == MINT:
            zd[o] += d
        else:
            other.add(o)
    outer = msg.get("instructions") or []
    progs = {i.get("programId") for i in outer}
    plain = progs <= PLAIN_PROGRAMS
    solt, zt = [], []
    inner = [i for grp in (meta.get("innerInstructions") or []) for i in grp.get("instructions", [])]
    for lvl, ins_list in (("o", outer), ("i", inner)):
        for i in ins_list:
            p = i.get("parsed")
            if not isinstance(p, dict):
                continue
            info, typ = p.get("info") or {}, p.get("type")
            if i.get("program") == "system" and typ in ("transfer", "transferWithSeed") and lvl == "o":
                lam = int(info.get("lamports", 0))
                if lam >= MIN_FUND:
                    solt.append([info.get("source"), info.get("destination"), lam])
            elif i.get("program") == "spl-token" and typ in ("transfer", "transferChecked"):
                src, dst = info.get("source"), info.get("destination")
                if ta_mint.get(src) == MINT or ta_mint.get(dst) == MINT or info.get("mint") == MINT:
                    amt = int(info.get("amount") or (info.get("tokenAmount") or {}).get("amount") or 0)
                    zt.append([ta_owner.get(src), ta_owner.get(dst), amt])
    return {"sig": sig, "slot": tx.get("slot"), "t": tx.get("blockTime"), "err": bool(meta.get("err")),
            "fp": keys[0] if keys else None, "signers": signers, "plain": plain,
            "sol": sold, "z": dict(zd), "ot": sorted(other), "solt": solt, "zt": zt}


def fetch_txs(sigs, label):
    need = [s for s in dict.fromkeys(sigs) if s not in TX]
    log(f"fetch {label}: {len(need)} new of {len(sigs)}")
    fh = open(TXF, "a", encoding="utf-8")

    def one(sig):
        tx = rpc("getTransaction", [sig, {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 1}])
        d = compact(sig, tx)
        with _lock:
            TX[sig] = d
            fh.write(json.dumps(d) + "\n")
        return True

    pmap(one, need, label)
    fh.close()


# ---------------------------------------------------------------- stage 2: per-wallet history
def stage_histories(top, holders, now):
    hist = jload("hist.json", {})
    need = [w for w in top if w not in hist]

    def one(w):
        ws, capped = sigs_all(w, max_pages=15)
        tas = []
        for ta in holders["owners"][w]["tas"]:
            s, c = sigs_all(ta, max_pages=3)
            tas.extend(s)
        return {"n": len(ws), "capped": capped,
                "oldest": [x["signature"] for x in ws[-25:]],
                "newest": [x["signature"] for x in ws[:100]],
                "sig14": [[x["signature"], x.get("blockTime") or 0] for x in ws
                          if (x.get("blockTime") or 0) >= now - 14 * 86400 and not x.get("err")],
                "ta": [x["signature"] for x in tas if not x.get("err")],
                "ta14": [[x["signature"], x.get("blockTime") or 0] for x in tas
                         if (x.get("blockTime") or 0) >= now - 14 * 86400 and not x.get("err")],
                "first_time": (ws[-1].get("blockTime") if ws else None)}

    for w, r in zip(need, pmap(one, need, "hist")):
        if r:
            hist[w] = r
    jsave("hist.json", hist)
    return hist


def main():
    load_tx()
    holders = stage_holders()
    now = holders["taken_at"]
    supply = holders["supply"]
    order = holders["order"]
    log("holders", holders["n_owners"], "supply", supply / 10 ** DECIMALS)

    cand = order[:160]
    info = account_infos(cand)
    top, excluded = [], []
    for o in cand:
        if o in CEX:
            excluded.append([o, CEX[o], holders["owners"][o]["amount"]])
        elif not is_wallet(info.get(o), o):
            excluded.append([o, "program account or program-derived address (pool / curve / vault), not a keypair wallet",
                             holders["owners"][o]["amount"]])
        elif len(top) < 100:
            top.append(o)
        if len(top) == 100:
            break
    rank = {w: i + 1 for i, w in enumerate(top)}
    jsave("top.json", {"top": top, "excluded": excluded})
    log("top", len(top), "excluded", len(excluded))

    hist = stage_histories(top, holders, now)
    sigs = []
    for w in top:
        h = hist.get(w)
        if not h:
            continue
        ta = h["ta"]
        ta_pick = ta if len(ta) <= 300 else ta[:100] + ta[-200:]
        sigs += h["oldest"] + h["newest"] + ta_pick
    fetch_txs(sigs, "top100")

    # ------------------------------------------------------------ edges
    topset = set(top)
    edges = defaultdict(list)       # (a,b) sorted -> [(reason, sig, t)]
    funder = {}                     # wallet -> (funder, sig, t, lamports)
    buys = defaultdict(list)        # wallet -> [(slot, sig)]
    cp = set()

    def add(a, b, reason, sig, t):
        if not a or not b or a == b:
            return
        edges[tuple(sorted((a, b)))].append((reason, sig, t or 0))

    for w in top:
        h = hist.get(w)
        if not h:
            continue
        if not h["capped"]:
            olds = sorted((TX[s] for s in h["oldest"] if s in TX and not TX[s].get("missing")),
                          key=lambda d: (d["slot"] or 0))
            for d in olds:
                inc = [x for x in d["solt"] if x[1] == w and x[0] != w]
                if inc and not d["err"]:
                    funder[w] = (inc[0][0], d["sig"], d["t"], inc[0][2])
                    break
    seen = set()
    for w in top:
        h = hist.get(w) or {}
        for s in set(h.get("oldest", []) + h.get("newest", []) + h.get("ta", [])):
            d = TX.get(s)
            if not d or d.get("missing") or d["err"]:
                continue
            if d["z"].get(w, 0) > 0 and not d["plain"] and d["sol"].get(w, 0) < 0:
                buys[w].append((d["slot"], s, d["t"]))
            if s in seen:
                continue
            seen.add(s)
            if d["plain"]:
                for a, b, lam in d["solt"]:
                    if lam >= MIN_SOL_LINK and (a in topset or b in topset):
                        add(a, b, "sol_transfer", s, d["t"])
                        cp.update((a, b))
                for a, b, amt in d["zt"]:
                    if amt > 0 and a and b and (a in topset or b in topset):
                        add(a, b, "token_transfer", s, d["t"])
                        cp.update((a, b))
    for w, f in funder.items():
        add(w, f[0], "first_funder", f[1], f[2])
        cp.add(f[0])
    cp -= topset
    cp.discard(None)

    # same / adjacent slot buys between top-100 wallets
    slot_idx = defaultdict(list)
    for w, bl in buys.items():
        for slot, s, t in bl:
            slot_idx[slot].append((w, s, t))
    same, adj = defaultdict(list), defaultdict(list)
    for slot, lst in slot_idx.items():
        for dlt in (0, 1, 2):
            for w1, s1, t1 in lst:
                for w2, s2, t2 in slot_idx.get(slot + dlt, []):
                    if w1 == w2 or (dlt == 0 and w1 > w2):
                        continue
                    (same if dlt == 0 else adj)[tuple(sorted((w1, w2)))].append((s1, s2, t1))
    for (a, b), l in same.items():
        add(a, b, f"same_slot_buy(x{len(l)})", l[0][0], l[0][2])
        edges[(a, b)].append(("same_slot_buy_pair", l[0][1], l[0][2]))
    for (a, b), l in adj.items():
        if len(l) >= 2 and (a, b) not in same:
            add(a, b, f"adjacent_slot_buy(x{len(l)})", l[0][0], l[0][2])
            edges[(a, b)].append(("adjacent_slot_buy_pair", l[0][1], l[0][2]))

    # ------------------------------------------------------------ classify counterparties
    cp = sorted(cp)
    info = account_infos(cp)
    hubdeg = defaultdict(set)
    for (a, b) in edges:
        if a in topset and b not in topset:
            hubdeg[b].add(a)
        if b in topset and a not in topset:
            hubdeg[a].add(b)
    act = jload("act.json", {})

    def activity(a):
        r = rpc("getSignaturesForAddress", [a, {"limit": 1000}]) or []
        ok = [x for x in r if x.get("blockTime")]
        span = (ok[0]["blockTime"] - ok[-1]["blockTime"]) if len(ok) >= 2 else None
        return {"n": len(r), "span": span,
                "sig14": [[x["signature"], x["blockTime"]] for x in ok
                          if x["blockTime"] >= now - 14 * 86400 and not x.get("err")]}

    need = [a for a in cp if a not in act and a not in CEX and is_wallet(info.get(a), a)]
    for a, r in zip(need, pmap(activity, need, "activity")):
        if r:
            act[a] = r
    jsave("act.json", act)

    # behaviour probe: exchange-like wallets (most sampled tx are plain SOL sends to / receipts from distinct addresses)
    probe = jload("probe.json", {})

    def do_probe(a):
        r = rpc("getSignaturesForAddress", [a, {"limit": 1000}]) or []
        ok = [x for x in r if not x.get("err")]
        step = max(1, len(ok) // 80)
        return {"n": len(r), "pick": [x["signature"] for x in ok[::step]][:80]}

    need = [a for a in cp if a not in probe and a in act and act[a]["n"] >= 300]
    for a, r in zip(need, pmap(do_probe, need, "probe")):
        if r:
            probe[a] = r
    jsave("probe.json", probe)
    fetch_txs([s for a in cp for s in probe.get(a, {}).get("pick", [])], "probe")
    pstat = {}
    for a in cp:
        o = probe.get(a)
        if not o:
            continue
        n = outp = inp = sg = 0
        rec, snd = set(), set()
        for s in o["pick"]:
            d = TX.get(s)
            if not d or d.get("missing"):
                continue
            n += 1
            sg += a in d["signers"]
            if d["plain"]:
                outs = [y for x, y, lam in d["solt"] if x == a]
                ins = [x for x, y, lam in d["solt"] if y == a]
                if outs:
                    outp += 1
                    rec.update(outs)
                elif ins:
                    inp += 1
                    snd.update(ins)
        pstat[a] = {"sampled": n, "plain_out": outp, "recipients": len(rec), "plain_in": inp, "senders": len(snd),
                    "signed": sg}
    jsave("pstat.json", pstat)

    def cls(a):
        if a in CEX:
            return "cex"
        if not is_wallet(info.get(a), a):
            return "program"
        p = pstat.get(a)
        if p and p["sampled"] >= 30:
            if p["plain_out"] >= 0.3 * p["sampled"] and p["recipients"] >= 20 and p["recipients"] >= 0.7 * p["plain_out"]:
                return "exchange_like"
            if p["plain_in"] >= 0.3 * p["sampled"] and p["senders"] >= 20:
                return "exchange_like"
            if p["plain_out"] + p["plain_in"] >= 0.6 * p["sampled"] and p["recipients"] + p["senders"] >= 40:
                return "exchange_like"
        r = act.get(a)
        if (p and p["sampled"] >= 30 and p["signed"] >= 0.8 * p["sampled"] and r and r["n"] >= HUB_SIGS_24H
                and r["span"] is not None and r["span"] <= 86400):
            return "service"
        return "wallet"

    kind = {a: cls(a) for a in cp}
    log("counterparties", len(cp), {k: list(kind.values()).count(k) for k in set(kind.values())})

    # ------------------------------------------------------------ clusters
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    good = {}
    for (a, b), ev in edges.items():
        ka = "wallet" if a in topset else kind.get(a)
        kb = "wallet" if b in topset else kind.get(b)
        if ka != "wallet" or kb != "wallet":
            continue
        good[(a, b)] = ev
        parent[find(a)] = find(b)
    groups = defaultdict(list)
    for x in list(parent):
        groups[find(x)].append(x)
    clusters = [g for g in groups.values() if len(g) >= 2]
    clusters.sort(key=lambda g: (-sum(1 for x in g if x in topset),
                                 -sum(holders["owners"].get(x, {"amount": 0})["amount"] for x in g)))
    members = [x for g in clusters for x in g]
    info = account_infos(members)

    # ------------------------------------------------------------ 14-day activity for every listed wallet
    def ta_recent(a):
        out = []
        for ta in holders["owners"].get(a, {"tas": []})["tas"]:
            r = rpc("getSignaturesForAddress", [ta, {"limit": 200}]) or []
            out += [[x["signature"], x.get("blockTime") or 0] for x in r
                    if (x.get("blockTime") or 0) >= now - 14 * 86400 and not x.get("err")]
        return out

    ta14 = jload("ta14.json", {})
    need = [a for a in members if a not in topset and a not in ta14 and a in holders["owners"]]
    for a, r in zip(need, pmap(ta_recent, need, "ta14")):
        if r is not None:
            ta14[a] = r
    jsave("ta14.json", ta14)
    recent = {}
    for a in members:
        if a in topset:
            l = hist[a]["sig14"] + hist[a]["ta14"]
        else:
            l = (act.get(a) or {"sig14": []})["sig14"] + ta14.get(a, [])
        l = sorted({s: t for s, t in l}.items(), key=lambda x: -x[1])
        recent[a] = l
    fetch_txs([s for a in members for s, _ in recent[a][:60]], "recent14d")

    def moves(a):
        n, last = 0, 0
        for s, t in recent[a][:60]:
            d = TX.get(s)
            if not d or d.get("missing") or d["err"]:
                continue
            if abs(d["sol"].get(a, 0)) >= MOVE_SOL or d["z"].get(a, 0) != 0 or (a in d["signers"] and a in d["ot"]):
                n += 1
                last = max(last, d["t"] or 0)
        return n, last, len(recent[a])

    # ------------------------------------------------------------ rows
    def iso(t):
        return datetime.datetime.utcfromtimestamp(t).strftime("%Y-%m-%dT%H:%M:%SZ") if t else ""

    rows = []
    for cid, g in enumerate(clusters, 1):
        gs = set(g)
        ntop = sum(1 for x in g if x in topset)
        for a in g:
            lam = (info.get(a) or {"lamports": 0})["lamports"]
            tok = holders["owners"].get(a, {"amount": 0})["amount"]
            if lam < 1_000_000 and tok == 0:
                continue                      # no balance left
            reasons, evid = [], []
            for (x, y), ev in good.items():
                if a not in (x, y):
                    continue
                o = y if x == a else x
                if o not in gs:
                    continue
                kinds = sorted({r for r, _, _ in ev if not r.endswith("_pair")})
                for r in kinds:
                    if r == "first_funder":
                        r = "funded_by" if funder.get(a, ("",))[0] == o else "first_funder_of"
                    reasons.append(f"{r}:{o}")
                evid += [s for _, s, _ in sorted(ev, key=lambda e: e[2])[:2]]
            n, last, nsig = moves(a)
            f = funder.get(a)
            rows.append({
                "wallet": a, "cluster_id": cid, "cluster_wallets": len(g), "cluster_top100_holders": ntop,
                "top100_rank": rank.get(a, ""),
                "role": "top100_holder" if a in topset else "linked_wallet",
                "link_reason": " | ".join(reasons[:12]) + (f" | (+{len(reasons) - 12} more)" if len(reasons) > 12 else ""),
                "link_evidence_tx": " ".join(list(dict.fromkeys(evid))[:6]),
                "sol_balance": f"{lam / 1e9:.6f}", "token_balance": f"{tok / 10 ** DECIMALS:.6f}",
                "token_pct_supply": f"{100 * tok / supply:.4f}",
                "first_funder": f[0] if f else ("unknown (history too long)" if a in topset and hist[a]["capped"] else ""),
                "first_funder_label": (CEX.get(f[0]) or kind.get(f[0], "") if f else ""),
                "first_funding_tx": f[1] if f else "",
                "is_cex": "false",
                "active_14d": "true" if n > 0 else "false",
                "last_move_time": iso(last), "moves_14d": (f"{n}+" if nsig > 60 else str(n)),
            })
    rows.sort(key=lambda r: (r["active_14d"] != "true", r["cluster_id"], -float(r["token_balance"])))
    cols = list(rows[0].keys()) if rows else []
    for name, rr in (("linked_wallets.csv", rows), ("active_14d.csv", [r for r in rows if r["active_14d"] == "true"])):
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
            w.writeheader()
            w.writerows(rr)
    # top-100 table (every wallet, clustered or not) + excluded accounts
    in_cluster = {r["wallet"]: r["cluster_id"] for r in rows}
    with open(os.path.join(OUT, "top100_holders.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["rank", "wallet", "token_balance", "token_pct_supply", "cluster_id", "first_funder",
                    "first_funder_label", "tx_count_seen", "history_capped"])
        for a in top:
            tok = holders["owners"][a]["amount"]
            fu = funder.get(a)
            h = hist.get(a) or {"n": "", "capped": ""}
            w.writerow([rank[a], a, f"{tok / 10 ** DECIMALS:.6f}", f"{100 * tok / supply:.4f}", in_cluster.get(a, ""),
                        fu[0] if fu else "", (CEX.get(fu[0]) or kind.get(fu[0], "")) if fu else "", h["n"], h["capped"]])
    with open(os.path.join(OUT, "excluded_accounts.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["account", "reason", "token_balance", "token_pct_supply", "sample_tx", "plain_sol_sends", "distinct_recipients", "plain_sol_receipts", "distinct_senders"])
        for a, why, amt in excluded:
            w.writerow([a, why, f"{amt / 10 ** DECIMALS:.6f}", f"{100 * amt / supply:.4f}"])
        for a in cp:
            if kind[a] != "wallet":
                w.writerow([a, {"cex": CEX.get(a, "CEX"), "program": "program account or program-derived address",
                                "service": "high-frequency self-signing service wallet (>=1000 tx inside 24h), not used as a link",
                                "exchange_like": "exchange-like wallet by behaviour (plain SOL sends/receipts to many distinct counterparties in an 80-tx sample), not used as a link"}[kind[a]],
                            "", ""] + [pstat.get(a, {}).get(k, "") for k in ("sampled", "plain_out", "recipients", "plain_in", "senders")])
    listed_clusters = sorted({r["cluster_id"] for r in rows})
    summary = {
        "taken_at": iso(now), "slot": holders["slot"], "supply": supply / 10 ** DECIMALS,
        "holders_total": holders["n_owners"], "top100": len(top), "excluded_top": len(excluded),
        "clusters": len(listed_clusters),
        "clusters_with_2plus_top100": len({r["cluster_id"] for r in rows if r["cluster_top100_holders"] >= 2}),
        "wallets_listed": len(rows), "wallets_active_14d": sum(1 for r in rows if r["active_14d"] == "true"),
        "top100_in_clusters": sum(1 for r in rows if r["role"] == "top100_holder"),
        "listed_token_pct": round(sum(float(r["token_pct_supply"]) for r in rows), 4),
        "tx_parsed": len(TX), "first_funder_found": len(funder),
        "counterparty_kinds": {k: list(kind.values()).count(k) for k in set(kind.values())},
        "cluster_sizes": [[cid, sum(1 for r in rows if r["cluster_id"] == cid),
                           sum(1 for r in rows if r["cluster_id"] == cid and r["role"] == "top100_holder"),
                           round(sum(float(r["token_pct_supply"]) for r in rows if r["cluster_id"] == cid), 4)]
                          for cid in listed_clusters],
    }
    with open(os.path.join(OUT, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    log("DONE", json.dumps({k: v for k, v in summary.items() if k != "cluster_sizes"}))


if __name__ == "__main__":
    main()
