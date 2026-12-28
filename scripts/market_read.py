"""Market read per trade, written by hand from the 1H + 5M charts (scripts/read_sheets.py). Hindsight.
n: type | who was in control | what price was doing at the level | first sign it was working or failing | better entry | better management"""
TYPES = dict(A="Fast spike, snap back", B="Push runs out at the level", C="Steady move still going", D="Strong move resting", E="Tired move", F="Right idea, sweep not finished", G="News")
RAW = """
1|A|Buyers all day, but inside a bigger fall|One last push to 4176 to grab the stops above the old high|17:00: could not get back to the top, made a lower high|Same entry, or the lower high at 17:00|SL above the lower high once it formed, let part run
2|C|Sellers. The spike to 4220 was fully sold|Not a sweep. The slide just reached the next level|First candle closed near the SL|None until the lower highs stopped. They had not|Nothing to manage, it was gone in a minute
3|B|Sellers, but the drop stopped at 4139|Tested the same low twice and buyers held it|First candle closed +1R|Same entry, after the second low held|Hold part. The jump was very strong
4|C|Buyers. $25 up in half an hour|Resting after a strong jump, not failing|04:25: the dip held at 4151 and turned up|After a second push that fails. It never failed|At +1.4R the dip stopped making lows. Protect it there
5|A|Sellers for an hour, then buyers took it all back|A flush to 4133 to grab stops under the lows|04:15: first push away from the entry, no new low|Same entry|Higher lows all the way. Hold part under them
6|C|Buyers, straight after the flush|Climbing through the gap, not turning at it|04:45 to 05:00: closes above the entry and rising|None. No lower high ever formed|Get out when price closed higher at 05:00
7|C|Buyers. $50 up without a real pullback|Pushing at the top of the range|06:55: the dip stayed small and price came back up|After the 08:00 spike to 4197 failed|Small dip after a strong climb means buyers are still there
8|E|Sellers, but the $90 drop was already done|Going flat. Nobody was pushing any more|20:55: price drifting up, no new low for 3 hours|After a real bounce, not on the floor|Flat after 2 hours on a Friday is a reason to close
9|A|Sellers, short burst|Flush to 4124 under the old low, bought at once|07:10: up move, and the pullback held above the low|Same entry, or the pullback at 07:55|Hold part. It made higher lows after TP
10|D|Sellers|Small bounce in a fall|17:20: +1R within 15 minutes|Same entry|Gave it all back overnight. Take some at +1R, or SL to entry
11|C|Sellers. Stairs down since 02:15|Not a sweep. One more step down|04:55: bounce failed under the last step|After a break above 4154, the last lower high|Out when the bounce failed at 04:55
12|C|Sellers, slow and steady all morning|Drifting to the level without any panic|14:05: the bounce was slow and stopped at +1R|After a real flush. That came at 14:25|Weak bounce near a US session. Protect it at +1R
13|E|Buyers, off the crash low|Bouncing hard after a $50 crash|16:30: higher lows, price barely fell at all|After the bounce stalled near 4120 at 19:15|Out when it kept closing higher
14|F|Buyers, fresh jump|First stop on the way up|03:30: back above the entry, dip was small|Second high near 4143. That was trade #15|Out when the dip was bought
15|B|Buyers, but slowing down|Second high near 4143, no follow through|05:10: +1R, then a lower high at 06:10|Same entry|SL above the 06:10 lower high, hold part
16|D|Nobody. Choppy, $15 swings both ways|Bounce into the gap in a messy range|09:45: fall stopped at 4118, above the last low|The 10:25 retest at 4133|In a choppy range take profit at the range low
17|A|Nobody, then buyers spiked it|Poke to 4140 above the range, no follow through|First candle closed +0.4R and kept going|Same entry|Range low was the target. TP was good
18|A|Sellers, slow into the low|Dip to 4105 under the range low, bought at once|18:15: big green candle|Same entry|Hold part. The next day broke out of the range upward
19|A|Buyers, fast spike|Second poke above the range high, sold at once|First candle closed +0.5R|Same entry|Range trade. Full TP was right
20|D|Buyers. Big up move the day before|Calm dip into the gap, flushed and bought|15:05: strong candles up off the gap|Same entry|Clean trend, give it time. Hold over the slow part
21|C|Sellers. Lower highs since 04:00|Sliding from the top at an even pace|08:15: the bounce was gone, back at the entry|After a break above 4193, the bounce high|Bounce failed at 08:15. Out near entry
22|A|Buyers, $60 up overnight|Poke to 4162 out of a tight range, failed|05:30: +1R, back inside the range|Same entry|Bottom of the overnight range was the target
23|F|Sellers, short burst|Flushing for stops, but not done yet|15:15: broke the low of the entry candle|15:40, after the strong green candle. That was #24|Nothing to manage, 18 minutes
24|A|Buyers, very strong off the low|Flush to 4154, all bought back|17:20: gave back most of the rise in an hour|Same entry|Rise stalled at 4199, the old high. Take profit there
25|C|Sellers. Broke the day's low hard|Break down, not a sweep|16:10: fell back to the low, no buyers|After a break above 4155|Out when the first bounce failed
26|C|Sellers, now flat and heavy|Sitting on the level with no bounce|Six candles, never above the entry|None. Buyers never showed up|Out after 30 minutes with no push
27|A|Sellers on 1H, a buyer spike against them|Spike to 4155, no follow through|16:50: +1R, after one failed retest|Same entry|Hold part. Selling with the bigger move
28|B|Nobody. Range 4122 to 4141|Top of the range, tested five times|17:25: high held again|Near 4140, on any retest|Hold while 4142 holds. It never broke
29|A|Sellers, sudden news-like drop|Flush under the range low, all bought back|21:15: higher lows, no retest|Same entry|Top of the range at 4141 was the real target
30|D|Sellers. Broke down that morning|$35 bounce back into the gap|09:15: second try up made a lower high|The lower high at 09:15|SL above the lower high, hold part. It fell all of the next day
31|C|Buyers, small base after a big fall|Dipping inside a base, not rejecting a high|09:30: turned straight up from the entry|Near 4020, the top of the base|Out when it held 4003 and turned
32|A|Sellers, then a violent snap back|Flush to 3989, bought back|16:50: +1R|Same entry|Slow after that. The second low at 3989 next day held, so stay
33|D|Buyers on 1H, $30 bounce into the gap|Second lower high under 4070|14:25: second push failed at 4060|The 4060 retest at 14:25|News risk at 20:00. Taking the TP was right
34|C|Sellers. Lower highs since 14:20|Slow drop, weak sideways bounce|17:40: could not get above 4047|After a break above 4047|Out when the bounce stalled
36|C|Sellers. Lower highs from 4069|Climbed back to the old floor and got rejected there|First candle turned down from 4037|After a break above 4046|Out on the first rejection
37|C|Sellers for two days|A small bounce in a clear fall|11:30: bounce faded under 4000|None. The trend was down|Take the +0.7R bounce or get to entry
38|G|Buyers all morning|Break up out of a base|11:20: top at 4081, then lower highs until the news|Same entry|Lower highs for 4 hours, news at 15:30. Close before it
39|C|Buyers. $50 up without a pause|Breaking out, not sweeping|Never fell away from the entry|After 04:10, when it stalled at 4134|Nothing to manage, 2 minutes
40|E|Buyers, but the $75 run was done|Resting at the top of the old range|06:40: could not break the high, lower high|Near 4090, a real pullback|Out when 4133 was rejected at 06:40
41|F|Buyers, $35 jump|Middle of the jump, not the end|21:55: pushed back above the entry|After the 4148 high held. That was #42|Out on the push back up
42|B|Buyers, out of steam|High at 4148 held three times|01:10: third try failed lower|Same entry, or 4146 at 01:10|SL above 4148, hold part. It fell more than $100
43|C|Sellers. $25 in one candle, then more|Breakdown|First candle closed at -0.7R|None. No buyers at all|Nothing to manage, 19 minutes
44|G|Sellers, after US inflation|Small rest after a $35 news drop|16:00: bounce flat at 4058, no push|After a break above 4064|Out when it went flat for 30 minutes
45|F|Sellers on 1H, bounce still climbing|Rising steadily into the gap|12:40: no turn yet, still higher lows|13:05, when it turned down at 3955|The SL sat right at the turning point
46|E|Sellers, $100 already done|Flat bounce on the floor|18:55: new high of the bounce|After a big bounce. That was #47|Out when the bounce made a higher high
47|D|Sellers on 1H|$60 bounce from the low, stopped in the gap|07:45: sharp drop out of the bounce|Same entry, or 3922 at 05:40|SL above 3923 after 07:45, hold part
48|B|Sellers, but the 3872 area kept holding|Third dip under the same low, bought|First candle closed +1R|Same entry|Range, so take profit at the middle. TP was right
49|A|Sellers. Monday drop of $35|Half bought back, not all|04:45: failed at 3888, under the start of the drop|After it got back above 3895|Lower high at 3888. Get to entry there
50|D|Sellers on 1H, slow drift up|Small gap touched and turned|11:15: +0.6R at once|Same entry|Small target, quick trade
51|F|Buyers, in the middle of a spike|Still going up when the EA sold|The next candle made a new high|17:05, after the high at 3887 failed|Nothing to manage, 3 minutes
52|A|Sellers, one sharp candle|Flush to 3837 at the bottom of the range|16:00: strong candles, no retest|Same entry|Top of the range at 3870 to 3890 was the real target
53|A|Sellers on 1H, a buyer spike against them|Spike to 3891 above the range, fully sold|19:20: retest stopped at the entry|Same entry, or the 19:20 retest|SL to 3875 after the retest, hold part. The range broke down next
54|D|Sellers, very clear|Two-hour rest under the gap, 3692 tested twice|19:40: turned down at the same price again|Same entry|SL above 3692, hold part. Biggest runner of all
55|F|Sellers, slowly losing power|Stops under the low were not taken yet|09:15: gave back the first push|10:35, after the deeper dip. That was #56|Out when it fell back under the entry
56|A|Sellers, last push|Deeper dip to 3607, bought straight back|First candle closed +1.2R|Same entry|SL under 3615 once it held, hold part
57|A|Sellers on 1H|Spike to 3575 over two old highs, sold|05:05: retest made a lower high|Same entry, or 3560 at 05:05|SL above 3561 after the retest, hold part
58|D|Sellers|Three-hour rest after a drop|11:00: test of 3540 failed|3540 at 11:00|Hold while the lower high holds
59|E|Buyers were done. Two tops at 3705|Falling out of the double top|05:15: could not get back above 3678|None for buys. It was a sell|Out when 3678 was rejected
60|C|Buyers, $50 up from 3587|Resting near the high|08:00: dip held above the 05:40 base|After a high that fails to break. That came later|Dip ended at +1.6R. Protect it
61|F|Buyers, slow climb|High near 3670, stops above not taken yet|14:10: back above the entry|14:40, after the 14:30 wick to 3678 failed|Out at 14:10, then sell the wick
62|E|Nobody. Sitting on 3640|Low tested four times and held|03:40: closed above the small range|Near 3660, the top of the range|Out on the close above the range
63|B|Buyers, slowing down|Three tries near 3679, each one lower|05:55: lower high at 3675|3675 at 05:55|Range low was the target. TP was right
64|C|Sellers. Lower highs since 03:05|Falling through the gap|04:35: closed at -0.6R with no bounce|None. Next buyers were $80 lower|Out when the gap gave no reaction
65|C|Sellers. $100 down with no bounce|Resting sideways, then lower|08:40: could not get above 3654|After a break above 3654|Out when the rest broke down
66|F|Sellers, getting tired|Dip to 3631, but one more was coming|09:30: gave back +1R|10:10, after 3630 held twice|Out at entry when the first jump failed
67|G|Nobody. Everyone waiting for US jobs|Drifting inside a base|15:30: news|None. Too close to the news|Was +1.1R at 15:10. Close before 15:30
68|A|Buyers into a spike high|Spike to 3795 over the old high, sold|03:00: fall stopped at 3761 and came all the way back|Same entry|Reached near the range low twice. Take profit there
69|A|Nobody, then a fast buyer spike|Wick to 3801 at the top of the range, sold|17:00: second try stopped lower at 3791|Same entry, or 3790 at 17:00|SL above 3791 after that, hold part
70|B|Sellers, slowing down|Dip to 3675, then a higher low at 3679|13:35: broke above the small range|3680 at 13:00|SL under 3679, target the old high near 3715
71|C|Buyers. Breaking out over 3683|Breaking the high, not turning|First candle closed at -0.8R|After 3700 failed. It did not|Nothing to manage, 18 minutes
72|B|Buyers, up $50 since 16:00|Stopped at 3726, under the old highs|22:05: second try stopped lower at 3723|Same entry, or 3722 at 22:05|SL above 3723 after 22:05, hold part. It fell $100
73|B|Same as #72|Same as #72|22:05: same lower high|Same trade as #72|Same as #72. Only one of the two was needed
74|E|Sellers were done. Low held twice at 3615|Back down to the same low|20:10: 3615 held again, no new low|None at the floor|Take profit when 3615 held at +1.2R
75|C|Buyers. $30 up from the double low|Climbing through the gap|22:15: went back above the entry|None. The market had turned up|Out at 22:15. The turn was already clear from #74
76|B|Sellers, short burst|Two dips near 3661, second one held|17:15: strong candle off the second low|3663 at 17:05, after the second low|SL under 3661, hold part
77|C|Sellers. $20 in minutes|Break down, weak bounce|11:30: no candle above the entry|After a break above 3656|Out after 30 minutes with no push
78|B|Buyers on the day, stalled at 3663|High held, slow evening|22:55: fall got slow, only hours left on Friday|Same entry|Was +2.2R late on Friday. Take it before the weekend
79|B|Sellers, $45 down, then stopped|Low at 3644 tested twice|05:35: +1R, buyers in control|Same entry|Old support at 3670 was the target. TP was good
80|C|Buyers, off the double low|Climbing into the gap|06:30: higher low, new push up|3670 at 06:50, when the push failed|Out at 06:30. Its own buy was winning
81|C|Sellers. Lower highs since 06:50|Slow slide, weak bounce|11:55: bounce stopped at 3652|After a break above 3654|Weak bounce in a slide. Take it at +1.6R
82|D|Sellers, clear fall|Bounce to the gap, high at 3613 sold|08:15: straight down|Same entry|Small SL, quick trade. Part could run to the low
83|B|Buyers, after a jump from 3568|Second try stopped lower, near 3616|The lower high itself|Same entry|SL above the lower high, target the low at 3568
84|C|Buyers, climbing all night|First rest near 3635|Best was only +0.4R before it turned up|After a high that fails. It went to 3662|Out when it would not fall
"""
READ = {int(p[0]): p[1:] for p in (l.split("|") for l in RAW.strip().splitlines())}; READ[35] = ["C"] + READ[34][1:]
assert sorted(READ) == list(range(1, 85)) and all(len(v) == 6 for v in READ.values())
if __name__ == "__main__":
    import sys; sys.path.insert(0, "scripts"); import story as S, bisect
    T = S.trades()
    for k, nm in TYPES.items():
        v = [n for n in T if READ[n][0] == k and n != 35]; w = [n for n in v if T[n]["r"] > 0]; print(f"{nm:32s} {len(v):3d} trades {len(w):3d} won {sum(T[n]['r'] for n in v):+.1f}R")
    # reaction in the first 30 minutes
    g = {}
    for n, q in T.items():
        if not q["ok"] or n == 35: continue
        d, e = q["d"], q["e"]; R = abs(e - q["sl"]); i = bisect.bisect_left(S.ct, q["o"] - S.Z); j = bisect.bisect_right(S.ct, q["z"] - S.Z) - 1; c = S.C[i:min(j, i + 5) + 1]; b = max(((x[2] if d > 0 else x[3]) - e) * d / R for x in c)
        g.setdefault("half R in our favour within 30 min" if b >= .5 else "not", []).append(q["r"])
    for k, v in g.items(): print(k, len(v), "won", sum(r > 0 for r in v), f"{sum(v):+.1f}R")
