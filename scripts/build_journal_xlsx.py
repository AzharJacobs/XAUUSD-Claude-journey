"""ZoneSweep trades in the layout of Azhar's 'Journal' tab. Facts from candles and the MT5 audit; reading and calls written by hand (hindsight)."""
import sys, re; sys.path.insert(0, "scripts")
from datetime import timedelta as TD
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
from chart_notes import W
import story
T = story.trades()
W[35] = W[34]
W[78] = ("Falling since 3713, late bounce", "Climbed from 3628 all afternoon to 3662, then stalled on Friday evening", "Yes", "", "Good read at first. Held over the weekend, then Monday opened with a climb straight into the SL", "")
W[79] = ("Gave back a night rally to 3690", "Dipped to 3644 twice, second low held, came back over the level", "Yes", "", "Double low held and buyers came in fast", "")
W[80] = ("Bouncing off 3644", "Price rising into the gap while the EA's own buy (#79) was winning", "No", "", "Sold into the bounce its own buy was riding. One more push took the SL, then price fell", "")
W[81] = ("Drifting lower after failing at 3670", "Slow slide all morning, small dip under the low", "Partly", "", "Bounced nicely, then sellers came back and it broke down", "")
W[82] = ("Clear fall, about $60 down on the day", "Bounce to 3609 into the gap, stalled", "Yes", "", "Sold the bounce in a clear fall. Quick drop", "")
W[83] = ("Fall, then a fast jump from 3568", "Spiked to 3622, tried again lower near 3616, then turned", "Yes", "", "Second push failed. Slow at first, then the US data on 23 Dec pushed it down to TP", "")
W[84] = ("Strong climb from 3568", "Price climbing overnight, first pause near 3635", "No", "", "Sold the first pause of a strong climb. The climb went on to 3662", "")
CALL = {1:"TAKE, hold part",2:"SKIP. Price was still sliding",3:"TAKE, hold part",4:"SKIP. Fresh strong push, no failure yet",5:"TAKE, hold part",6:"SKIP. Against its own winning buy (#5)",7:"WAIT for a second push to fail",8:"SKIP. Move was finished, and a weekend was coming",9:"TAKE, hold part",10:"TAKE",11:"SKIP. Stair-step slide",12:"SKIP. Slow slide all morning",13:"SKIP. Price already bouncing hard",14:"WAIT for the second high (that was #15)",15:"TAKE, hold part",16:"TAKE, half off at +1R",17:"TAKE",18:"TAKE, hold part",19:"TAKE. Full TP was right, it never ran further",20:"TAKE",21:"SKIP. Lower highs all the way",22:"TAKE",23:"WAIT for a strong candle up",24:"TAKE, half off at +1R, out before the weekend",25:"SKIP. Hard fall, no push up",26:"SKIP. Same fall as #25",27:"TAKE, hold part",28:"TAKE",29:"TAKE, hold part",30:"TAKE, hold part",31:"SKIP. Entry too far from the wick",32:"TAKE",33:"TAKE. Full TP was right, the Fed spike reversed",34:"SKIP. Weak bounce",35:"DUPLICATE of #34. Two copies of the EA were running",36:"SKIP. Bought the top of a slow bounce",37:"SKIP. Clear two-day fall",38:"TAKE, half off at +1R, protect before US jobs",39:"SKIP. Push with no pause",40:"SKIP. Late, at the top of a long run",41:"WAIT for the stall (that was #42)",42:"TAKE, hold part",43:"SKIP. Hard fall, no bounce",44:"SKIP. 15 minutes after US inflation",45:"WAIT for the bounce to turn",46:"SKIP. Late, after a $100 fall",47:"TAKE",48:"TAKE",49:"TAKE, half off at +1R",50:"TAKE, hold part",51:"WAIT for the spike to finish",52:"TAKE, hold part",53:"TAKE, hold part",54:"TAKE, hold part",55:"WAIT for the deeper sweep (that was #56)",56:"TAKE, hold part",57:"TAKE, hold part",58:"TAKE",59:"SKIP. Buying a double top",60:"SKIP. Strong climb, first pause",61:"WAIT for the last spike to fail",62:"SKIP. Selling on top of a low that holds",63:"TAKE. Full TP was right, it turned soon after",64:"SKIP. Falling straight into the gap",65:"SKIP. A pause, not a turn",66:"WAIT for a second low that holds",67:"SKIP. Two hours before US jobs",68:"TAKE, half off at +1.3R",69:"TAKE",70:"TAKE",71:"SKIP. Push with no pause",72:"TAKE, hold part",73:"TAKE, but it is the same trade as #72 (double risk)",74:"SKIP. Selling on top of a low that holds",75:"SKIP. Sold into the turn, right after #74 lost",76:"TAKE, hold part",77:"SKIP. Sharp drop, no push up",78:"TAKE, half off at +1.3R, out before the weekend",79:"TAKE",80:"SKIP. Against its own winning buy (#79)",81:"TAKE, half off at +1.3R",82:"TAKE, hold part",83:"TAKE",84:"SKIP. Strong climb, first pause"}
# zones missing in the EA log: nearest untouched 1H swing that fits the entry and the SL
for n in (78, 81):
    q = T[n]; d = q["d"]; c = [s for s in story.SW if s[3] == -d and s[0] <= q["o"] - story.Z and TD(0) < q["o"] - story.Z - s[1] <= TD(hours=120) and (q["e"] - s[2]) * d > -.3 and (s[2] - (q["sl"] + d)) * d >= 2.6]
    c.sort(key=lambda s: abs(q["e"] - s[2])); print(n, [(round(s[2], 2), s[1] + story.Z) for s in c[:4]])
    if c: q["zone"] = (c[0][2],); q["zt"] = c[0][1] + story.Z; q["est"] = True
