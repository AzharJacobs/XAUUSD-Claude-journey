"""One small chart per trade for the workbook: each_chart.py outdir"""
import sys, subprocess, re, os
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
src = open(os.path.join(os.path.dirname(__file__), "read_charts.py")).read()
head, body = src.split("fig, A = plt.subplots", 1); body = "fig, A = plt.subplots" + body
sys.argv = ["x", "x"] + [str(n) for n in range(1, 78) if n != 35]; exec(head); ALL = G
for one in ALL:
    G = [one]; args = [f"{out}/{one['n_']}.png"]; exec(body.replace("dpi=58", "dpi=60")); plt.close("all")
