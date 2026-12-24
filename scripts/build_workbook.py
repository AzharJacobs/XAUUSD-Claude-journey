import sys; sys.path.insert(0,"/home/claude/xauusd-claude-journey/scripts"); sys.path.insert(0,"/home/claude/wb")
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.drawing.image import Image
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.properties import PageSetupProperties
from chart_notes import *
import chart_facts
F=chart_facts.facts()
wb=Workbook(); INK="1F2937"; HEAD=PatternFill("solid",fgColor="1F3A5F"); BAND=PatternFill("solid",fgColor="E8EEF5")
f=lambda **k: Font(name="Arial",size=k.pop("size",10),color=k.pop("color",INK),**k)
line=Border(bottom=Side(style="thin",color="D5DBE3")); wrap=Alignment(wrap_text=True,vertical="top")
def sheet(name,title,sub,widths):
    s=wb.create_sheet(name); s.sheet_view.showGridLines=False
    for i,w in enumerate(widths): s.column_dimensions[chr(65+i)].width=w
    s["A1"]=title; s["A1"].font=f(size=16,bold=True); s["A2"]=sub; s["A2"].font=f(color="5B6675"); s.row_dimensions[1].height=26
    s.page_setup.orientation="landscape"; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0; s.sheet_properties.pageSetUpPr=PageSetupProperties(fitToPage=True); return s
def head(s,r,cols):
    for i,c in enumerate(cols): x=s.cell(r,i+1,c); x.font=f(bold=True,color="FFFFFF"); x.fill=HEAD; x.alignment=Alignment(wrap_text=True,vertical="center")
    s.row_dimensions[r].height=30
