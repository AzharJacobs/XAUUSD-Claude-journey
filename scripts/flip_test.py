"""Azhar's 30 Dec sell: an old 1H low breaks, price comes back up to it, sell (mirror for highs). Rules fixed before the first run.
Level = 1H swing (2 candles each side), up to 10 days old, that pushed price at least 1.5x the usual 1H range away. Broken = first 1H close $3+ past it.
Retest within 48h of the break. Zone = the swing candle's wick (level to body).
A: limit at the level, SL $1 past the zone (3 to 25 wide). B: 5M touches the level then closes back, SL $1 past the furthest point.
Target 1 = 2R. Target 2 = the furthest price reached since the break. One trade at a time. SL counted first."""
import bisect
from datetime import timedelta as TD
import features as f, ea_replay as er
H, ht, M, mt, S = er.h1, er.ht, f.m5, f.mt, f.SPR; h = TD(hours=1)
def run(i, d, e, sl, tp, fill):
    r = abs(e - sl)
    for j in range(i, len(M)):
        y = M[j]; hi, lo = (y[2], y[3]) if d > 0 else (y[2] + S, y[3] + S)
        if (lo <= sl) if d > 0 else (hi >= sl): return -1.0, y[0]
        if fill and j == i: continue
        if (hi >= tp) if d > 0 else (lo <= tp): return abs(tp - e) / r, y[0]
    return ((M[-1][4] - e) * d) / r, M[-1][0]
def sigs(kind):
    out = []
    for i in range(24, len(H) - 3):
        for d in (-1, 1):   # -1: broken low, sell. 1: broken high, buy
            lv = H[i][3] if d < 0 else H[i][2]
            if any((H[i + k][3] < lv) if d < 0 else (H[i + k][2] > lv) for k in (-2, -1, 1, 2)): continue
            atr = sum(H[i - k][2] - H[i - k][3] for k in range(24)) / 24
            dep = max((H[i + k][2] - lv) if d < 0 else (lv - H[i + k][3]) for k in range(1, 7) if i + k < len(H))
            if dep < 1.5 * atr: continue
            b = next((j for j in range(i + 3, len(H)) if (H[j][4] - lv) * d >= 3 or ht[j] - ht[i] > TD(days=10)), None)
            if b is None or ht[b] - ht[i] > TD(days=10): continue
            t0 = ht[b] + h; k = bisect.bisect_left(mt, t0); end = t0 + TD(hours=48); ex = H[b][3] if d < 0 else H[b][2]; wick = None
            body = min(H[i][1], H[i][4]) if d < 0 else max(H[i][1], H[i][4])
            while k < len(M) and mt[k] < end:
                y = M[k]; touch = (y[2] >= lv) if d < 0 else (y[3] + S <= lv)
                if wick is None and not touch: ex = min(ex, y[3]) if d < 0 else max(ex, y[2]); k += 1; continue
                if kind == "A":
                    sl = body - d; q = abs(lv - sl)
                    if 3 <= q <= 25: out.append((mt[k], k, d, lv, sl, ex, True))
                    break
                wick = y[2] if wick is None and d < 0 else y[3] if wick is None else max(wick, y[2]) if d < 0 else min(wick, y[3])
                if (y[4] - lv) * d > 0:
                    e = y[4] + (S if d > 0 else 0); sl = wick - d; q = abs(e - sl)
                    if 3 <= q <= 25 and k + 1 < len(M): out.append((mt[k + 1], k + 1, d, e, sl, ex, False))
                    break
                k += 1
    return sorted(out)
for kind in "AB":
    s = sigs(kind)
    for tn in ("2R", "last low/high"):
        busy = None; g = []
        for t, k, d, e, sl, ex, fill in s:
            if busy and t <= busy: continue
            tp = e + 2 * d * abs(e - sl) if tn == "2R" else ex
            if (tp - e) * d < abs(e - sl): continue   # target must be at least 1R
            r, end = run(k, d, e, sl, tp, fill); busy = end; g.append((t, r))
        c = p = dd = 0
        for _, r in g: c += r; p = max(p, c); dd = max(dd, p - c)
        n = len(g); mid = g[n // 2][0] if g else None
        print(f"{kind} target {tn:14s}{n:4d} trades {100 * sum(r > 0 for _, r in g) / max(1, n):3.0f}% {c:+6.1f}R drop {dd:4.1f} | halves {sum(r for t, r in g if t < mid):+.1f} {sum(r for t, r in g if t >= mid):+.1f}")
