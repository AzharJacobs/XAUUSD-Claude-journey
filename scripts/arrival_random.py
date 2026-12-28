"""Is 'skip slow' better than skipping the same share of MAIN trades at random? Jan-Sep, 1000 random draws from the EA's own trade list."""
import sys; sys.path.insert(0, "scripts")
import random
from arrival_test import L, speed, CUT
o = sorted(L.play(), key=lambda q: q[0]["t"]); slow = {i for i, q in enumerate(o) if q[0]["su"] == "MAIN" and speed(q[0])[0] < CUT}; main = [i for i, q in enumerate(o) if q[0]["su"] == "MAIN"]
def st(out):
    e = pk = dd = 0
    for i, q in enumerate(o):
        if i in out: continue
        e += q[2]; pk = max(pk, e); dd = max(dd, pk - e)
    return e, dd
a = st(slow); R = random.Random(1); z = [st(set(R.sample(main, len(slow)))) for _ in range(1000)]
print("all", st(set()), "skip slow", a, "skipped", len(slow), "of", len(main)); print("random skip made as much money or more:", sum(x[0] >= a[0] for x in z) / 10, "%  drop as small or smaller:", sum(x[1] <= a[1] for x in z) / 10, "%")
