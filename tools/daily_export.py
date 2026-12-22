"""Daily forward export for ZoneSweepEA (XAUUSDm).

What it does (read only - it never places, changes or closes trades, and never logs in):
  1. M5 and H1 candles from START to now   -> data/forward/XAUUSDm_<TF>_from_<START>.csv
  2. Closed trades opened since START      -> data/forward/XAUUSDm_trades_from_<START>.csv
  3. Copies ZS13_LIVE_XAUUSDm_*.csv logs   -> data/logs/
  4. git add / commit / push (only if something changed)

It only attaches to an MT5 terminal that is already running and logged in.
If MT5 is not running it stops; it does not start MT5 or log in.

Times are MT5 server time (UTC+0), same format as the files in data/.
Usage:  python tools/daily_export.py            (export + commit + push)
        python tools/daily_export.py --no-push  (export + commit only)
"""
import argparse
import datetime as dt
import os
import shutil
import subprocess
import sys

import MetaTrader5 as mt5
import pandas as pd

SYMBOL = "XAUUSDm"
UTC = dt.timezone.utc
# timezone-aware: the MT5 library reads naive datetimes as PC local time (SAST), which would shift the range 2h
START = dt.datetime(2026, 12, 18, tzinfo=UTC)
TERMINAL = r"F:\MetaTrader\terminal64.exe"
LOGS_SRC = os.path.join(os.environ.get("APPDATA", ""), "MetaQuotes", "Terminal", "Common", "Files")
LOG_KINDS = ["trades", "signals", "shadow", "postexit", "events", "heartbeat"]
SETUPS = {260925: "MAIN", 260926: "FVG"}
REASONS = {3: "EA", 4: "SL", 5: "TP", 6: "STOP_OUT", 0: "MANUAL", 1: "MOBILE", 2: "WEB"}

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FWD = os.path.join(REPO, "data", "forward")
LOGS = os.path.join(REPO, "data", "logs")
CANDLE_COLS = ["time", "open", "high", "low", "close", "tick_volume", "spread", "real_volume"]
TRADE_COLS = ["ticket", "open_time", "direction", "volume", "open_price", "original_sl", "original_tp",
              "setup", "magic", "comment", "close_time", "close_price", "close_reason",
              "profit", "swap", "commission", "net_usd"]


def mt5_running():
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq terminal64.exe", "/FO", "CSV", "/NH"],
                         capture_output=True, text=True).stdout
    return "terminal64.exe" in out.lower()


def connect():
    if not mt5_running():
        sys.exit("MT5 is not running. Start it yourself (logged in), then run this again.")
    # no login/password arguments: attach to the session that is already logged in
    if not mt5.initialize(path=TERMINAL):
        sys.exit(f"Could not attach to MT5: {mt5.last_error()}")
    acc = mt5.account_info()
    if acc is None:
        mt5.shutdown()
        sys.exit("MT5 is running but not logged in. Log in yourself, then run this again.")
    print(f"MT5 account {acc.login} on {acc.server}")


def export_candles(now):
    files = []
    for tf, name in [(mt5.TIMEFRAME_M5, "M5"), (mt5.TIMEFRAME_H1, "H1")]:
        r = mt5.copy_rates_range(SYMBOL, tf, START, now)
        if r is None or len(r) == 0:
            print(f"{name}: no candles ({mt5.last_error()})")
            continue
        df = pd.DataFrame(r)
        df["time"] = pd.to_datetime(df.time, unit="s")
        df = df[CANDLE_COLS]
        f = os.path.join(FWD, f"{SYMBOL}_{name}_from_{START:%Y-%m-%d}.csv")
        df.to_csv(f, index=False)
        files.append(f)
        print(f"{name}: {len(df)} candles, {df.time.min()} -> {df.time.max()}")
    return files