def lines(s,vals):   # row height from the longest wrapped cell
    n=1
    for i,v in enumerate(vals):
        w=s.column_dimensions[chr(65+i)].width; n=max(n,-(-len(str(v or ""))*1.12//w) if not str(v).startswith("=") else 1)
    return n*13.5+6
def row(s,r,vals,bold0=False,h=None):
    for i,v in enumerate(vals): x=s.cell(r,i+1,v); x.font=f(bold=bold0 and i==0); x.alignment=wrap; x.border=line
    s.row_dimensions[r].height=h or lines(s,vals)
def section(s,r,t): s.cell(r,1,t).font=f(size=12,bold=True); s.row_dimensions[r].height=24
wb.remove(wb.active)

LOSE=[(A,"Price was still pushing one way when the EA entered. A close back over the level was only a pause"),(B,"The reversal did come, but one more poke hit the SL first"),(L,"The move was already finished, or the entry was far from the turn"),(C,"The entry was good, but the profit was given back"),(N,"The US jobs report hit the SL after the trade had been in profit")]
WIN=[(S,"Price shot past the level and came straight back with strong candles"),(T,"Price tried again and failed, or sat at the high or low, before the entry"),(P,"FVG trades with the trend: a proper bounce or pause, then the trend carried on")]
rng=lambda c:f"Trades!${c}$5:${c}$80"
# ---- Report
s=sheet("Report","Gold trade review: what the charts show","ZoneSweepEA v1.3 demo trades, 29 Sep to 18 Dec 2026. Times are SAST. Every trade was read on its 1H and 5m chart.",[34,62,12,12,44])
section(s,4,"The main finding"); s["A5"]="The EA enters when one 5m candle closes back over a level. It does not check if price has actually turned. Most losers were taken while price was still pushing; most winners came after a fast spike and snap back, or after the move had stalled."
s.merge_cells("A5:E5"); s["A5"].alignment=wrap; s["A5"].font=f(size=11); s.row_dimensions[5].height=48
section(s,7,"Why trades lost"); head(s,8,["Reason","What it looks like","Trades","Share","Trade numbers"]); r=9
def grp(lst,r,tot):
    a=r
    for g,d in lst:
        ns=", ".join("#"+str(n) for n,v in W.items() if v[3]==g); row(s,r,[g,d,f'=COUNTIF({rng("K")},A{r})',f"=C{r}/C${a+len(lst)}",ns],True); s.cell(r,4).number_format="0%"; r+=1
    row(s,r,["Total","",f"=SUM(C{a}:C{r-1})","",""],True); s.cell(r,3).font=f(bold=True); return r+2
r=grp(LOSE,r,0); section(s,r,"Why trades won"); head(s,r+1,["Reason","What it looks like","Trades","Share","Trade numbers"]); r=grp(WIN,r+2,0)
section(s,r,"What I would change, in order"); head(s,r+1,["Change","Why","","","Watch out for"]); r+=2
for v in [("1. Wait for the turn","Before buying, want a push over the last small 5m high (or a higher low). Opposite for sells. Aimed at the biggest group of losers","","","Fast winners like #3, #18, #52 would be entered later, or missed"),
          ("2. Respect big US news","No new trades shortly before the jobs report, inflation or the Fed. Protect a trade that is in profit","","","#33 and #47 were open over news and still won"),
          ("3. Protect good profit","Take half off and move SL to entry once well in profit. #24, #49 and #68 gave everything back","","","Already tested: more wins, about the same money"),
          ("4. No late FVG trades","After a very big move, wait for a proper bounce or a long pause first, like #47, #54, #58","","","#10 and #50 were smaller bounces and still won")]:
    row(s,r,v,True); r+=1
r+=1; section(s,r,"How far to trust this"); r+=1
for t in ["I read the charts knowing how each trade ended, so the winners look more obvious here than they would live.","These are ideas from 76 demo trades. None of them is proven, and nothing has been changed in the EA.","An earlier test, waiting for price to break the signal candle, helped on the demo but not on Jan-Sep. Waiting for a real turn is stricter and still needs its own test.","Trade #35 is left out because it is a copy of #34. Results are rebuilt from the 5m candles, so they differ slightly from MT5."]:
    s.cell(r,1,"• "+t).font=f(); s.merge_cells(start_row=r,start_column=1,end_row=r,end_column=5); s.cell(r,1).alignment=wrap; s.row_dimensions[r].height=19 if len(t)<150 else 32; r+=1
# ---- Trades
cols=["#","Opened","Setup","Side","Result (R)","Win / Loss","1H picture","What price did before entry (5m)","Had price turned?","Why it won or lost","Group","What to look for next time","Best profit (R)","Past SL within 24h ($)","Reached TP within 24h after SL?","Big US news while open","Entry","SL","TP","Chart"]
s=sheet("Trades","Trade journal","One row per trade. Filter by Group or Setup. Click Chart to see the trade.",[6,14,8,8,9,9,24,36,11,42,24,34,9,9,16,20,10,10,10,9]); head(s,4,cols); s.row_dimensions[4].height=44
ns=list(W); CH={n:4+k*19 for k,n in enumerate(ns)}
for k,n in enumerate(ns):
    q=F[n]; m,b,t,g,y,x=W[n]; r=5+k
    row(s,r,[n,q["t"].replace(second=0),q["su"],"BUY" if q["d"]>0 else "SELL",round(q["r"],2),"WIN" if q["r"]>0 else "LOSS",m,b,t,y,g,x,round(max(0,q["best"]),1),round(q["far"],1) if q["far"] is not None else None,q["tph"].replace(second=0) if q["tph"] else ("No" if q["r"]<0 else None),", ".join(q["news"]) or None,round(q["e"],2),round(q["sl"],2),round(q["tp"],2),"Open"])
    s.row_dimensions[r].height=max(33,lines(s,["","","","","","",m,b,"",y,g,x]))
    for c,nf in ((2,"dd mmm hh:mm"),(5,"+0.00;-0.00"),(13,"0.0"),(14,"0.0"),(15,"dd mmm hh:mm"),(17,"0.00"),(18,"0.00"),(19,"0.00")): s.cell(r,c).number_format=nf
    for c in (15,): s.cell(r,c).alignment=Alignment(horizontal="left",vertical="top")
    z=s.cell(r,20); z.hyperlink=f"#Charts!A{CH[n]}"; z.font=f(color="1D4ED8",underline="single")
for w,c,b in (("WIN","166534","DCFCE7"),("LOSS","991B1B","FEE2E2")): s.conditional_formatting.add("F5:F80",FormulaRule(formula=[f'$F5="{w}"'],font=Font(color=c,bold=True),fill=PatternFill("solid",bgColor=b)))
s.freeze_panes="C5"; s.auto_filter.ref="A4:T80"; s.print_title_rows="4:4"
# ---- Patterns
s=sheet("Patterns","Patterns that repeat","Each one lists the trades that show it, and the ones that go against it.",[30,58,30,34,46]); head(s,4,["Pattern","What happens on the chart","Trades that show it","Trades that go against it","When I see it, I do this"])
for k,v in enumerate([
("Fast spike, instant snap back","Price shoots past a clear high or low, then strong candles take it straight back","#3, #17, #18, #19, #27, #29, #52, #53, #57, #69","#24, #68 (good entries that later gave it back)","Take it. This is the EA's best trade"),
("The second try wins","The first entry is stopped. Price makes one more push, stalls or snaps back, and the next entry wins","#14 then #15, #41 then #42, #55 then #56","#25 then #26, #65 then #66 (slides that never turned)","Skip the first pause. Take the second push once it fails"),
("One-way slide or climb","Small candles, lower highs all the way down (or higher lows up), hardly any bounce","#2, #11, #12, #21, #25, #26, #39, #43, #64, #65, #77","#15, #42 (won only after the move had stalled)","No trade against it until it breaks the last small high or low"),
("Selling the first pause of a strong push","Price has just moved fast, then rests for a few candles","#4, #14, #39, #41, #60, #71, #75","#27 (stalled for several candles first)","Wait for a second high that fails"),
("Late FVG after a huge move","The big move is done and price is already bouncing or sitting flat","#8, #13, #40, #46, #74","#54, #58 (long pause first), #47 (big bounce first)","Wait for a proper bounce or a long pause"),
("Selling on top of a low that holds","Price sits just above a low that has already held","#62, #67, #74","None among the winners","Skip it"),
("SL just touched, then TP","SL sits only $1 past the wick or gap, and one more poke takes it","#16 ($1.40), #45 ($0.10), #66 ($1.30), #51 ($2.70)","#37, #43, #59 (a wider SL would only have lost more)","Better timing first. A wider SL is a separate test"),
("Good profit given back","Reaches +1R or more, fades, then a full loss","#4, #12, #16, #24, #38, #49, #60, #66, #67, #68, #74","#1, #20, #30 kept going to TP","Half off and SL to entry is worth tracking"),
("Jobs report, inflation, Fed","One candle can jump past both SL and TP","#38, #67 (jobs report), #44 (bought 15 minutes after inflation)","#33 (Fed), #47 (producer prices) won","No new trade just before. Protect one in profit")]): row(s,5+k,v,True)
s.freeze_panes="B5"
# ---- EA rules
s=sheet("EA rules","The EA's rules against what the charts show","From the v1.3 code. MAIN = sweep and close back. FVG = 1H gap retest.",[32,48,62,36]); head(s,4,["Rule","What the EA does now","What the charts show","My view"])
for k,v in enumerate([
("Entry trigger (MAIN)","Enters when a 5m candle closes back over the 1H level","It cannot tell a pause from a turn. #65 and #77 closed back over the level while price was still falling","Biggest weakness. Add a check that price has turned"),
("Entry trigger (FVG)","Enters when a 5m candle closes back out of the gap, in the 4H trend","Good after a real bounce or pause (#47, #54). Poor straight after a huge move (#8, #46)","Keep, but avoid late entries"),
("How long it waits","Up to 6 hours after price reaches the level","Slow recoveries put the entry far from the wick (#31, #36). But #28 and #76 were slow and won","Look at how far the entry is from the wick, not only the time"),
("SL","$1 past the wick (MAIN), about $1 past the gap (FVG)","Tight, but most losers went far past it anyway","Leave for now"),
("TP","MAIN: $15 or 1.5 x SL, whichever is more. FVG: 2 x SL","Many winners reached it cleanly, and some ran much further (#53, #54, #57)","Leave for now"),
("Managing the trade","Nothing. It holds to SL or TP","#24, #49 and #68 went from good profit to a full loss","Track half off with SL to entry on paper"),
("News","No news filter","The jobs report ended #38 and #67. The EA bought 15 minutes after inflation in #44","Add a pause around big US news"),
("Taking another try","Can trade a new level after a loss","This helps: #15, #42 and #56 won straight after a stopped trade","Keep. Do not block trades after one loss")]): row(s,5+k,v,True)
# ---- Streaks
s=sheet("Losing streaks","Losing streaks, read on the chart","Runs of 4 or more losses in a row, in the order the trades closed.",[22,20,44,62,44]); head(s,4,["When","Trades","What gold was doing","Why the losses came together","What would have helped"])
for k,v in enumerate([
("7-8 Oct","#11, #12, #13, #14","Slid all day, crashed at 14:20, then bounced hard overnight","Bought the slide twice, then sold the bounce twice. On the wrong side of the move each time","Waiting for a turn. #15 came right after and won"),
("16-19 Oct","#23, #24, #25, #26","Topped near 4199 on Friday, then rolled over on Monday","#23 and #24 were fair trades. #25 and #26 bought the Monday fall with no bounce","Protecting #24 at +1.3R. Not buying the same fall twice"),
("29 Oct-9 Nov","#36, #37, #38, #39, #40, #41","Fell for two days, then a strong rise and a one-way jump on 9 Nov","Bought the fall twice, lost #38 to the jobs report, then sold two fast jumps and bought one top","Waiting for a turn, and closing #38 before the news. #42 came next and won"),
("10-12 Nov","#43, #44, #45, #46","Long, steady fall from about 4115 to 3850","Bought the fall twice. The two sells had the right direction, but sold weak bounces too early or too late","Not buying a strong fall. Waiting for a bigger bounce to sell"),
("30 Nov-3 Dec","#59, #60, #61, #62","Double top, drop, strong climb, drop, climb again","Kept trading against each new swing, before it had finished","Waiting for the swing to fail. #61 went to TP after hitting the SL"),
("4-8 Dec","#64, #65, #66, #67, #68","Morning slide, jobs report jump, then a tight range at the top","Three buys into the slide, one hit by the jobs report, one good sell that missed TP by under $1","A turn first, no trade before the news, banking some on #68")]): row(s,5+k,v,True)
n=12; s.cell(n,1,"Most of these losses were taken against a move that had not finished. Each streak ended with a winner taken after the move had stalled or snapped back: #15, #27, #42, #48, #63 and #69.").font=f(bold=True); s.merge_cells(start_row=n,start_column=1,end_row=n,end_column=5); s.cell(n,1).alignment=wrap; s.row_dimensions[n].height=34
# ---- Q&A
s=sheet("Q and A","Questions and answers","The short version of what the review found.",[46,110]); head(s,4,["Question","Answer"])
for k,v in enumerate([
("How does the EA enter?","MAIN: price sweeps a 1H high or low, then a 5m candle closes back over it. FVG: price returns to a 1H gap and closes back out in the direction of the 4H trend."),
("Why does it lose?","Mostly because it enters while price is still pushing. One candle closing back over a level is often just a pause."),
("What does a good trade look like?","A fast spike past a clear high or low and strong candles straight back. #18, #29 and #52 show it best."),
("Why do losses come in a row?","When gold moves one way for hours, it breaks several old levels. The EA trades against the move at each one."),
("Is the EA's idea wrong?","No. In 8 losers the reversal did come shortly after the SL. The idea is fine; the timing is the weak part."),
("Would a wider SL fix it?","Only for a few. #16, #45 and #66 missed by $1.40 or less. Most other losers went much further, so a wider SL would lose more."),
("Would half off and SL to entry help?","It protects trades like #24 and #68, but it also makes the winners smaller. In the test it gave more wins for about the same money."),
("Should it stop after a loss?","No. #15, #42 and #56 were winners taken right after a loss."),
("Does news matter?","Yes. The US jobs report ended two trades that had been in profit. The EA does not know when news is coming."),
("Buys or sells?","Neither is better by itself. What matters is whether price has turned."),
("What do we test first?","Waiting for the turn: a break of the last small 5m high or low before entering. It targets the biggest group of losers."),
("What must not break?","The fast snap-back winners. If waiting makes us miss #3, #18, #29 or #52, the rule is too strict.")]): row(s,5+k,v,True)
# ---- My plans
s=sheet("My plans","Claude's own paper plans","Written before the move, never changed afterwards. Paper only.",[14,34,44,44,50]); head(s,4,["Date","Plan","What happened","My mistake","What I do next time"])
for k,v in enumerate([
("22 Dec","A: sell a bounce to 3602 that closes back under 3600","No trade. The bounce went to 3622, so the SL would have been about $24 away. My limit is $15","None. The SL limit did its job","Keep the SL limit"),
("22 Dec","B: buy after a drop to 3580 and a 5m close back above 3589","No trade. Price took over an hour to come back, and it was inside the news window. An earlier buy at about 12:40 would have been stopped: -1R","I guessed 3580. There was no level there. The real level was 3589","Track both ways: my price, and $3 past the level. So far $3 past the level did worse (-1R against 0R)"),
("22 Dec","No plan: the 2 Dec low near 3571","Missed. Price dipped to 3568 at 15:00, then rose about $54 to 3622","I wrote the level down but made no plan for it. My news window also started at 15:00","Every level I write down gets a plan, or a reason why not"),
("23 Dec","Trade 1: buy at 3583 (16:35, entry 3586.9, SL 3576.45)","Lost, -1R. Got to about +0.5R, then a second drop hit the SL","None by the rules. Price dropped once more before the real turn at 3568","Log it. Rules stay the same for 20 trades"),
("23 Dec","Trade 2: sell at 3612 (20:05, entry 3605.1, SL 3611.8)","Lost, -1R. Got to about +0.5R, then the climb carried on","I sold a strong climb at its first pause, like the EA does","Log it each time and look again at 20 trades"),
("23 Dec","Buy at 3568 (18:20, entry about 3581.3)","Skipped. It would have made about +2.5R","I wrote the first target at 3583, almost on top of the entry","Check the target leaves at least 1R when I write the plan"),
("24 Dec","Trade 3: buy at 3643 (15:35, entry about 3645.3, SL about 3637.0)","Lost, -1R. Got to about +0.2R, then fell","Bought a slide from 3662 that had not ended","Stop using these rules. They also failed on old data. Judge the EA's signals instead")]): row(s,5+k,v,True)
# ---- Charts
s=sheet("Charts","Every trade on the chart","Left: 1H picture. Right: 5m trade. Red box = entry to SL, green box = entry to TP, dashed line = the EA's level. Very long trades are cut off on the right.",[10]+[11]*14)
for n in ns:
    r=CH[n]; s.cell(r,1,f"#{n}  {W[n][3]}").font=f(bold=True); b=s.cell(r,8,"Back to the journal"); b.hyperlink=f"#Trades!A{5+ns.index(n)}"; b.font=f(color="1D4ED8",underline="single")
    im=Image(f"ch/{n}.png"); im.height=im.height*1100/im.width; im.width=1100; s.add_image(im,f"A{r+1}")
ctr=Alignment(horizontal="center",vertical="top",wrap_text=True)
for s,cs,a,b in ((wb["Trades"],(1,2,3,4,5,6,9,13,14,15,17,18,19,20),4,80),(wb["Report"],(3,4),8,22)):
    for r in range(a,b+1):
        for c in cs: s.cell(r,c).alignment=ctr
wb.save("Gold trade review.xlsx")
