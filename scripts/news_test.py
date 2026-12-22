"""US jobs, inflation (CPI) and Fed days: no new trades from 2h before to 30 min after, and close open trades 5 min before. Rule fixed before the first run.
Dates: bls.gov release schedule, federalreserve.gov calendar."""
import bisect
from datetime import datetime as D, timedelta as TD
from zoneinfo import ZoneInfo
import features as f, management_check as m, wait_turn as w
J = "0109 0211 0306 0403 0508 0605 0702 0807 0904 1002 1106 1204"; C = "0113 0213 0311 0410 0512 0610 0714 0812 0911 1014 1110 1210"; FED = "0128 0318 0429 0617 0729 0916 1028 1209"
utc = lambda s, h, q: D(2026, int(s[:2]), int(s[2:]), h, q, tzinfo=ZoneInfo("America/New_York")).astimezone(ZoneInfo("UTC")).replace(tzinfo=None)
N = sorted([utc(s, 8, 30) for s in (J + " " + C).split()] + [utc(s, 14, 0) for s in FED.split()])
blocked = lambda t: any(n - TD(hours=2) <= t < n + TD(minutes=30) for n in N)
def play(X, real, block, close):
    busy = {}; out = []; hit = []
    for x in X:
        if not real and x["t"] < busy.get(x["su"], D.min): continue
        r, end = m.run(x["t"], x["d"], x["e"], x["sl"], x["tp"])[:2]; tag = None; o = r
        if block and blocked(x["t"]): hit.append((x["n"] or x["t"] + f.b.SAST, "skipped", o, 0)); continue
        nx = next((n for n in N if x["t"] < n <= end + TD(minutes=5)), None)
        if close and nx:
            y = f.m5[bisect.bisect_left(f.mt, nx - TD(minutes=5)) - 1]; px = y[4] + (f.SPR if x["d"] < 0 else 0)
            r = (px - x["e"]) * x["d"] / abs(x["e"] - x["sl"]); end = nx; hit.append((x["n"] or x["t"] + f.b.SAST, "closed", o, r))
        busy[x["su"]] = end + TD(minutes=5); out.append((x, x, r, end))
    return out, hit
if __name__ == "__main__":
    X, real = w.sig()
    for n, b, c in (("now", 0, 0), ("no new trades", 1, 0), ("no new + close", 1, 1)):
        o, h = play(X, real, b, c); w.line(n, o)
        if h: print("     touched", len(h), f"R before {sum(q[2] for q in h):+.1f} after {sum(q[3] for q in h):+.1f}", [(q[0], q[1], round(q[2], 1), round(q[3], 1)) for q in h] if real else "")
