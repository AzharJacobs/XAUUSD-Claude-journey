"""Blind read, step 2: written from the cut-off charts, before any result was seen. Prices are $ from the EA's entry.
n | type | who is in control | what I see | order | SL | first target (half off, SL to entry) | second target
Order: now, limit x, stop x, none. Waiting orders live 6 hours. Dropped if price first hits the first target (limit) or the SL (stop).
Types A, B, D = I expect the EA's trade to work. C, E, F, G = I expect it to fail as entered."""
RAW = """
1|C|Sellers|Gap down, lower highs since 03:30, weak bounce|stop 6|-8.3|15|30
2|D|Buyers|$100 up, resting under the high|limit -12|-19|15|34
3|C|Buyers|Climbing $55 without a pause|stop -10|6|-26|-36
4|C|Buyers|Steady climb, still pushing|stop -9|4.6|-25|-36
5|F|Sellers on 1H, bounce still rising|Bounce has not turned yet|limit 6|16|-16|-40
6|A|Nobody|Poke over the range, stalled|now|7.2|-15|-28
7|C|Sellers|Sliding with lower highs|stop 5|-7|15|28
8|F|Buyers, off the low|Fresh jump, stops above not cleared|limit 6|15|-15|-40
9|F|Buyers on 1H, sharp drop now|Falling fast into the gap|limit -8|-18|20|31
10|A|Sellers, slow all day|Flush to -15 and bought back|now|-16.1|16|27
11|B|Buyers, slowing|Three tries at the same high|now|7|-15|-27
12|C|Sellers|$100 crash candle|none|0|0|0
13|D|Buyers|Resting after a climb, dip into the gap|limit -6|-18|18|34
14|C|Buyers|$55 jump, holding flat at the high|stop -6|11.3|-20|-35
15|A|Nobody|Wick over the range, snapped back|now|9.1|-15|-26
16|A|Sellers on 1H|Spike to 12, two red candles|now|13.5|-19|-30
17|A|Sellers, flat base|Flush to -11, strong candle back|now|-12|15|32
18|A|Buyers, fast|Spike to 16, given back|now|16.8|-12|-25
19|A|Sellers on 1H|Wick to 9 over the last high|now|10.3|-15|-30
20|D|Buyers, strong trend|Seven hours of rest, dip to the gap|now|-13.8|16|40
21|C|Sellers|Sliding since 16:00, no bounce|stop 5|-8.2|15|28
22|C|Sellers|Lower highs since 15:00|stop 10|-12|24|38
23|D|Buyers|Back at the highs, small dip|now|-19|15|38
24|F|Buyers|Strong push, high just above at 15|limit 8|18|-12|-30
25|C|Buyers|$65 up without a pause|stop -8|8|-24|-36
26|A|Sellers|Flush to -13, snapped back|now|-13.7|14|25
27|C|Sellers|Lower highs since the 52 spike|stop 6|-7.2|20|36
28|C|Sellers|$36 drop, weak base|stop 6|-7.2|20|33
29|A|Sellers|Flush to -13, strong candle back|now|-14.1|15|26
30|A|Nobody, choppy|Long wick to -17, bought|now|-18.8|17|27
31|D|Buyers on 1H|Dip into the gap, first green candle|now|-9|15|22
32|D|Buyers, strong trend|Resting, first real dip|now|-17.8|20|36
33|A|Nobody|Quick drop to the range floor|now|-6.5|15|28
34|F|Buyers|Still pushing up, no turn|limit 10|22|-15|-34
35|D|Sellers|Pause under the gap after a drop|now|10.2|-14|-28
36|D|Buyers|News jump, dip bought hard|now|-19.3|20|38
37|A|Buyers, fast|$50 spike, first red candle|now|13|-19|-40
38|A|Sellers|Flush to -22, all bought back|now|-23|24|34
39|A|Buyers, fast|$55 spike, four red candles|now|16.6|-20|-40
40|A|Buyers, fast|Spike to the old high, wick|now|10.7|-16|-30
41|C|Buyers|Strong trend, new push up|stop -14|5.3|-30|-40
42|E|Sellers, but $290 already done|Four hours flat at the low|limit 10|20|-14|-14
43|D|Buyers|$85 recovery, dip into the gap|now|-23.9|27|47
44|D|Buyers|Rally, slow dip to the gap|now|-9|16|16
45|A|Nobody|Gap down, slowly bought back|now|-19.8|17|29
46|G|Sellers|One huge red candle, news|stop 8|-12.4|20|33
47|B|Nobody|Two tops at 16, then a lower high|now|12|-14|-27
48|D|Sellers|Bounce into the gap in a fall|now|17.5|-20|-35
49|A|Sellers|Flush to -10, bought back|now|-10.9|14|27
50|A|Buyers, slow|Spike to 7, first red candle|now|8|-15|-28
51|D|Buyers|$110 jump, resting at the high|now|-15.5|17|31
52|F|Sellers|Waterfall, only one green candle|limit -10|-28|20|30
53|A|Sellers|Dip to -12, double low|now|-13.1|15|22
54|F|Buyers|Pushing straight up into the high|limit 5|14|-15|-35
55|C|Sellers|$80 down with lower highs|stop 12|-12.5|26|45
56|D|Sellers|Bounce into the gap, first red candle|now|8.1|-16|-38
57|B|Buyers, late Friday|Second try at the high|now|7.9|-15|-28
58|B|Buyers, stalled|High held for two hours, rolling over|now|11.9|-18|-25
59|G|Sellers|$50 crash candle this minute|none|0|0|0
60|G|Buyers|$100 straight up in an hour|none|0|0|0
"""
P = {int(v[0]): dict(ty=v[1], who=v[2], see=v[3], how=v[4].split()[0], at=float(v[4].split()[1]) if " " in v[4] else 0.0, sl=float(v[5]), t1=float(v[6]), t2=float(v[7])) for v in (l.split("|") for l in RAW.strip().splitlines())}
assert sorted(P) == list(range(1, 61))