hm = lambda t, o: t.strftime("%H:%M") if t.date() == o.date() else t.strftime("%d %b %H:%M").lstrip("0"); p = lambda v: f"{v:,.1f}"
def why(q):
    m, b, *_ = W[q["n"]]; d = q["d"]; z = q["zt"]; w = z.strftime("%d %b %H:%M").lstrip("0")
    s = f"1H swing {'low' if d > 0 else 'high'} from {w}" if q["su"] == "MAIN" else f"1H gap from {w}, with the 4H trend"
    return s + (" (worked out from candles, not in the EA log)" if q.get("est") else "") + f". {m}. {b}."
def what(q):
    n, o, d = q["n"], q["o"], q["d"]; y = W[n][4]; win = q["r"] > 0
    if n == 83: return f"Filled 3,602.4. {y}. At worst 0.6R against. TP 3,571.7 hit 23 Dec 17:18, just before the low at 3,568. Lesson: a failed second push is a good sell."
    if n == 84: return f"Filled 3,628.6. Best only +0.4R. {y}. SL 3,636.2 hit 05:58. Lesson: do not sell the first pause of a strong climb."
    s = f"Filled {p(q['e'])}. "
    if win:
        s += (f"Went {q['worst']:.1f}R against first ({p(q['wp'])} at {hm(q['wt'], o)}). " if q["worst"] >= .45 else "Hardly went against us. ") + f"{y}. TP {p(q['tp'])} hit {hm(q['z'], o)}. "
        x = q["run"] or 0; s += f"Price then ran on to {p(q['runp'])} ({hm(q['runt'], o)}), +{x:.1f}R from entry, without coming back to entry." if x > q["r"] + .7 else "Not much more after TP."
    else:
        s += (f"Best +{q['best']:.1f}R ({p(q['bp'])} at {hm(q['bt'], o)}). " if q["best"] >= .25 else "Never really in profit. ") + f"{y}. SL {p(q['sl'])} hit {hm(q['z'], o)}{' (slipped on the jobs spike)' if n == 38 else ''}. "
        s += f"Price reached the TP later, {hm(q['tph'], o)}." if q["tph"] else "Price did not reach the TP before the candles I have run out (22 Dec 10:05)." if n == 81 else "Price did not reach the TP in the next 24 hours of trading."
    nx = W[n][5]; return s + (f" Lesson: {nx[0].lower() + nx[1:] if not nx.startswith(('US', 'TP')) else nx}." if nx else {78: " Lesson: bank some and do not hold over the weekend.", 80: " Lesson: do not trade against your own open winner.", 81: " Lesson: bank some in a falling market."}.get(n, ""))
