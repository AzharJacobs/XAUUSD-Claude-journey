"""Does a closer TP shorten the losing streaks? TP at a fixed R for both setups; everything else as the EA."""
from datetime import datetime as D, timedelta as TD
import management_check as m, wait_turn as w
X, real = w.sig()
def play(k):
    busy = {}; o = []
    for x in X:
        if not real and x["t"] < busy.get(x["su"], D.min): continue
        tp = x["tp"] if k is None else x["e"] + x["d"] * k * abs(x["e"] - x["sl"])
        r, end = m.run(x["t"], x["d"], x["e"], x["sl"], tp)[:2]; busy[x["su"]] = end + TD(minutes=5); o.append((x, x, r, end))
    return o
for k in (None, 1.5, 1.25, 1.0, .75, .5): w.line("EA now" if k is None else f"TP at {k}R", play(k))
