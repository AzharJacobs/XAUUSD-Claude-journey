"""Step 3: runs the locked rules (docs/rules_v1.md) on month 3."""
import bisect
from datetime import datetime
import features as f


def why_skip(t):
    z = t["zone"]; w = []
    if t["setup"] == "FVG":
        if t["mom4h"] > 1.5: w.append(1)
    else:
        if z is None: raise SystemExit(f"no zone found for #{t['n_']}")
        if z["bars"] > 24: w.append(2)
        if z["age"] > 72: w.append(3)
        if t["ses"] != "NY": w.append(4)
    return w


def replay(t, tpm):
    d, e = t["d"], t["e"]; tp = e + d * abs(t["tp"] - e) * tpm
    for x in f.m5[bisect.bisect_left(f.mt, t["o"].replace(second=0)):]:
        h, l = (x[2], x[3]) if d > 0 else (x[2] + f.SPR, x[3] + f.SPR)
        if (l <= t["sl"]) if d > 0 else (h >= t["sl"]): return -1.0, x[0], "SL"
        if (h >= tp) if d > 0 else (l <= tp): return (tp - e) * d / t["risk"], x[0], "TP"
    return (x[4] + (0 if d > 0 else f.SPR) - e) * d / t["risk"], x[0], "OPEN"


def run(ts, rules, tpm):
    busy = {}; out = []
    for t in ts:
        if set(why_skip(t)) & rules or busy.get(t["setup"], datetime.min) > t["o"]: continue
        r, end, how = replay(t, tpm); busy[t["setup"]] = end; out.append((t, r, how))
    return out


def show(n, o):
    r = [x[1] for x in o]
    print(f"{n:28} {len(r):2} trades {sum(x > 0 for x in r):2} wins {sum(r):+6.2f}R  avg {sum(r) / max(1, len(r)):+.2f}")


if __name__ == "__main__":
    allt = [t for t in f.features() if t["n_"] != 35]
    for name, ts in (("MONTHS 1-2 (built on)", [t for t in allt if t["o"] < f.CUTOFF]), ("MONTH 3 (test)", [t for t in allt if t["o"] >= f.CUTOFF])):
        print("\n" + name, len(ts), "closed trades, real result", f"{sum(t['R'] for t in ts):+.2f}R")
        show("EA as it was", run(ts, set(), 1)); show("Rules v1 (all 5)", run(ts, {1, 2, 3, 4}, 1.5))
        show("Skip rules only, old TP", run(ts, {1, 2, 3, 4}, 1)); show("TP 1.5x only", run(ts, set(), 1.5))
        for k in (1, 2, 3, 4):
            g = [t for t in ts if k in why_skip(t)]
            print(f"  rule {k} skips {len(g):2}: {sum(t['R'] > 0 for t in g)} wins {sum(t['R'] for t in g):+.2f}R  #{[t['n_'] for t in g]}")
    v = {x[0]["n_"]: x for x in run(ts, {1, 2, 3, 4}, 1.5)}
    for t in ts:
        z = t["zone"]; n = v.get(t["n_"])
        print(f"#{t['n_']} {(t['o'] + f.b.SAST):%d %b %H:%M} {t['setup']} {t['dir']} {t['ses']} real {t['R']:+.2f} | " + (f"v1 {n[1]:+.2f} {n[2]}" if n else f"skipped, rules {why_skip(t) or 'slot busy'}")
              + f" | m4h {t['mom4h']:+.1f} mfe {t['mfe']:.2f} after {t['after']:.1f} tpAfter {t['tp_after_h']}" + (f" age {z['age']:.0f} bars {z['bars']}" if z else ""))
