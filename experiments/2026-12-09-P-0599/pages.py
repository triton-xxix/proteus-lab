"""Mayhem wallet: distinct mints per wallet-minute across five signature pages.

    python3 /Users/triton/PROTEUS/experiments/2026-12-09-P-0599/pages.py

P-0491 sampled 60 transactions from one page of 1,000 wallet signatures (about a minute) and saw 20
mints. Here: five pages of 1,000 (paged with `before`), 12 transactions sampled evenly from each,
the mints the wallet holds a token balance in. Keyless public RPC, read only, standard library,
P-0491's rpc() unchanged.

Called before the run (9 Dec 2026): five pages span 4 to 6 minutes; 12 to 18 distinct mints a page;
35 to 50 distinct across all five, so 7 to 11 new mints a wallet-minute, a birth-rate floor of 420 to
660 an hour against P-0491's 200 floor and 465 estimate.
"""
import json, sys, time
from pathlib import Path

sys.path.insert(0, "/Users/triton/PROTEUS/experiments/2026-11-19-P-0491")
import alive  # noqa: E402

HERE = Path(__file__).resolve().parent
PER_PAGE = 12
USDC = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"


def main():
    if alive.HALT.exists():
        print("HALT")
        return 1
    t0 = time.time()
    pages, before = [], None
    for i in range(5):
        opts = {"limit": 1000}
        if before:
            opts["before"] = before
        r = alive.rpc("getSignaturesForAddress", [alive.WALLET, opts])
        if "result" not in r or not r["result"]:
            print("page", i + 1, "refused:", r)
            break
        sigs = r["result"]
        before = sigs[-1]["signature"]
        pages.append(sigs)
        time.sleep(0.8)
    out_pages, all_mints, first_seen = [], {}, {}
    for i, sigs in enumerate(pages):
        times = [s["blockTime"] for s in sigs if s.get("blockTime")]
        step = max(1, len(sigs) // PER_PAGE)
        picks = [s for s in sigs[::step] if s.get("err") is None][:PER_PAGE]
        mints, fetched, refused = set(), 0, 0
        for s in picks:
            t = alive.rpc("getTransaction", [s["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}], tries=3)
            res = t.get("result")
            if not res:
                refused += 1
                time.sleep(0.5)
                continue
            fetched += 1
            meta = res.get("meta") or {}
            for b in (meta.get("postTokenBalances") or []) + (meta.get("preTokenBalances") or []):
                if b.get("owner") == alive.WALLET and b["mint"] != USDC:
                    mints.add(b["mint"])
            time.sleep(0.45)
        new_here = [m for m in mints if m not in all_mints]
        for m in mints:
            all_mints[m] = all_mints.get(m, 0) + 1
            first_seen.setdefault(m, i + 1)
        row = {"page": i + 1, "newest": max(times), "oldest": min(times), "span_s": max(times) - min(times),
               "failed_of_1000": sum(1 for s in sigs if s.get("err") is not None),
               "sampled": len(picks), "fetched": fetched, "refused": refused,
               "distinct_mints": len(mints), "not_in_newer_pages": len(new_here)}
        out_pages.append(row)
        print(json.dumps(row), flush=True)
    if not out_pages:
        return 1
    span = out_pages[0]["newest"] - out_pages[-1]["oldest"]
    summary = {"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t0)), "pages": len(out_pages),
               "span_s": span, "span_min": round(span / 60, 2),
               "tx_per_s": round(sum(len(p) for p in pages) / span, 2) if span else None,
               "fetched": sum(p["fetched"] for p in out_pages), "refused": sum(p["refused"] for p in out_pages),
               "distinct_mints_all_pages": len(all_mints),
               "mean_distinct_per_page": round(sum(p["distinct_mints"] for p in out_pages) / len(out_pages), 1),
               "mints_seen_in_2_or_more_pages": sum(1 for v in all_mints.values() if v >= 2),
               "distinct_mints_per_wallet_minute": round(len(all_mints) / (span / 60), 2) if span else None,
               "floor_births_per_hour_if_each_is_new": round(len(all_mints) / (span / 3600), 0) if span else None}
    (HERE / "results.json").write_text(json.dumps({"summary": summary, "pages": out_pages, "mints": all_mints}, indent=1))
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
