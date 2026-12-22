"""Facts behind the chart notes: profit reached, how far past SL, whether TP came within 24h after the SL, and big US news while open."""
import sys, bisect
from datetime import datetime as D, timedelta as TD
import features as f, ea_replay as er, management_check as m
Z = f.b.SAST
NEWS = [(D(2026,10,2,14,30),"US jobs"),(D(2026,10,14,14,30),"US CPI"),(D(2026,10,15,14,30),"US PPI"),(D(2026,10,28,20),"Fed"),(D(2026,11,6,15,30),"US jobs"),(D(2026,11,10,15,30),"US CPI"),(D(2026,11,13,15,30),"US PPI"),(D(2026,12,4,15,30),"US jobs"),(D(2026,12,9,21),"Fed"),(D(2026,12,10,15,30),"US CPI"),(D(2026,12,15,15,30),"US PPI")]
def facts():
    out = {}
    for t in er.matched()[1]:
        if t["n_"] == 35: continue
        s = t["sig"]; d = s["d"]; e, sl, tp = t["e"], t["sl"], t["tp"]; r = abs(e - sl); res, end = m.run(s["t"], d, e, sl, tp)[:2]
        i = bisect.bisect_left(f.mt, s["t"]); j = bisect.bisect_left(f.mt, end); best = max(((x[2] - e) if d > 0 else (e - x[3] - f.SPR)) / r for x in f.m5[i:j + 1])
        far = tph = None
        if res < 0:
            k = bisect.bisect_right(f.mt, end + TD(hours=24)); far = 0
            for x in f.m5[j:k]:
                far = max(far, (sl - x[3]) if d > 0 else (x[2] + f.SPR - sl))
                if x[0] > end and ((x[2] >= tp) if d > 0 else (x[3] + f.SPR <= tp)): tph = x[0] + Z; break
        out[t["n_"]] = dict(t=s["t"] + Z, su=t["setup"], d=d, e=e, sl=sl, tp=tp, r=res, end=end + Z, best=best, far=far, tph=tph, news=[f"{n} {q:%d %b %H:%M}" for q, n in NEWS if s["t"] + Z - TD(minutes=60) <= q <= end + Z + TD(minutes=5)], lt=s["zt"] + Z)
    return out
if __name__ == "__main__":
    for n, q in facts().items():
        if q["r"] < 0 or q["news"]: print(n, "LOSS" if q["r"] < 0 else "WIN", f"best {q['best']:.1f}", f"past SL {q['far']:.1f}" if q["far"] is not None else "", f"TP later {q['tph']:%d %b %H:%M}" if q["tph"] else "", q["news"])
