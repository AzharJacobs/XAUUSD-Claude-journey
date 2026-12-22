"""Builds journal/trades.md from the trade CSV + 1H candles.
Run from anywhere:  python3 scripts/build_journal.py
Files are in server time (UTC+0). Everything written out is SAST (UTC+2)."""
import csv, glob, os
from collections import OrderedDict
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = "%Y-%m-%d %H:%M:%S"
H = timedelta(hours=1)
SAST = timedelta(hours=2)
EMA_LEN, SLOPE_H, ATR_LEN, FLAT = 50, 10, 24, 0.5   # fixed before looking at results


def rows(pattern):
    # GOLD_DATA=data/older runs everything on the older candles (no trades file there)
    found = glob.glob(os.path.join(ROOT, os.environ.get("GOLD_DATA", "data"), pattern))
    if not found and "trades" in pattern: return []
    with open(found[0], newline="") as f:
        return list(csv.DictReader(f))


def load_h1():
    c = [(datetime.strptime(r["time"], F), float(r["high"]), float(r["low"]), float(r["close"]))
         for r in rows("*_H1_*.csv")]
    ema, k = [], 2 / (EMA_LEN + 1)
    for x in c:
        ema.append(x[3] if not ema else ema[-1] + k * (x[3] - ema[-1]))
    return c, ema


def trend(c, ema, t):
    """Trend from 1H candles already CLOSED at time t. Returns (trend, candles available)."""
    i = max(j for j, x in enumerate(c) if x[0] + H <= t)
    a = c[max(0, i - ATR_LEN + 1): i + 1]
    atr = sum(x[1] - x[2] for x in a) / len(a)
    move = (ema[i] - ema[max(0, i - SLOPE_H)]) / atr
    if c[i][3] > ema[i] and move >= FLAT:
        return "up", i + 1
    if c[i][3] < ema[i] and move <= -FLAT:
        return "down", i + 1
    return "range", i + 1


def session(t):
    """Asia until 08:00 London time, London until 08:00 New York time, NY until 17:00 New York time."""
    u = t.replace(tzinfo=timezone.utc)
    ny, ldn = u.astimezone(ZoneInfo("America/New_York")), u.astimezone(ZoneInfo("Europe/London"))
    if 8 <= ny.hour < 17:
        return "NY"
    if 8 <= ldn.hour and ny.hour < 8:
        return "London"
    return "Asia"


def load_trades():
    c, ema = load_h1()
    out = []
    for r in rows("*_trades_*.csv"):
        if not r["close_time"]:
            continue
        o, cl = datetime.strptime(r["open_time"], F), datetime.strptime(r["close_time"], F)
        e, sl, tp, x = (float(r[k]) for k in ("open_price", "original_sl", "original_tp", "close_price"))
        d = 1 if r["direction"] == "BUY" else -1
        tr, n = trend(c, ema, o)
        out.append(dict(ticket=r["ticket"], o=o, c=cl, dir=r["direction"], d=d, setup=r["setup"], e=e, sl=sl, tp=tp, x=x,
                        why=r["close_reason"], R=(x - e) * d / abs(e - sl), usd=float(r["net_usd"]), vol=float(r["volume"]),
                        ses=session(o), tr=tr, n=n,
                        side="range" if tr == "range" else ("with" if (tr == "up") == (d == 1) else "against")))
    return sorted(out, key=lambda t: (t["o"], t["ticket"]))


def stats(ts):
    n = len(ts); w = sum(t["R"] > 0 for t in ts); s = sum(t["R"] for t in ts)
    return n, w, (100 * w / n if n else 0), (s / n if n else 0), s


def streak(ts):
    best = cur = 0; start = None; span = None
    for t in sorted(ts, key=lambda t: (t["c"], t["ticket"])):
        if t["R"] < 0:
            if cur == 0: start = t
            cur += 1
            if cur > best: best, span = cur, (start, t)
        else: cur = 0
    return best, span


def main():
    ts = load_trades()
    f = lambda t: (t + SAST).strftime("%Y-%m-%d %H:%M")
    n, w, wr, av, tot = stats(ts)
    st, sp = streak(ts)
    L = ["# XAUUSD trade journal", "",
         f"All times are SAST. {n} closed trades (demo). The trade still open on 18 Dec is left out.", "",
         "## Summary", "", "| Trades | Win rate | Avg R | Total R | Longest losing streak |", "|---|---|---|---|---|",
         f"| {n} | {wr:.1f}% ({w} wins) | {av:+.2f} | {tot:+.2f} | {st} in a row (closed {f(sp[0]['c'])} to {f(sp[1]['c'])}) |", ""]

    def table(title, key, order):
        L.extend([f"### {title}", "", "| | Trades | Win rate | Avg R | Total R |", "|---|---|---|---|---|"])
        for k, label in order.items():
            a = stats([t for t in ts if t[key] == k])
            L.append(f"| {label} | {a[0]} | {a[2]:.1f}% | {a[3]:+.2f} | {a[4]:+.2f} |")
        L.append("")
    table("By session (at entry)", "ses", OrderedDict(Asia="Asia", London="London", NY="NY"))
    table("By 1H trend (at entry)", "side", OrderedDict([("with", "With trend"), ("against", "Against trend"), ("range", "Range (no trend)")]))
    table("By setup", "setup", OrderedDict([("MAIN", "MAIN (sweep)"), ("FVG", "FVG (gap)")]))
    L += ["## How the columns were worked out", "",
          "- **R** = points won or lost / points from entry to the original SL. -1 = full loss.",
          "- **1H trend** uses only 1H candles already closed at entry. **Up**: close above the EMA50, and the EMA50 rose at least half an average candle (24h) over the last 10 hours. **Down**: the opposite. **Range**: anything else.",
          "- **Session** follows the real London and New York opens (08:00 local), so the SAST times moved when their clocks changed:",
          "  - London opens 09:00 SAST, and 10:00 from 25 Oct.",
          "  - NY opens 14:00 SAST, and 15:00 from 1 Nov.",
          "  - Asia is everything from the NY close to the London open.",
          "- **Streak** is counted in order of close time.", "", "## Trades", "",
          "| # | Opened (SAST) | Closed (SAST) | Setup | Dir | Entry | SL | TP | Exit | Hit | R | Session | 1H trend | Side | Note |",
          "|" + "---|" * 15]
    for i, t in enumerate(ts, 1):
        note = []
        if t["n"] < EMA_LEN: note.append(f"trend less sure: only {t['n']} candles of history")
        if t["ticket"] == "3412115400": note.append("copy of the trade above")
        if abs(t["R"] + 1) > 0.05 and t["R"] < 0: note.append("slipped past SL")
        L.append(f"| {i} | {f(t['o'])} | {f(t['c'])} | {t['setup']} | {t['dir']} | {t['e']:.3f} | {t['sl']:.3f} | {t['tp']:.3f} | {t['x']:.3f} | {t['why']} | {t['R']:+.2f} | {t['ses']} | {t['tr']} | {t['side']} | {'; '.join(note)} |")
    with open(os.path.join(ROOT, "journal", "trades.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")
    print("\n".join(L[:36]))


if __name__ == "__main__":
    main()
