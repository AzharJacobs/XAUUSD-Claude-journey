"""Writes journal/days.md: my read of each day + the setups that came up (rebuilt from the EA rules)."""
import os, re
import days as D, features as f
from idea_checks import load
S = f.b.SAST
UP, DN, BF, RV = "Trend up", "Trend down", "Back and forth", "Reversal"
READ = """09-28|DN|Fell from the open and never recovered. Most of the drop came in Asia, NY made a slightly lower low.
09-29|UP|Steady climb all day after the crash. NY spiked to 4175, gave back $30, then jumped again at 20:00.
09-30|RV|Quiet until a jump at 14:30 to 4219. Sellers took it all back within 2 hours and went $70 lower.
10-01|BF|Swept yesterday's low in Asia and shot up $50. Then dropped and climbed between 4149 and 4188 all day.
10-02|RV|Asia dropped $50 and took it all back. A 14:30 jump to 4229 (first Friday, US jobs time) failed, and price fell $100.
10-05|BF|Asia swept down and bounced, London held the top near 4170, NY sold off and bounced again.
10-06|BF|A sharp wick down to 4104 in Asia, then a climb all through London. NY dipped $35 and came back.
10-07|DN|Slow, steady slide with hardly any bounce, then a crash of $40 at 14:25. Partly recovered after.
10-08|BF|The cleanest back-and-forth day: up and down between 4105 and 4146, turning at both ends again and again.
10-09|UP|Strong Asia rally of $70. London and early NY pulled back, then price held near the top.
10-12|DN|Poked above Friday's high in Asia, then slid all day. NY went flat near the low.
10-13|RV|Asia climbed $50, London held it, NY gave it all back and swept yesterday's low.
10-14|DN|Quiet until 14:30, then a $70 crash (US data time). Stayed down for the rest of the day.
10-15|UP|Took back the whole crash in Asia with one strong push. Then sideways, with a wild wick at 14:30.
10-16|BF|Down, up, down, up. NY dipped to 4154, shot up to 4199 and gave it back.
10-19|DN|Sideways through Asia, then a slow drop from London on. NY kept pushing lower.
10-20|BF|Two drops and two rallies. NY spiked $35 in about 30 minutes and gave it all back.
10-21|BF|Small range all day. Rallied into NY, flushed $35 just before 21:00, and recovered at once.
10-22|DN|One-way fall of over $110. Bounces were small and got sold.
10-23|BF|Asia flushed to 3987 and recovered. London was calm, NY flushed again to 3975 and bounced.
10-26|BF|Recovered from the morning low, sat at 4010-4020, then a sharp NY flush to 3989 and back.
10-27|UP|Drifted down until London, then turned and climbed $75 through NY.
10-28|BF|Slow drop in Asia, bounce in London, drop in NY. Wild swings of $40-50 from 20:00 (Fed decision day).
10-29|DN|Sold off after a spike to 4069 in Asia. Then choppy, with lower lows into the evening.
10-30|DN|Slid slowly in the morning, then fell $90 in NY. Closed at the low.
11-02|UP|Flat for 14 hours, then a $70 rally from 15:30.
11-03|RV|Fell $65 through Asia, shot up $70 at the NY open, then lost most of that again.
11-04|UP|Broke yesterday's high in Asia and ran $90 with no pullback. Held the gains all day.
11-05|RV|Ran up another $85 in Asia, went flat, then NY sold it off in sharp drops.
11-06|BF|Fell $70 in Asia, bounced in London. US jobs day: at 15:30 price dropped $30 in seconds, then recovered.
11-09|UP|Strong Monday rally in Asia, pulled back in London, climbed again. Another jump at 21:35.
11-10|DN|Sideways until London, then two hard drops, at 11:00 and 15:30. Weak bounces.
11-11|DN|Climbed a little in Asia, then rolled over. NY broke yesterday's low and kept falling.
11-12|DN|Fell all day, about $150. NY dropped $90, then went flat after 17:30.
11-13|BF|After the crash it went sideways. A jump in Asia and a jump at 15:30 both faded.
11-16|BF|Wild but going nowhere: fast drops at 03:00 and 07:45, a spike at 16:45, another drop at 20:00.
11-17|BF|Quiet and tight. NY swept the low, then swept the high, then drifted back down.
11-18|DN|Broke the low in Asia and fell all day. One $45 bounce at the NY open got sold.
11-19|DN|Asia flushed and recovered, London did nothing, NY fell almost $100.
11-20|DN|Asia crashed $120. It bounced $75 into London, then NY sold it back to the low.
11-23|UP|Opened higher after the crash. Climbed in steps, with a $40 jump at 15:55.
11-24|DN|Asia spiked and faded, London was flat, NY broke down $70 from 16:45.
11-25|RV|Fell $130 to 3426 by 17:15, then turned hard and gained $160 by the close.
11-26|BF|US holiday. Swings of $40-50 in Asia, then small and quiet.
11-27|UP|One big Asia push of $80, slow climb in London, NY gave back $60.
11-30|DN|Pushed to 3705 in Asia, failed there twice and drifted down. NY flushed and bounced.
12-01|RV|Fell in Asia, then climbed $90 into NY. NY sold it all off.
12-02|UP|Dipped below yesterday's low, then climbed steadily all day. Spiked to 3680 at 15:40.
12-03|UP|Asia moved sideways. London exploded up over $100 and NY held it.
12-04|RV|Slid over $100 in Asia with no bounce. US jobs day: jumped $66 at 15:30 and closed at the high.
12-07|BF|Spiked to 3823, fell $70, then swings of $40 all day.
12-08|BF|Tight range all day, 3757-3795. One spike above at 16:35 failed, and price eased lower.
12-09|BF|Calm until 21:00 (Fed decision day), then down $65 and up $130 within 2 hours.
12-10|DN|Gave back the Fed rally in Asia, sideways in London. A 15:30 spike failed, then it fell $120.
12-11|RV|Kept falling in Asia, then rallied $90 into London. NY dropped $50 and recovered.
12-14|DN|Failed at Friday's high, eased lower. Bounced into NY, then sold off $60.
12-15|BF|Up in Asia, flat in London, NY flushed $35 and climbed back to a new high.
12-16|DN|Slow fall all day to 3613. Turned up from 20:45.
12-17|BF|Flat most of the day. NY dipped, then rallied $55.
12-18|DN|Fell from Asia on, with sharp drops at 11:00 and 15:30. Recovered half in the evening."""


