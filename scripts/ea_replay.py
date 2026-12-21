"""Rebuilds every ZoneSweepEA v1.3 signal (MAIN and FVG) from the candles, with the reason a signal was skipped."""
import bisect
from datetime import timedelta
import features as f

H = timedelta(hours=1); M5 = f.M5
h1 = [(datetime_, float(r["open"]), float(r["high"]), float(r["low"]), float(r["close"])) for r in f.b.rows("*_H1_*.csv")
      for datetime_ in [f.datetime.strptime(r["time"], f.b.F)]]
ht = [x[0] for x in h1]


def h4():
    out = []
    for t, o, h, l, c in h1:
        k = t.replace(hour=t.hour - t.hour % 4)
        if out and out[-1][0] == k: out[-1][1] = c
        else: out.append([k, c])
    e = []; a = 2 / 51
    for _, c in out: e.append(c if not e else e[-1] + a * (c - e[-1]))
    return out, e


H4, E4 = h4(); H4T = [x[0] for x in H4]


def trend4(t):
    i = bisect.bisect_right(H4T, t.replace(hour=t.hour - t.hour % 4, minute=0, second=0)) - 1
    i = i - 1 if H4T[i] + 4 * H > t else i
    return (1 if H4[i][1] > E4[i] else -1) if i >= 0 else 0


def filt(i, buy, lv, touch):
    if i < 23: return 0, 9.9
    atr = sum(h1[i - k][2] - h1[i - k][3] for k in range(24)) / 24; hour = touch.replace(minute=0)
    best = 0; cnt = 0
    for k in range(1, 7):
        if i + k >= len(h1) or ht[i + k] >= hour: break
        best = max(best, (h1[i + k][2] - lv) if buy else (lv - h1[i + k][3])); cnt += 1
    major = True
    for k in range(-10, 11):
        j = i + k
        if k == 0 or j < 0 or j >= len(h1) or (k > 0 and ht[j] >= hour): continue
        if (h1[j][3] < lv) if buy else (h1[j][2] > lv): major = False; break
    dep = best / atr
    return (1 if cnt == 0 or dep < 1.5 else 2 if major else 0), dep


def main_signals():
    out = []
    for i in range(2, len(h1) - 2):
        for buy in (True, False):
            lv = h1[i][3] if buy else h1[i][2]
            if any((h1[i + k][3] < lv) if buy else (h1[i + k][2] > lv) for k in (-2, -1, 1, 2)): continue
            act = ht[i] + 3 * H; end = act + 120 * H; st = 0; n = 0
            for x in f.m5[bisect.bisect_left(f.mt, act):]:
                if x[0] >= end and st == 0: break
                if st == 0:
                    if not ((x[3] <= lv) if buy else (x[2] >= lv)): continue
                    weak, dep = filt(i, buy, lv, x[0]); st = 1; ext = x[3] if buy else x[2]; touch = x[0]
                ext = min(ext, x[3]) if buy else max(ext, x[2]); sw = lv - ext if buy else ext - lv
                if sw >= 3 and ((x[4] > lv) if buy else (x[4] < lv)):
                    sl = ext - 1 if buy else ext + 1; px = x[4] + (f.SPR if buy else 0)
                    why = {1: "weak zone", 2: "major swing"}.get(weak, "") or ("SL too wide" if abs(x[4] - sl) > 25 else "")
                    out.append(dict(t=x[0] + M5, setup="MAIN", d=1 if buy else -1, px=px, sl=sl, level=lv, zt=ht[i], sweep=sw, bars=n, dep=dep, skip=why, touch=touch)); break
                n += 1
                if n > 72: break
    return out


def fvg_signals():
    out = []
    for i in range(2, len(h1)):
        a = h1[max(0, i - 23):i + 1]; atr = sum(x[2] - x[3] for x in a) / len(a); body = h1[i - 1][4] - h1[i - 1][1]
        for buy in (True, False):
            if buy and h1[i][3] > h1[i - 2][2] and body > atr: top, bot = h1[i][3], h1[i - 2][2]
            elif not buy and h1[i][2] < h1[i - 2][3] and -body > atr: top, bot = h1[i - 2][3], h1[i][2]
            else: continue
            av = ht[i] + H; exp = ht[i] + 49 * H; inn = False
            for x in f.m5[bisect.bisect_left(f.mt, av):]:
                if x[0] >= exp: break
                if (x[4] < bot - 3) if buy else (x[4] > top + 3): break
                if (x[3] <= top) if buy else (x[2] >= bot): inn = True
                if inn and ((x[4] > top and x[3] <= top + .5) if buy else (x[4] < bot and x[2] >= bot - .5)):
                    sl = min(bot, x[3]) - 1 if buy else max(top, x[2]) + 1; px = x[4] + (f.SPR if buy else 0); t = x[0] + M5; d = abs(px - sl)
                    why = "against 4H trend" if trend4(t) != (1 if buy else -1) else "SL too wide" if d > 25 else "SL too tight" if d < 3 else ""
                    out.append(dict(t=t, setup="FVG", d=1 if buy else -1, px=px, sl=sl, top=top, bot=bot, zt=ht[i], imp=abs(body) / atr, skip=why)); break
    return out


def signals():
    return sorted(main_signals() + fvg_signals(), key=lambda s: (s["t"], s["setup"], s["zt"]))


def matched():
    """All signals, each linked to the real trade it became (if any)."""
    S = signals(); T = f.features()
    for t in T:
        o = t["o"].replace(second=0)
        c = [s for s in S if s["t"] == o and s["setup"] == t["setup"] and s["d"] == t["d"] and abs(s["sl"] - t["sl"]) < .3]
        t["sig"] = c[0] if c else None
        for s in c[:1]: s.setdefault("trade", t)
    for s in S:
        if "trade" in s or s["skip"]: continue
        op = [t for t in T if t["setup"] == s["setup"] and t["o"].replace(second=0) <= s["t"] < t["c"]]
        s["skip"] = f"#{op[0]['n_']} still open" if op else "?"
        if s["skip"] == "?" and f.datetime(2026, 12, 4, 14) < s["t"] < f.datetime(2026, 12, 5): s["skip"] = "weekly loss limit reached"   # -$143.78 that week, limit about $125
        if s["t"] == f.datetime(2026, 12, 18, 18, 15): s["skip"] = "taken, still open in the report"
    return S, T


if __name__ == "__main__":
    S, T = matched()
    for k in ("MAIN", "FVG"):
        x = [t for t in T if t["setup"] == k]; print(k, "real trades", len(x), "rebuilt", sum(t["sig"] is not None for t in x), "missing", [t["n_"] for t in x if not t["sig"]])
        print("  filter would have skipped but EA took:", [(t["n_"], t["sig"]["skip"]) for t in x if t["sig"] and t["sig"]["skip"]])
    from collections import Counter
    print(Counter((s["setup"], "taken" if "trade" in s else s["skip"].split(" ")[-1] if "#" in s["skip"] else s["skip"]) for s in S))
    for s in S:
        if s["skip"] == "?": print("unexplained", s["t"] + f.b.SAST, s["setup"], s["d"], round(s["px"], 1), round(s["sl"], 1))
