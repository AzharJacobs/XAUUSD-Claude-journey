"""Replays each trade on the 5M/1H candles and works out what the setup looked like.
Used for docs/lessons.md. Only uses candles closed before entry for anything called a 'setup' fact."""
import bisect, os, sys
from datetime import datetime, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_journal as b

CUTOFF = datetime(2026, 11, 28)      # months 1-2 end here; later trades are kept for the Step 3 test
M5 = timedelta(minutes=5)
SPR = float(os.environ.get("GOLD_SPREAD", "0.20"))                           # candles are bid prices; sells close at ask


def load_m5():
    return [(datetime.strptime(r["time"], b.F), float(r["open"]), float(r["high"]), float(r["low"]), float(r["close"]))
            for r in b.rows("*_M5_*.csv")]


m5 = load_m5(); mt = [x[0] for x in m5]
h1, ema = b.load_h1(); ht = [x[0] for x in h1]


def zones():
    """EA MAIN zones: returns {(signal time, dir): zone facts} for every sweep + close back."""
    out = {}
    for i in range(2, len(h1) - 2):
        for buy in (True, False):
            lv = h1[i][2] if buy else h1[i][1]
            nb = [h1[i + k] for k in (-2, -1, 1, 2)]
            if any((n[2] < lv) if buy else (n[1] > lv) for n in nb): continue
            act = h1[i][0] + timedelta(hours=3); end = act + timedelta(hours=120)
            j = bisect.bisect_left(mt, act); st = 0; ext = lv; bars = 0; touch = None
            while j < len(m5) and m5[j][0] < end:
                t, o, h, l, c = m5[j]
                if st == 0 and ((l <= lv) if buy else (h >= lv)): st, touch, bars, ext = 1, t, 0, (l if buy else h)
                if st == 1:
                    ext = min(ext, l) if buy else max(ext, h)
                    sw = lv - ext if buy else ext - lv
                    if sw >= 3 and ((c > lv) if buy else (c < lv)):
                        out.setdefault((t + M5, buy), []).append(dict(level=lv, age=(t + M5 - h1[i][0]).total_seconds() / 3600, sweep=sw, ext=ext, bars=bars, zt=h1[i][0]))
                        break
                    bars += 1
                    if bars > 72: break
                j += 1
    return out


def atr_h1(t, n=24):
    i = bisect.bisect_right(ht, t - b.H) - 1
    a = h1[max(0, i - n + 1):i + 1]
    return sum(x[1] - x[2] for x in a) / len(a)


def path(t):
    """MFE / MAE in R up to the exit, and what happened after."""
    risk = abs(t["e"] - t["sl"]); d = t["d"]; o = t["o"].replace(second=0)
    i = bisect.bisect_left(mt, o); mfe = mae = 0; k = i
    while k < len(m5) and m5[k][0] <= t["c"]:
        _, _, h, l, _ = m5[k]
        if d < 0: h, l = h + SPR, l + SPR
        fav, adv = ((h - t["e"], t["e"] - l) if d > 0 else (t["e"] - l, h - t["e"]))
        last = m5[k][0] + M5 > t["c"]
        if not (last and t["why"] == "SL"): mfe = max(mfe, fav / risk)
        if not (last and t["why"] == "TP"): mae = max(mae, adv / risk)
        k += 1
    after = 0; worst = 0; hit = None
    for x in m5[k:]:
        if x[0] > t["c"] + timedelta(hours=24): break
        h, l = (x[2], x[3]) if d > 0 else (x[2] + SPR, x[3] + SPR)
        fav = (h - t["e"]) if d > 0 else (t["e"] - l)
        after = max(after, fav / risk)
        if hit is None and ((h >= t["tp"]) if d > 0 else (l <= t["tp"])): hit = (x[0] - t["c"]).total_seconds() / 3600
    return mfe, mae, after, hit


def features():
    Z = zones(); out = []
    for n, t in enumerate(b.load_trades(), 1):
        t["n_"] = n; o = t["o"].replace(second=0)
        t["risk"] = abs(t["e"] - t["sl"]); t["atr"] = atr_h1(t["o"]); t["slatr"] = t["risk"] / t["atr"]
        t["mfe"], t["mae"], t["after"], t["tp_after_h"] = path(t)
        i = bisect.bisect_left(mt, o) - 1; s = m5[i]
        rng = s[2] - s[3] or 1e-9
        t["body"] = (s[4] - s[1]) * t["d"] / rng; t["sigrng"] = rng / t["atr"]
        g = lambda k: (m5[i][4] - m5[i - k][4]) * t["d"] / t["atr"]
        t["mom1h"], t["mom4h"], t["mom24"] = g(12), g(48), g(276)
        t["held"] = (t["c"] - t["o"]).total_seconds() / 60
        t["zone"] = None
        if t["setup"] == "MAIN":
            c = [z for z in Z.get((o, t["d"] > 0), []) if abs(abs(t["sl"] - z["ext"]) - 1) < 0.02]
            t["zone"] = c[0] if c else None
        out.append(t)
    return out


if __name__ == "__main__":
    for t in features():
        if t["o"] >= CUTOFF: continue
        z = t["zone"]
        print(f"{t['n_']:2} {(t['o']+b.SAST):%m-%d %a %H:%M} {t['setup']:4} {t['dir']:4} {t['ses']:6} {t['side']:7} R{t['R']:+.2f} sl{t['risk']:5.1f} sl/atr{t['slatr']:.2f} atr{t['atr']:4.1f} "
              f"mfe{t['mfe']:.2f} mae{t['mae']:.2f} after{t['after']:5.1f} tpAfter{('%.1fh'%t['tp_after_h']) if t['tp_after_h'] is not None else '-':>6} body{t['body']:+.2f} sig{t['sigrng']:.2f} m1h{t['mom1h']:+.1f} m4h{t['mom4h']:+.1f} m24{t['mom24']:+.1f} held{t['held']:.0f}"
              + (f" sweep{z['sweep']:.1f} age{z['age']:.0f}h bars{z['bars']}" if z else ""))