wb = Workbook(); s = wb.active; s.title = "Journal"
HD = ["Date", "Time (SAST)", "Index", "Setup", "Direction", "Zone", "Why this zone", "Entry", "SL", "TP1", "TP2", "Risk (pts)", "Status", "Result (R)", "What happened", "Trader's call (hindsight)"]
A = lambda **k: Font(name="Arial", size=10, **k); wr = Alignment(vertical="top", wrap_text=True); tp = Alignment(vertical="top")
for i, h in enumerate(HD, 1): c = s.cell(1, i, h); c.font = A(); c.fill = PatternFill("solid", fgColor="F3F3F3"); c.alignment = wr
for k, w in zip("ABCDEFGHIJKLMNOP", (11.2, 10.9, 9.6, 13.6, 9, 15, 44, 9.5, 9.5, 9.5, 9.5, 8.9, 10.6, 9.1, 62, 30)): s.column_dimensions[k].width = w
for r, n in enumerate(sorted(T), 2):
    q = T[n]; z = q["zone"]
    row = [q["o"].replace(hour=0, minute=0), q["o"].time(), "XAUUSD", f"{q['su']} #{n}", "Buy" if q["d"] > 0 else "Sell", p(z[0]) if len(z) == 1 else f"{p(min(z))}-{p(max(z))}", why(q), q["e"], q["sl"], q["tp"], q["tp2"], f'=IF(OR(H{r}="",I{r}=""),"",ABS(H{r}-I{r}))', "Won" if q["r"] > 0 else "Lost", q["r"], what(q), CALL[n]]
    for i, v in enumerate(row, 1): c = s.cell(r, i, v); c.font = A(); c.alignment = wr if i in (4, 6, 7, 15, 16) else tp
    s.cell(r, 1).number_format = "ddd d mmm"; s.cell(r, 2).number_format = "hh:mm"; s.cell(r, 14).number_format = "+0.0;-0.0;0.0"
    for i in (8, 9, 10, 11, 12): s.cell(r, i).number_format = "#,##0.0"
    s.row_dimensions[r].height = max(-(-len(row[6]) * 1.1 // 44), -(-len(row[14]) * 1.1 // 62), -(-len(row[15]) * 1.1 // 30)) * 13 + 5
R = f"{len(T) + 1}"
for rg, m in ((f"M2:M{R}", {"Won": "91D68B", "Lost": "F4ABAB", "Breakeven": "FAB219", "Open": "9EC5F4"}), (f"E2:E{R}", {"Buy": "91D68B", "Sell": "F4ABAB"}), (f"C2:C{R}", {"XAUUSD": "FFE08A"})):
    for k, col in m.items(): s.conditional_formatting.add(rg, CellIsRule(operator="equal", formula=[f'"{k}"'], fill=PatternFill("solid", bgColor=col)))
for rg, l in ((f"M2:M{R}", "Planned,Not triggered,Open,Won,Lost,Breakeven"), (f"E2:E{R}", "Buy,Sell")): v = DataValidation(type="list", formula1=f'"{l}"', allow_blank=True); v.add(rg); s.add_data_validation(v)
s.freeze_panes = "B2"; s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0; s.sheet_properties.pageSetUpPr = __import__("openpyxl").worksheet.properties.PageSetupProperties(fitToPage=True); s.print_title_rows = "1:1"
wb.save("journal/ZoneSweep journal.xlsx")
if __name__ == "__main__":
    w = [q for q in T.values() if q["r"] > 0 and q["ok"]]; x = sorted(q["run"] or 0 for q in w); print("winners", len(w), "median run", x[len(x) // 2], "ran past TP by 0.7R+", sum((q["run"] or 0) > q["r"] + .7 for q in w))
    from collections import Counter; print(Counter(CALL[n].split()[0].strip(".,") for n in T), {k: round(sum(T[n]["r"] for n in T if CALL[n].startswith(k)), 1) for k in ("TAKE", "SKIP", "WAIT", "DUP")})