def export_trades(now):
    # small look-back so a trade opened just before START is still matched to its close
    d = mt5.history_deals_get(START - dt.timedelta(days=7), now)
    o = mt5.history_orders_get(START - dt.timedelta(days=7), now)
    f = os.path.join(FWD, f"{SYMBOL}_trades_from_{START:%Y-%m-%d}.csv")
    if not d:
        pd.DataFrame(columns=TRADE_COLS).to_csv(f, index=False)
        print("trades: none")
        return [f]
    deals = pd.DataFrame(list(d), columns=d[0]._asdict().keys())
    deals = deals[(deals.symbol == SYMBOL) & deals.type.isin([0, 1])]
    deals["time"] = pd.to_datetime(deals.time, unit="s")
    ins = deals[deals.entry == 0].set_index("position_id")
    ins = ins[ins.time >= START.replace(tzinfo=None)]
    outs = deals[deals.entry.isin([1, 3])].sort_values("time").groupby("position_id").agg(
        close_time=("time", "last"), close_price=("price", "last"), profit=("profit", "sum"),
        swap=("swap", "sum"), out_comm=("commission", "sum"), close_reason=("reason", "last"))
    t = pd.DataFrame({
        "open_time": ins.time, "direction": ins.type.map({0: "BUY", 1: "SELL"}),
        "volume": ins.volume, "open_price": ins.price, "setup": ins.magic.map(SETUPS),
        "magic": ins.magic, "comment": ins.comment, "in_comm": ins.commission}).join(outs, how="inner")  # closed only
    if o:
        orders = pd.DataFrame(list(o), columns=o[0]._asdict().keys())
        first = orders.sort_values("time_setup").groupby("position_id").first()[["sl", "tp"]]
        t = t.join(first.rename(columns={"sl": "original_sl", "tp": "original_tp"}))
    else:
        t["original_sl"] = t["original_tp"] = float("nan")
    t["close_reason"] = t.close_reason.map(REASONS).fillna(t.close_reason.astype(str))
    t["commission"] = t.in_comm + t.out_comm
    t["net_usd"] = (t.profit + t.swap + t.commission).round(2)
    t = t.reset_index().rename(columns={"position_id": "ticket"}).sort_values("open_time")[TRADE_COLS]
    t[["open_price", "close_price", "original_sl", "original_tp"]] = t[["open_price", "close_price", "original_sl", "original_tp"]].round(3)
    t.to_csv(f, index=False)
    print(f"trades: {len(t)} closed since {START:%Y-%m-%d}, net ${t.net_usd.sum():.2f}")
    return [f]


def copy_logs():
    files = []
    for k in LOG_KINDS:
        src = os.path.join(LOGS_SRC, f"ZS13_LIVE_{SYMBOL}_{k}.csv")
        if not os.path.isfile(src):
            print(f"log missing: {os.path.basename(src)}")
            continue
        dst = os.path.join(LOGS, os.path.basename(src))
        shutil.copy2(src, dst)  # copy only; originals untouched
        files.append(dst)
    print(f"logs: {len(files)} of {len(LOG_KINDS)} copied")
    return files


def git(*args):
    r = subprocess.run(["git", "-C", REPO, *args], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{r.stderr.strip()}")
    return r.stdout.strip()


def commit_push(files, now, push):
    git("add", "--", *[os.path.relpath(f, REPO) for f in files])
    if not git("diff", "--cached", "--name-only"):
        print("git: nothing changed, no commit")
        return
    git("commit", "-q", "-m", f"Daily export {now:%Y-%m-%d %H:%M} UTC: forward candles, trades, EA logs")
    print("git: committed", git("rev-parse", "--short", "HEAD"))
    if push:
        git("push", "-q")
        print("git: pushed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-push", action="store_true")
    a = ap.parse_args()
    os.makedirs(FWD, exist_ok=True)
    os.makedirs(LOGS, exist_ok=True)
    now = dt.datetime.now(UTC) + dt.timedelta(hours=1)  # a little past now so the live candle is included
    connect()
    try:
        files = export_candles(now) + export_trades(now)
    finally:
        mt5.shutdown()
    files += copy_logs()
    commit_push(files, dt.datetime.now(UTC), not a.no_push)


if __name__ == "__main__":
    main()