def main():
    rd = {}
    for l in READ.splitlines():
        a, k, s = l.split("|"); rd[a] = ({"UP": UP, "DN": DN, "BF": BF, "RV": RV}[k], s)
    notes = {int(m[1]): m[2] for m in re.finditer(r"^\| (\d+) \| [^|]+ \| (.+) \|$", open(os.path.join(f.b.ROOT, "journal", "notes.md")).read(), re.M)}
    sk = {}
    for s in load():
        if not s["taken"]: sk.setdefault(s["day"], []).append(s)
    L = ["# Day journal", "", "Every trading day from 28 Sep to 18 Dec, read from the 5M chart. Times are SAST. Charts are in `journal/days/`.", "",
         "- **Trend up / Trend down:** mostly one way. **Back and forth:** turns at both ends. **Reversal:** a big move that was undone.",
         "- The day type is my read **after** the day was over. You can't know it for sure in the morning.",
         "- \"EA passed on\" = signals the EA saw but did not trade, and what they would have made with the normal SL and TP.", ""]
    kind = {}; month = None
    for q in D.build():
        k, s = rd[f"{q['d']:%m-%d}"]
        if f"{q['d']:%B}" != month: month = f"{q['d']:%B}"; L += [f"## {month}", ""]
        L += [f"### {q['d']:%a} {q['d'].day} {q['d']:%b}: {k}", "", f"{s} Range ${q['r']:.0f}, net {q['cl'] - q['o']:+.0f}.", ""]
        for t in q["trades"]:
            g = t["sig"]; z = g["zt"] + S; side = "low" if t["d"] > 0 else "high"; o = t["o"] + S
            if t["setup"] == "MAIN": how = f"price went ${g['sweep']:.0f} past the {z.day} {z:%b %H:%M} swing {side} ({g['level']:.0f}) and closed back"
            else: how = f"price came back into the {z.day} {z:%b} 1H gap ({g['bot']:.0f}-{g['top']:.0f}) and closed out again"
            L.append(f"- **#{t['n_']} {o:%H:%M} {t['setup']} {'buy' if t['d'] > 0 else 'sell'}, {t['R']:+.1f}R.** Setup: {how}. {notes[t['n_']]}")
            if t["n_"] != 35: kind.setdefault((t["setup"], k), []).append(t["R"])
        x = sk.get(q["d"], [])
        if x: L.append("- EA passed on: " + "; ".join(f"{s['t'] + S:%H:%M} {s['setup']} {'buy' if s['d'] > 0 else 'sell'} {s['R']:+.1f}R ({'EA took no trade, reason unknown' if s['skip'] == '?' else s['skip']})" for s in x) + ".")
        if not q["trades"] and not x: L.append("- No setups.")
        L.append("")
    open(os.path.join(f.b.ROOT, "journal", "days.md"), "w").write("\n".join(L))
    from collections import Counter; print(Counter(v[0] for v in rd.values()))
    for a, v in sorted(kind.items()): print(a, len(v), sum(r > 0 for r in v), f"{sum(v):+.1f}")


if __name__ == "__main__": main()
