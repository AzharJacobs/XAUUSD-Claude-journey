"""How gold turns. Every time price makes a 12h high/low and pulls back 0.75 of a usual 1H candle (A), it either
TURNS (goes 2.5A from the extreme) or CONTINUES (breaks the extreme). Features use only what was known at the pullback.
With no information about 30% would turn (0.75 of 2.5)."""
import bisect
from datetime import timedelta as TD
import features as f, ea_replay as er
H, ht, M, mt = er.h1, er.ht, f.m5, f.mt; Z = TD(hours=2)
SW = [(ht[i + 2] + TD(hours=1), ht[i], v, s) for i in range(2, len(H) - 2) for v, s in ((H[i][2], 1), (H[i][3], -1))
      if all((H[i][2] > H[i + k][2]) if s > 0 else (H[i][3] < H[i + k][3]) for k in (-2, -1, 1, 2))]
def cands():
    out = []
    for xi in range(12 * 30, len(M) - 1):
        for s in (1, -1):   # 1: top, -1: bottom. The extreme must be a 12h extreme when it is made
            X = M[xi][2] if s > 0 else M[xi][3]; w = M[xi - 144:xi]
            if (max(y[2] for y in w) >= X) if s > 0 else (min(y[3] for y in w) <= X): continue
            k = bisect.bisect_right(ht, M[xi][0]) - 1
            if k < 30: continue
            A = sum(H[j][2] - H[j][3] for j in range(k - 24, k)) / 24
            i = next((j for j in range(xi, min(len(M), xi + 288)) if (X - M[j][4]) * s >= .75 * A or (j > xi and ((M[j][2] >= X) if s > 0 else (M[j][3] <= X)))), None)
            if i is None or (X - M[i][4]) * s < .75 * A or (i > xi and ((M[i][2] >= X) if s > 0 else (M[i][3] <= X))): continue
            c = M[i]; res = None; pull = (X - c[4]) * s / A
            for y in M[i + 1:i + 1 + 288 * 4]:
                if (y[2] >= X) if s > 0 else (y[3] <= X): res = 0; break
                if (X - (y[3] if s > 0 else y[2])) * s >= 2.5 * A: res = 1; break
            if res is None: continue
            t = M[xi][0]; T = c[0] + TD(minutes=5)
            lv = [(v, q, a) for r, a, v, q in SW if r <= t - TD(hours=6) and t - a <= TD(days=10) and abs(v - X) <= .35 * A]
            p = M[max(0, xi - 288):xi + 1]; o = min(p, key=lambda y: y[3]) if s > 0 else max(p, key=lambda y: y[2]); leg = (X - (o[3] if s > 0 else o[2])) * s / A
            prev = [(v) for r, a, v, q in SW if q == s and r <= t and t - a <= TD(days=5)]
            sweep = any(0 < (X - v) * s <= .6 * A and (v - c[4]) * s > 0 for v in prev)
            e = M[max(0, xi - 72):xi - 5]; second = any(abs((y[2] if s > 0 else y[3]) - X) <= .25 * A for y in e)
            fast = (X - M[max(0, xi - 6)][1]) * s / A; tr = er.trend4(T)
            # last swing of the same kind: lower high (top) / higher low (bottom) against the 24h extreme before it
            big = M[max(0, xi - 288 * 2):max(1, xi - 72)]; lower = ((max(y[2] for y in big) - X) if s > 0 else (X - min(y[3] for y in big))) / A
            out.append(dict(i=i, xi=xi, s=s, X=X, A=A, res=res, t=t + Z, T=T + Z, n=len(lv), flip=sum(q == -s for _, q, _ in lv), same=sum(q == s for _, q, _ in lv), leg=leg, sweep=sweep, second=second, fast=fast, snap=i - xi, trend=(tr == -s), lower=lower, h=(t + Z).hour, base=min(1, pull / 2.5)))
    return out
F = [("at no old level", lambda c: c["n"] == 0), ("at 1 old level", lambda c: c["n"] == 1), ("at 2+ old levels", lambda c: c["n"] >= 2), ("old level from the other side (flip)", lambda c: c["flip"] >= 1), ("flip, held 2+ times", lambda c: c["flip"] >= 2),
     ("swept an old high/low, came back", lambda c: c["sweep"]), ("second push at the same price", lambda c: c["second"]),
     ("small move into it (under 2A)", lambda c: c["leg"] < 2), ("medium move (2-4A)", lambda c: 2 <= c["leg"] < 4), ("long move into it (4A+)", lambda c: c["leg"] >= 4),
     ("slow arrival", lambda c: c["fast"] < .5), ("fast arrival (1A+ in 30 min)", lambda c: c["fast"] >= 1), ("leaves fast (under 30 min)", lambda c: c["snap"] <= 6), ("leaves slowly (over 90 min)", lambda c: c["snap"] > 18),
     ("turn goes with the 4H trend", lambda c: c["trend"]), ("turn goes against the 4H trend", lambda c: not c["trend"]), ("lower high / higher low (1.5A+ inside)", lambda c: c["lower"] >= 1.5), ("new 2-day high/low", lambda c: c["lower"] < 0),
     ("Asia 01-09", lambda c: 1 <= c["h"] < 9), ("London 09-15", lambda c: 9 <= c["h"] < 15), ("New York 15-21", lambda c: 15 <= c["h"] < 21), ("late 21-01", lambda c: c["h"] >= 21 or c["h"] < 1)]
if __name__ == "__main__":
    C = cands(); mid = C[len(C) // 2]["t"]; print(len(C), "possible turns,", f"{100 * sum(c['res'] for c in C) / len(C):.0f}% turned, luck alone {100 * sum(c['base'] for c in C) / len(C):.0f}%", C[0]["t"], C[-1]["t"])
    for n, g in F:
        v = [c for c in C if g(c)]; a = [c["res"] for c in v if c["t"] < mid]; b = [c["res"] for c in v if c["t"] >= mid]
        print(f"{n:42s}{len(v):4d}  {100 * sum(c['res'] for c in v) / max(1, len(v)):3.0f}%   halves {100 * sum(a) / max(1, len(a)):3.0f}% {100 * sum(b) / max(1, len(b)):3.0f}%   luck {100 * sum(c['base'] for c in v) / max(1, len(v)):3.0f}%")
