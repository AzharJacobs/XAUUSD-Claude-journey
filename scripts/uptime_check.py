"""Uses the EA's own logs (data/logs) to show when it was off and why signals were missed. Prints SAST."""
import csv, os
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import features as f, ea_replay as er
from idea_checks import outcome
L = os.path.join(f.b.ROOT, "data", "logs", "ZS13_LIVE_XAUUSDm_%s.csv"); G = "%Y.%m.%d %H:%M"; S = f.b.SAST; H = timedelta(hours=1)
R = lambda k: list(csv.DictReader(open(L % k, newline="", encoding="latin-1")))
P = lambda s: datetime.strptime(s, G)

if __name__ == "__main__":
    hb = defaultdict(list)
    for r in R("heartbeat"): hb[P(r["hour"])].append(r)
    first = min(hb); end = f.m5[-1][0]
    mk = sorted({x[0].replace(minute=0) for x in f.m5 if first <= x[0]}); off = [h for h in mk if h not in hb]
    print(f"market hours {len(mk)}, EA on {len(mk) - len(off)} ({100 * (len(mk) - len(off)) / len(mk):.0f}%), off {len(off)}; hours logged twice (two copies): {sum(len(v) > 1 for h, v in hb.items())}")
    g = []
    for h in off:
        k = mk.index(h)
        if g and mk.index(g[-1][1]) == k - 1: g[-1][1] = h
        else: g.append([h, h])
    for a, b in g:
        n = mk.index(b) - mk.index(a) + 1
        if n >= 2: print(f"  off {a + S:%a %d %b %H:%M} to {b + S + H:%a %d %b %H:%M}  {n} market hours")
    print("  off by SAST hour:", dict(sorted(Counter((h + S).hour for h in off).items())))
    dbl = sorted(h for h, v in hb.items() if len(v) > 1); d2 = []
    for h in dbl:
        if d2 and h - d2[-1][1] <= 3 * H: d2[-1][1] = h
        else: d2.append([h, h])
    print("two copies:", [f"{a + S:%d %b %H:%M}-{b + S:%d %b %H:%M}" for a, b in d2]); print("paused hours", Counter(v[0]["paused"] for v in hb.values()))
    sg = R("signals"); K = defaultdict(list)
    for s in sg: K[(P(s["time"]), s["setup"], 1 if s["dir"] == "BUY" else -1)].append(s["result"])
    A, T = er.matched(); tot = 0; n = 0; cnt = Counter()
    print("\nmissed signals")
    for s in A:
        if s["t"] < first or s["skip"] not in ("?",) and "weekly" not in s["skip"]: continue
        lg = K.get((s["t"], s["setup"], s["d"])); h = s["t"].replace(minute=0)
        o, _ = outcome(s); why = ("log says " + ",".join(sorted(set(lg)))) if lg else "EA OFF" if h not in hb or (h - H) not in hb and (h - H) in mk else "EA on, not in log"
        cnt[why] += 1
        if why == "EA OFF": tot += o or 0; n += 1
        print(f"  {s['t'] + S:%a %d %b %H:%M} {s['setup']:4} {'BUY' if s['d'] > 0 else 'SELL'} {o if o is None else round(o, 2)}  {why}")
    print(cnt, f"| EA OFF signals {n}, would have made {tot:+.1f}R")
    on = [s for s in A if s["t"] > first and s["t"].replace(minute=0) in hb]; ok = sum((s["t"], s["setup"], s["d"]) in K for s in on)
    print(f"rebuilt signals while EA on: {len(on)}, also in EA log: {ok}")
    mine = {(s["t"], s["setup"], s["d"]) for s in A}; ex = [k for k in K if k[0] <= end and k not in mine and any("EXPIRED" not in r for r in K[k])]; print("in log, not rebuilt:", len(ex), [(str(k[0]), k[1], K[k]) for k in ex[:8]])
    print("results in log", Counter(s["result"] for s in sg))
    seen = set(); print("\ntrades since 18 Dec 20:00")
    for t in R("trades"):
        if t["position_id"] in seen: continue
        seen.add(t["position_id"])
        if t["close_time"] >= "2026.12.18 18:00": print("  ", t["position_id"], t["sig_id"], t["open_time"], t["close_time"], t["setup"], t["dir"], t["fill"], t["sl"], t["tp"], t["exit"], t["exit_reason"], t["R"], t["profit_usd"], "restored" if t["restored"] == "1" else "")
    print("unique trades in log", len(seen), "rows", len(R("trades")), "last heartbeat", max(hb) + S)
