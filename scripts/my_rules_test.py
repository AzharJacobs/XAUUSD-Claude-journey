"""Do my own rules (plans/rules.md v1) work on old data? Levels = 1H swings (2 candles each side) from the last 5 days.
Setup 1 snap back, setup 2 failed second push, plus a NEW idea, setup 3 join the move. All settings fixed before the first run.
A real plan picks levels by judgement, so this checks the idea, not my exact plans. No news rule here."""
import sys
from datetime import timedelta as TD
import features as f
M, SPR = f.m5, f.SPR; N = len(M); Z = 2  # SAST = UTC+2
H = []
for i, x in enumerate(M):
    h = x[0].replace(minute=0)
    if H and H[-1][0] == h: q = H[-1]; q[2] = max(q[2], x[2]); q[3] = min(q[3], x[3]); q[4] = x[4]; q[5] = i
    else: H.append([h, x[1], x[2], x[3], x[4], i])
SW = []  # (known from m5 index, price, kind) kind +1 = high, -1 = low
for k in range(2, len(H) - 2):
    a = H[k - 2:k + 3]
    if a[2][2] > max(a[j][2] for j in (0, 1, 3, 4)): SW.append((a[4][5] + 1, a[2][2], 1, H[k][0]))
    if a[2][3] < min(a[j][3] for j in (0, 1, 3, 4)): SW.append((a[4][5] + 1, a[2][3], -1, H[k][0]))
SW.sort(key=lambda s: s[0])
def hr(i): return (M[i][0] + TD(hours=Z)).hour + M[i][0].minute / 60
def sim(i, d, e, sl, t1, t2, night):
    """enter at open of candle i; half at t1 then SL to entry, rest t2; closed 22:00 unless night"""
    r = abs(e - sl); got = 0; left = 1; st = sl; R = lambda p: (p - e) * d / r
    for j in range(i, min(N, i + 2000)):
        y = M[j]; h, l = (y[2], y[3]) if d > 0 else (y[2] + SPR, y[3] + SPR)
        if not night and hr(j) >= 22: return got + left * R(y[1] + (SPR if d < 0 else 0)), j
        if (l <= st) if d > 0 else (h >= st): return got + left * R(st), j
        if left == 1 and ((h >= t1) if d > 0 else (l <= t1)): got = .5 * R(t1); left = .5; st = e
        if (h >= t2) if d > 0 else (l <= t2): return got + left * R(t2), j
    return got + left * R(M[j][4]), j
def targets(L, e, d, r):
    p = sorted({round(s[1], 2) for s in L if (s[1] - e) * d >= r}, key=lambda v: (v - e) * d)
    if not p: return e + d * 1.5 * r, e + d * 3 * r
    b = [v for v in p if (v - p[0]) * d >= 3]
    return p[0], (b[0] if b else p[0] + d * 1.5 * r)
