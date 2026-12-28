"""Exact story of each trade from candles: zone, times of best/worst, what price did after the exit, next real 1H levels past the TP."""
import bisect, csv, glob, re
from datetime import datetime as D, timedelta as TD
import features as f, ea_replay as er, chart_facts as cf
Z = TD(hours=2); P = lambda s: D.strptime(s[:19], "%Y-%m-%d %H:%M:%S")
C = {c[0]: list(c[:5]) for c in f.m5}
for r in csv.DictReader(open(glob.glob("data/forward/*_M5_*")[0])): C.setdefault(P(r["time"]), [P(r["time"]), *(float(r[k]) for k in ("open", "high", "low", "close"))])
C = [C[k] for k in sorted(C)]; ct = [c[0] for c in C]; H = []
for c in C:
    h = c[0].replace(minute=0)
    if H and H[-1][0] == h: q = H[-1]; q[2] = max(q[2], c[2]); q[3] = min(q[3], c[3]); q[4] = c[4]
    else: H.append([h, *c[1:]])
SW = [(H[k + 2][0] + TD(hours=1), H[k][0], v, s) for k in range(2, len(H) - 2) for v, s in ((H[k][2], 1), (H[k][3], -1)) if (all(H[k][2] > H[j][2] for j in (k-2,k-1,k+1,k+2)) if s > 0 else all(H[k][3] < H[j][3] for j in (k-2,k-1,k+1,k+2)))]
def trades():
    T = {t["n_"]: t for t in er.matched()[1]}; F = cf.facts(); A = open("docs/mt5_full_audit.md").read(); out = {}
    for m in re.finditer(r"### #(\d+) · \w{3} (\d+ \w+ \d{4} \d\d:\d\d) · (\w+) (\w+)\n1\. Entry ([\d.]+) · SL ([\d.]+) · TP ([\d.]+) · \*\*([+\-−][\d.]+)R\*\* \((\w+), closed (\d+ \w+) (\d\d:\d\d), held (.+?)\)", A):
        n = int(m[1]); o = D.strptime(m[2], "%d %b %Y %H:%M"); z = D.strptime(f"{m[10]} 2026 {m[11]}", "%d %b %Y %H:%M"); sec = A[m.start():]; sec = sec[:sec.find("\n### #", 5)] if "\n### #" in sec[5:] else sec
        q = dict(n=n, o=o, z=z, su=m[3], d=1 if m[4] == "BUY" else -1, e=float(m[5]), sl=float(m[6]), tp=float(m[7]), r=float(m[8].replace("−", "-")), why=m[9], held=m[12], sec=sec)
        t = T.get(n)
        if t: s = t["sig"]; q["zone"] = (s["level"],) if q["su"] == "MAIN" else (s["bot"], s["top"]); q["zt"] = s["zt"] + Z; q["bars"] = s.get("bars")
        else:
            g = re.search(r"1H swing \w+ at ([\d.]+) \(candle (\d+ \w+ \d\d:\d\d)", sec) or re.search(r"1H gap ([\d.]+)–([\d.]+) \(candle (\d+ \w+ \d\d:\d\d)", sec)
            if g: v = g.groups(); q["zone"] = tuple(map(float, v[:-1])); q["zt"] = D.strptime(v[-1] + " 2026", "%d %b %H:%M %Y")
        d, e = q["d"], q["e"]; R = abs(e - q["sl"]); i, j = bisect.bisect_left(ct, o - Z), bisect.bisect_right(ct, z - Z) - 1; q["ok"] = j < len(ct) - 1 and i < len(ct) and ct[i] == o - Z
        if q["ok"]:
            S = C[i:j + 1]; fav = lambda c: (c[2] - e) * d / R if d > 0 else (e - c[3]) / R; adv = lambda c: (e - c[3]) / R if d > 0 else (c[2] - e) / R
            b = max(S, key=fav); w = max(S[:-1] or S, key=adv); q.update(best=fav(b), bt=b[0] + Z, bp=b[2] if d > 0 else b[3], worst=adv(w), wt=w[0] + Z, wp=w[3] if d > 0 else w[2])
            N = C[j + 1:j + 1 + 288]; k = 0
            if N:
                run = 0; best = None
                for c in N:
                    if adv(c) >= 0 and q["r"] > 0: break
                    if fav(c) > run: run = fav(c); best = c
                q["run"], q["runp"], q["runt"] = run, (best[2] if d > 0 else best[3]) if best else None, best[0] + Z if best else None
                q["tph"] = next((c[0] + Z for c in N if (c[2] >= q["tp"] if d > 0 else c[3] <= q["tp"])), None); q["far"] = max(adv(c) for c in N)
        lv = sorted({round(s[2], 1) for s in SW if s[0] <= o - Z and o - Z - s[1] < TD(days=10) and s[3] == d and (s[2] - q["tp"]) * d > 2}, key=lambda v: (v - q["tp"]) * d); q["tp2"] = lv[0] if lv else None
        out[n] = q
    return out
if __name__ == "__main__":
    for n, q in trades().items():
        h = lambda t: t.strftime("%d %H:%M") if t else "-"
        print(n, q["su"][0], "B" if q["d"] > 0 else "S", h(q["o"]), h(q["z"]), f"{q['r']:+.2f}", "z", q.get("zone"), h(q.get("zt")), "| best", *( [f"{q['best']:.1f}@{h(q['bt'])} worst {q['worst']:.1f}@{h(q['wt'])} run {q.get('run') or 0:.1f}@{h(q.get('runt'))} tpLater {h(q.get('tph'))}"] if q["ok"] else ["no candles"]), "tp2", q["tp2"])
