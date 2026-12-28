"""One rule from the blind read: does a FAST arrival at the level work better than a SLOW one? MAIN trades only.
speed = $ travelled towards the sweep's furthest point in the 30 minutes ending there / average 1H range of the 24h before.
FAST = speed at or above CUT. CUT = middle value of the 60 blind trades (already seen). Nothing is tuned on the unseen trades.
python3 arrival_test.py seen   -> only the 60 blind trades;  test -> the unseen Jan-Sep trades (or demo without GOLD_DATA)"""
import sys; sys.path.insert(0, "scripts"); MODE = (sys.argv + ["seen"])[1]; sys.argv = sys.argv[:1]
import bisect, statistics
from blind_make import pick, L, M, mt
CUT = 0.93  # middle value of the 60 blind trades, committed before the unseen trades were run
def speed(x):
    d = x["d"]; i = bisect.bisect_left(mt, x["t"]); b = range(max(6, i - 80), i); k = min(b, key=lambda j: M[j][3]) if d > 0 else max(b, key=lambda j: M[j][2])
    w = x["sl"] + d; near = [j for j in b if abs((M[j][3] if d > 0 else M[j][2]) - w) < .6]; k = near[-1] if near else k   # the wick the SL sits behind
    ext = M[k][3] if d > 0 else M[k][2]; go = (M[k - 5][1] - ext) * d
    q = M[max(0, k - 288):k]; rg = [max(c[2] for c in q[a:a + 12]) - min(c[3] for c in q[a:a + 12]) for a in range(0, len(q) - 11, 12)]
    return go / (sum(rg) / len(rg)), bool(near)
def line(nm, v): print(f"{nm:26s}{len(v):4d} trades {100 * sum(r > 0 for r in v) / max(1, len(v)):3.0f}% won {sum(v):+6.1f}R  {sum(v) / max(1, len(v)):+.2f}R each")
if __name__ == "__main__":
    key = lambda x: (x["t"], x["su"], x["d"])
    if MODE == "seen":
        s = [x for x in pick() if x["su"] == "MAIN"]; v = [speed(x) for x in s]; c = statistics.median(a for a, _ in v); print("MAIN", len(s), "wick found", sum(b for _, b in v), "median", round(c, 2))
        line("fast", [L.sim(x)[0] for x, (a, _) in zip(s, v) if a >= c]); line("slow", [L.sim(x)[0] for x, (a, _) in zip(s, v) if a < c])
    else:
        seen = set() if L.real else {key(x) for x in pick()}; o = [q for q in L.play() if q[0]["su"] == "MAIN" and key(q[0]) not in seen]
        for nm, a, b in ([("demo", 1, 12)] if L.real else [("unseen Jan-Sep", 1, 9), ("Jan-May", 1, 5), ("Jun-Sep", 6, 9)]):
            p = [q for q in o if a <= q[0]["t"].month <= b]; line(nm + " all", [q[2] for q in p]); line(nm + " FAST", [q[2] for q in p if speed(q[0])[0] >= CUT]); line(nm + " SLOW", [q[2] for q in p if speed(q[0])[0] < CUT])
        L.A("EA now", L.play()); L.A("skip slow MAIN", L.play(ok=lambda x: x["su"] != "MAIN" or speed(x)[0] >= CUT))