def play(use, night=False):
    out = []; act = []; k = 0; free = 0; day = None; loss = 0; st = {}; legs = {1: None, -1: None}
    for i in range(600, N - 1):
        x = M[i]; t = x[0]
        while k < len(SW) and SW[k][0] <= i: act.append(SW[k]); st[id(SW[k])] = dict(p=None, dead=False); k += 1
        while act and t - act[0][3] > TD(days=5): act.pop(0)
        dd = (t + TD(hours=Z)).date()
        if dd != day: day, loss = dd, 0
        sig = None
        for s in act:
            q = st[id(s)]
            if q["dead"]: continue
            lv, d = s[1], -s[2]; ext = x[3] if d > 0 else x[2]; c = x[4]
            if (lv - c) * d > 15: q["dead"] = True; continue
            if q["p"] is None:
                if (lv - ext) * d >= -2: q["p"] = dict(ext=ext, over=None, first=None, back=False)
                else: continue
            w = q["p"]
            if w["first"] is None:
                if (w["ext"] - ext) * d > 0: w["ext"] = ext
                w["t"] = i if w["ext"] == ext else w["t"]
                if w["over"] is None and (lv - ext) * d >= 3: w["over"] = i
                if w["over"] is not None and i - w["over"] <= 6 and (c - lv) * d > 0:
                    if 1 in use: sig = sig or (s, d, w["ext"], 1)
                    q["dead"] = 1 in use
                far = x[2] if d > 0 else x[3]
                if (far - w["ext"]) * d >= 5 and i > w["t"]: w["first"] = w["ext"]; w["ext2"] = None
            else:
                if (w["first"] - ext) * d >= 0: q["p"] = dict(ext=ext, over=i if (lv - ext) * d >= 3 else None, first=None, back=False, t=i); continue
                if i - w["t"] > 18: q["dead"] = True; continue
                if w["ext2"] is None or (w["ext2"] - ext) * d > 0: w["ext2"] = ext; w["t2"] = i
                if i - w["t"] >= 3 and (c - w["ext2"]) * d >= 5 and i > w["t2"]:
                    if 2 in use: sig = sig or (s, d, w["ext2"], 2); q["dead"] = True
        if 3 in use:   # 1H close past the last 1H swing against it -> wait for a pullback of 1/3 to 2/3 of the leg -> 5m close past the last small 5m swing
            hi = [s for s in act if s[2] == 1]; lo = [s for s in act if s[2] == -1]
            if hi and lo and x[0].minute == 55:
                for d, br, base in ((1, hi[-1], lo[-1]), (-1, lo[-1], hi[-1])):
                    if (x[4] - br[1]) * d > 0 and (legs[d] is None or legs[d]["br"] != br[1]):
                        legs[d] = dict(br=br[1], base=base[1], top=x[2] if d > 0 else x[3], pb=None, i=i); legs[-d] = None
            for d in (1, -1):
                g = legs[d]
                if not g: continue
                f1, b1 = (x[2], x[3]) if d > 0 else (x[3], x[2])
                if (f1 - g["top"]) * d > 0: g["top"] = f1; g["pb"] = None
                elif g["pb"] is None or (g["pb"] - b1) * d > 0: g["pb"] = b1; g["pi"] = i
                leg = (g["top"] - g["base"]) * d
                if g["pb"] is None or leg < 12: continue
                back = (g["top"] - g["pb"]) * d / leg
                if back > 2 / 3 or i - g["i"] > 288: legs[d] = None; continue
                if back >= 1 / 3 and i > g["pi"]:
                    j = next((j for j in range(i - 3, i - 40, -1) if (M[j][2] > max(M[j - 1][2], M[j - 2][2], M[j + 1][2], M[j + 2][2]) if d > 0 else M[j][3] < min(M[j - 1][3], M[j - 2][3], M[j + 1][3], M[j + 2][3]))), None)
                    if j and (x[4] - (M[j][2] if d > 0 else M[j][3])) * d > 0: sig = sig or (None, d, g["pb"], 3); legs[d] = None
        if not sig or i < free or loss >= 2: continue
        if not night and not (8.75 <= hr(i + 1) < 21.5): continue
        s, d, ext, su = sig; e = M[i + 1][1] + (SPR if d > 0 else 0); sl = ext - d + (SPR if d < 0 else 0); r = (e - sl) * d
        if not 1 < r <= 15: continue
        t1, t2 = targets(act, e, d, r); res, j = sim(i + 1, d, e, sl, t1, t2, night); free = j + 1; loss += res < -.5
        out.append((M[i + 1][0], su, res, d))
    return out
def line(n, o):
    g = [q[2] for q in o]; c = p = dd = s = b = 0
    for a in g: c += a; p = max(p, c); dd = max(dd, p - c); s = s + 1 if a < -.01 else 0; b = max(b, s)
    print(f"  {n:34}{len(g):4} trades {100 * sum(a > .01 for a in g) / max(1, len(g)):3.0f}% win {sum(g):+7.1f}R avg {sum(g) / max(1, len(g)):+.2f} drop {dd:.1f} streak {b}")
if __name__ == "__main__":
    print(M[0][0].date(), "to", M[-1][0].date())
    for u, n in (((1, 2), "my rules now (1+2)"), ((1,), "setup 1 only"), ((2,), "setup 2 only"), ((3,), "join the move only (3)"), ((1, 2, 3), "all three")):
        line(n + ", day", play(u)); line(n + ", 24h", play(u, True))
