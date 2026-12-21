//+------------------------------------------------------------------+
//| ZoneSweepEA_v1_3.mq5                                              |
//| Setup 1 (MAIN): 1H swing zone -> sweep past it -> 5M close back   |
//|                 inside -> enter. SL beyond sweep wick.            |
//| Setup 2 (FVG) : 1H fair value gap after impulse -> price retraces |
//|                 into gap -> 5M close back out, with 4H trend.     |
//| Each setup has its own slot (max 1 open each).                    |
//| v1.3: FVG setup, weekly loss limit, TP >= 1.5x SL on main,         |
//|       full research logging (trades, signals, shadow outcomes of  |
//|       skipped signals, post-exit path, context, heartbeat).       |
//| Logs: Terminal\Common\Files\ZS13_<LIVE|TEST>_<symbol>_*.csv        |
//+------------------------------------------------------------------+
#property copyright "Sedrick"
#property version   "1.30"
#define EA_VER "1.3"
#include <Trade/Trade.mqh>

input group "Risk"
input double RiskUSD          = 10.0;   // Risk per trade in USD (auto x100 on USC cent accounts)
input double MaxSpread        = 0.60;   // Skip if spread (price units) is above this

input group "MAIN setup (sweep + reclaim)"
input bool   EnableMain       = true;
input double TP_Points        = 15.0;   // Take profit distance from entry
input double TP_MinRR         = 1.5;    // TP is at least this x SL distance (0 = off)
input double SweepMin         = 3.0;    // Price must push this far past the zone
input double SL_Buffer        = 1.0;    // SL this far beyond the wick (both setups)
input double MaxSL            = 25.0;   // Skip if SL would be wider than this (both setups)
input int    MaxWaitBarsM5    = 72;     // After touching zone, wait max this many 5M bars (6h)
input double MinDepartureATR  = 1.5;    // Zone must have pushed away >= this x avg 1H candle
input bool   SkipMajorSwing   = true;   // Skip the obvious big high/low (+-10 hours)
input int    ZoneLifeHours    = 120;    // Zone stays valid this long (5 days)
input long   MagicMain        = 260925;

input group "FVG setup (retest of 1H fair value gap)"
input bool   EnableFVG        = true;
input double FVG_ImpulseATR   = 1.0;    // Impulse candle body >= this x avg 1H candle
input double FVG_TP_RR        = 2.0;    // TP = this x SL distance
input double FVG_MinSL        = 3.0;    // Skip if SL tighter than this
input double FVG_FailPts      = 3.0;    // Gap is dead if a 5M candle closes this far through it
input int    FVG_LifeHours    = 48;     // Gap stays valid this long
input bool   FVG_TrendFilter  = true;   // Only trade in direction of 4H EMA50 trend
input long   MagicFVG         = 260926;

input group "Weekly loss limit (pauses new trades until Monday)"
input double WeeklyLossR      = 5.0;    // Pause after losing this many x RiskUSD in a week (0 = off)

input group "Safety stop (pauses new trades, open trades still run to SL/TP)"
input int    MaxLossStreak    = 15;     // Pause after this many losses in a row (0 = off)
input double MaxDrawdownUSD   = 200.0;  // Pause if EA is this many USD below its best (0 = off)
input bool   ResetSafetyStop  = false;  // Set true ONCE to clear a pause, then set back to false

input group "Other"
input bool   EnableLogs       = true;   // Write CSV logs

//+------------------------------------------------------------------+
struct Zone
{
   datetime t;  double lvl;  bool buy;  int state;  double ext;  int bars;
   double dep;  bool major;  int weak;   // weak: 0 ok, 1 weak departure, 2 major swing
};

struct Fvg
{
   datetime t, avail, exp;  bool buy;  double top, bot, imp;
   bool in;  double deep;  bool dead;  int bars;
};

struct Track
{
   ulong id;  int setup;  string sigid;  datetime ot;  bool buy;
   double req, entry, sl, tp, lots, spread, mfe, mae;
   datetime tmfe, tmae;  string zc, ctx;  bool restored;
};

struct Shadow
{
   string sigid, reason;  int setup;  bool buy;  datetime st;
   double e, sl, tp, risk, mfe, mae;
};

struct Post
{
   ulong id;  int setup;  bool buy;  datetime ct;  double px;  string why;
   double fav1, adv1, fav4, adv4;  int bars;
};

Zone     zones[];
Fvg      fvgs[];
Track    tracks[];
Shadow   shadows[];
Post     posts[];
CTrade   trade;
datetime lastM5 = 0, lastH1 = 0;
int      hEmaH4 = INVALID_HANDLE, hEmaH1 = INVALID_HANDLE;
double   hbSum = 0, hbMax = 0;  long hbN = 0;

#define ZC_HDR  "z_time,z_level_or_top,z_bot,z_strength_atr,z_age_h,z_major,sweep_or_depth_pts,bars_waited,candle_body_pct,candle_wick_pct,candle_range_pts"
#define CTX_HDR "hour,weekday,atr_h1,atr_m5,vol_ratio,day_range,trend_h4,trend_h1,dist_pdh,dist_pdl,news_mins,news_event,spread,other_setup_open,other_same_dir,week_pl_usd,loss_streak"

template<typename T>
void RemoveAt(T &arr[], int idx)
{
   int n = ArraySize(arr);
   for(int k = idx; k < n - 1; k++) arr[k] = arr[k + 1];
   ArrayResize(arr, n - 1);
}

//+------------------------------------------------------------------+
//| Small helpers                                                    |
//+------------------------------------------------------------------+
string D(double v, int n = 2) { return DoubleToString(v, n); }
string TS(datetime t)          { return TimeToString(t, TIME_DATE | TIME_MINUTES); }
string Blank(int fields)       { string s = ""; for(int i = 1; i < fields; i++) s += ","; return s; }
bool   IsCent()                { return AccountInfoString(ACCOUNT_CURRENCY) == "USC"; }
double RiskAcc()               { return IsCent() ? RiskUSD * 100.0 : RiskUSD; }
double ToUSD(double acc)       { return IsCent() ? acc / 100.0 : acc; }
long   MagicOf(int setup)      { return setup == 0 ? MagicMain : MagicFVG; }
string SetupName(int setup)    { return setup == 0 ? "MAIN" : "FVG"; }
double Spr()                   { return SymbolInfoDouble(_Symbol, SYMBOL_ASK) - SymbolInfoDouble(_Symbol, SYMBOL_BID); }
int    SetupOfMagic(long m)    { return m == MagicMain ? 0 : (m == MagicFVG ? 1 : -1); }

double AvgRange(ENUM_TIMEFRAMES tf, int from, int count)
{
   double s = 0; int n = 0;
   for(int k = from; k < from + count; k++)
   {
      double h = iHigh(_Symbol, tf, k), l = iLow(_Symbol, tf, k);
      if(h <= 0) break;
      s += h - l; n++;
   }
   return n > 0 ? s / n : 0;
}

int TrendOf(int handle, ENUM_TIMEFRAMES tf)
{
   double e[];
   if(handle == INVALID_HANDLE || CopyBuffer(handle, 0, 1, 1, e) != 1) return 0;
   double c = iClose(_Symbol, tf, 1);
   return c > e[0] ? 1 : (c < e[0] ? -1 : 0);
}

//+------------------------------------------------------------------+
//| Safety stop state (terminal global variables survive restarts)   |
//+------------------------------------------------------------------+
string GV(string k) { return "ZS13_" + (MQLInfoInteger(MQL_TESTER) ? "T_" : "L_") + _Symbol + "_" + IntegerToString(MagicMain) + "_" + k; }
double GGet(string k) { return GlobalVariableCheck(GV(k)) ? GlobalVariableGet(GV(k)) : 0.0; }
void   GSet(string k, double v) { GlobalVariableSet(GV(k), v); }
void   ResetSafety() { GSet("streak", 0); GSet("cum", 0); GSet("peak", 0); }

void SafetyOnClose(double profitAcc)
{
   double usd = ToUSD(profitAcc);
   double cum = GGet("cum") + usd;
   GSet("cum", cum);
   GSet("peak", MathMax(GGet("peak"), cum));
   GSet("streak", usd < 0 ? GGet("streak") + 1 : 0);
}

datetime WeekStart()
{
   datetime now = TimeCurrent();
   MqlDateTime dt; TimeToStruct(now, dt);
   int back = (dt.day_of_week + 6) % 7;                 // days since Monday
   return now - (dt.hour * 3600 + dt.min * 60 + dt.sec) - back * 86400;
}

double WeekPLAcc()   // closed P/L of both setups since Monday 00:00 (account currency)
{
   if(!HistorySelect(WeekStart(), TimeCurrent() + 60)) return 0;
   double s = 0;
   for(int i = HistoryDealsTotal() - 1; i >= 0; i--)
   {
      ulong dk = HistoryDealGetTicket(i);
      if(dk == 0 || HistoryDealGetString(dk, DEAL_SYMBOL) != _Symbol) continue;
      if(SetupOfMagic(HistoryDealGetInteger(dk, DEAL_MAGIC)) < 0) continue;
      long en = HistoryDealGetInteger(dk, DEAL_ENTRY);
      if(en != DEAL_ENTRY_OUT && en != DEAL_ENTRY_OUT_BY) continue;
      s += HistoryDealGetDouble(dk, DEAL_PROFIT) + HistoryDealGetDouble(dk, DEAL_COMMISSION) + HistoryDealGetDouble(dk, DEAL_SWAP);
   }
   return s;
}

bool Halted(string &why)
{
   double streak = GGet("streak"), dd = GGet("peak") - GGet("cum");
   if(MaxLossStreak > 0 && streak >= MaxLossStreak) { why = "loss streak " + IntegerToString((int)streak); return true; }
   if(MaxDrawdownUSD > 0 && dd >= MaxDrawdownUSD)   { why = "drawdown $" + D(dd, 0); return true; }
   return false;
}

bool WeeklyHalted()
{
   return WeeklyLossR > 0 && WeekPLAcc() <= -WeeklyLossR * RiskAcc();
}

//+------------------------------------------------------------------+
//| Logging                                                          |
//+------------------------------------------------------------------+
string Fname(string kind)
{
   return "ZS13_" + (MQLInfoInteger(MQL_TESTER) ? "TEST" : "LIVE") + "_" + _Symbol + "_" + kind + ".csv";
}

void LogLine(string kind, string header, string line)
{
   if(!EnableLogs) return;
   int h = FileOpen(Fname(kind), FILE_READ | FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON | FILE_SHARE_READ);
   if(h == INVALID_HANDLE) { Print("Log write failed (file open in Excel?) ", kind, " err=", GetLastError()); return; }
   if(FileSize(h) == 0) FileWriteString(h, header + "\r\n");
   FileSeek(h, 0, SEEK_END);
   FileWriteString(h, line + "\r\n");
   FileClose(h);
}

void LogEvent(string ev, string detail)
{
   StringReplace(detail, ",", ";");
   LogLine("events", "time,version,event,detail", TS(TimeCurrent()) + "," + EA_VER + "," + ev + "," + detail);
}

void NewsNear(datetime t, string &mins, string &name)
{
   mins = ""; name = "";
   if(MQLInfoInteger(MQL_TESTER)) { name = "n/a_tester"; return; }
   MqlCalendarValue v[];
   int n = CalendarValueHistory(v, t - 3 * 3600, t + 3 * 3600, NULL, "USD");
   double best = 1e9; string nm = "";
   for(int i = 0; i < n; i++)
   {
      MqlCalendarEvent ev;
      if(!CalendarEventById(v[i].event_id, ev)) continue;
      if(ev.importance != CALENDAR_IMPORTANCE_HIGH) continue;
      double m = (double)(v[i].time - t) / 60.0;
      if(MathAbs(m) < MathAbs(best)) { best = m; nm = ev.name; }
   }
   if(best < 1e8) { mins = D(best, 0); StringReplace(nm, ",", ";"); name = nm; }
}

int CountOpen(int setup, int &dir)
{
   int n = 0; dir = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0 || PositionGetString(POSITION_SYMBOL) != _Symbol) continue;
      if(PositionGetInteger(POSITION_MAGIC) != MagicOf(setup)) continue;
      n++;
      dir = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
   }
   return n;
}

// 17 context fields (CTX_HDR)
string Ctx(bool buy, int setup)
{
   datetime now = TimeCurrent();
   MqlDateTime dt; TimeToStruct(now, dt);
   double px    = buy ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double atrH1 = AvgRange(PERIOD_H1, 1, 24);
   double atrLg = AvgRange(PERIOD_H1, 1, 240);
   double atrM5 = AvgRange(PERIOD_M5, 1, 14);
   int    dir   = buy ? 1 : -1;
   string nm, nn; NewsNear(now, nm, nn);
   int odir = 0;
   int oth  = CountOpen(1 - setup, odir);
   return IntegerToString(dt.hour) + "," + IntegerToString(dt.day_of_week) + "," +
          D(atrH1) + "," + D(atrM5) + "," + D(atrLg > 0 ? atrH1 / atrLg : 0) + "," +
          D(iHigh(_Symbol, PERIOD_D1, 0) - iLow(_Symbol, PERIOD_D1, 0)) + "," +
          IntegerToString(TrendOf(hEmaH4, PERIOD_H4) * dir) + "," + IntegerToString(TrendOf(hEmaH1, PERIOD_H1) * dir) + "," +
          D(px - iHigh(_Symbol, PERIOD_D1, 1)) + "," + D(px - iLow(_Symbol, PERIOD_D1, 1)) + "," +
          nm + "," + nn + "," + D(Spr(), 3) + "," +
          IntegerToString(oth) + "," + (oth > 0 && odir == dir ? "1" : "0") + "," +
          D(ToUSD(WeekPLAcc())) + "," + IntegerToString((int)GGet("streak"));
}

// candle shape of the signal bar: body%, wick% (rejection side), range
string CandleCols(const MqlRates &b, bool buy)
{
   double rng = b.high - b.low;
   if(rng <= 0) return "0,0,0";
   double body = MathAbs(b.close - b.open);
   double wick = buy ? MathMin(b.open, b.close) - b.low : b.high - MathMax(b.open, b.close);
   return D(body / rng * 100, 0) + "," + D(wick / rng * 100, 0) + "," + D(rng);
}

void LogSignal(string sigid, datetime t, int setup, bool buy, string result,
               double entry, double sl, double tp, string zc, string ctx)
{
   string hdr = "sig_id,time,version,setup,dir,result,planned_entry,planned_sl,planned_tp,sl_pts,tp_pts," ZC_HDR "," CTX_HDR;
   string line = sigid + "," + TS(t) + "," + EA_VER + "," + SetupName(setup) + "," + (buy ? "BUY" : "SELL") + "," + result + "," +
                 D(entry, 3) + "," + D(sl, 3) + "," + D(tp, 3) + "," +
                 D(sl > 0 ? MathAbs(entry - sl) : 0) + "," + D(tp > 0 ? MathAbs(tp - entry) : 0) + "," + zc + "," + ctx;
   LogLine("signals", hdr, line);
}

//+------------------------------------------------------------------+
//| Shadow trades: virtual outcome of every skipped signal           |
//+------------------------------------------------------------------+
void AddShadow(string sigid, string reason, int setup, bool buy, datetime st, double e, double sl, double tp)
{
   double risk = buy ? e - sl : sl - e;
   if(risk <= 0) return;
   Shadow s;
   s.sigid = sigid; s.reason = reason; s.setup = setup; s.buy = buy; s.st = st;
   s.e = e; s.sl = sl; s.tp = tp; s.risk = risk; s.mfe = 0; s.mae = 0;
   int n = ArraySize(shadows); ArrayResize(shadows, n + 1); shadows[n] = s;
}

void WriteShadow(const Shadow &s, string outcome, double exitPx, datetime ct)
{
   double r = (s.buy ? exitPx - s.e : s.e - exitPx) / s.risk;
   string hdr = "sig_id,setup,dir,reason,signal_time,entry,sl,tp,sl_pts,outcome,R,mfe_pts,mae_pts,mins,close_time";
   string line = s.sigid + "," + SetupName(s.setup) + "," + (s.buy ? "BUY" : "SELL") + "," + s.reason + "," + TS(s.st) + "," +
                 D(s.e, 3) + "," + D(s.sl, 3) + "," + D(s.tp, 3) + "," + D(s.risk) + "," + outcome + "," + D(r) + "," +
                 D(s.mfe) + "," + D(s.mae) + "," + D((double)(ct - s.st) / 60.0, 0) + "," + TS(ct);
   LogLine("shadow", hdr, line);
}

void UpdateShadows(const MqlRates &b)
{
   double sp = b.spread * _Point;
   datetime ct = b.time + PeriodSeconds(PERIOD_M5);
   for(int i = ArraySize(shadows) - 1; i >= 0; i--)
   {
      if(b.time < shadows[i].st) continue;
      bool buy = shadows[i].buy;
      double hi = buy ? b.high : b.high + sp, lo = buy ? b.low : b.low + sp;
      double fav = buy ? hi - shadows[i].e : shadows[i].e - lo;
      double adv = buy ? shadows[i].e - lo : hi - shadows[i].e;
      bool hs = buy ? lo <= shadows[i].sl : hi >= shadows[i].sl;
      bool ht = buy ? hi >= shadows[i].tp : lo <= shadows[i].tp;
      shadows[i].mae = MathMax(shadows[i].mae, MathMin(adv, shadows[i].risk));
      if(!hs) shadows[i].mfe = MathMax(shadows[i].mfe, fav);
      if(hs)      { WriteShadow(shadows[i], "SL", shadows[i].sl, ct); RemoveAt(shadows, i); }
      else if(ht) { WriteShadow(shadows[i], "TP", shadows[i].tp, ct); RemoveAt(shadows, i); }
      else if(ct - shadows[i].st > 3 * 86400)
      { WriteShadow(shadows[i], "TIMEOUT", buy ? b.close : b.close + sp, ct); RemoveAt(shadows, i); }
   }
}

//+------------------------------------------------------------------+
//| Post-exit tracking: where price went 1h / 4h after a trade closed|
//+------------------------------------------------------------------+
void WritePost(const Post &p)
{
   string hdr = "position_id,setup,dir,exit_time,exit_price,exit_reason,fav_1h_pts,adv_1h_pts,fav_4h_pts,adv_4h_pts,bars_tracked";
   string line = IntegerToString((long)p.id) + "," + SetupName(p.setup) + "," + (p.buy ? "BUY" : "SELL") + "," + TS(p.ct) + "," +
                 D(p.px, 3) + "," + p.why + "," + D(p.fav1) + "," + D(p.adv1) + "," + D(p.fav4) + "," + D(p.adv4) + "," +
                 IntegerToString(p.bars);
   LogLine("postexit", hdr, line);
}

void UpdatePosts(const MqlRates &b)
{
   for(int i = ArraySize(posts) - 1; i >= 0; i--)
   {
      if(b.time + PeriodSeconds(PERIOD_M5) <= posts[i].ct) continue;
      posts[i].bars++;
      double fav = posts[i].buy ? b.high - posts[i].px : posts[i].px - b.low;
      double adv = posts[i].buy ? posts[i].px - b.low  : b.high - posts[i].px;
      posts[i].fav4 = MathMax(posts[i].fav4, fav); posts[i].adv4 = MathMax(posts[i].adv4, adv);
      if(posts[i].bars <= 12) { posts[i].fav1 = posts[i].fav4; posts[i].adv1 = posts[i].adv4; }
      if(posts[i].bars >= 48) { WritePost(posts[i]); RemoveAt(posts, i); }
   }
}

//+------------------------------------------------------------------+
int OnInit()
{
   trade.SetTypeFillingBySymbol(_Symbol);
   hEmaH4 = iMA(_Symbol, PERIOD_H4, 50, 0, MODE_EMA, PRICE_CLOSE);
   hEmaH1 = iMA(_Symbol, PERIOD_H1, 50, 0, MODE_EMA, PRICE_CLOSE);
   if(hEmaH4 == INVALID_HANDLE || hEmaH1 == INVALID_HANDLE) { Print("EMA handle failed"); return INIT_FAILED; }
   if(MagicMain == MagicFVG) { Print("MagicMain and MagicFVG must be different"); return INIT_PARAMETERS_INCORRECT; }

   if(ResetSafetyStop || MQLInfoInteger(MQL_TESTER)) ResetSafety();
   if(MQLInfoInteger(MQL_TESTER))
   {
      string kinds[] = {"trades", "signals", "shadow", "postexit", "events", "heartbeat"};
      for(int i = 0; i < ArraySize(kinds); i++) FileDelete(Fname(kinds[i]), FILE_COMMON);
   }

   // Re-attach any open EA positions (after restart)
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0 || PositionGetString(POSITION_SYMBOL) != _Symbol) continue;
      int setup = SetupOfMagic(PositionGetInteger(POSITION_MAGIC));
      if(setup < 0) continue;
      Track k;
      k.id = (ulong)PositionGetInteger(POSITION_IDENTIFIER); k.setup = setup; k.sigid = "";
      k.ot = (datetime)PositionGetInteger(POSITION_TIME);
      k.buy = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY;
      k.entry = PositionGetDouble(POSITION_PRICE_OPEN); k.req = k.entry;
      k.sl = PositionGetDouble(POSITION_SL); k.tp = PositionGetDouble(POSITION_TP);
      k.lots = PositionGetDouble(POSITION_VOLUME); k.spread = 0; k.mfe = 0; k.mae = 0;
      k.tmfe = k.ot; k.tmae = k.ot; k.zc = Blank(11); k.ctx = Blank(17); k.restored = true;
      int n = ArraySize(tracks); ArrayResize(tracks, n + 1); tracks[n] = k;
   }

   LogEvent("START", "acct=" + IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)) + " cur=" + AccountInfoString(ACCOUNT_CURRENCY) +
            " bal=" + D(AccountInfoDouble(ACCOUNT_BALANCE)) + " risk=" + D(RiskUSD) + " maxspread=" + D(MaxSpread) +
            " main=" + (EnableMain ? "on" : "off") + " tp=" + D(TP_Points) + " tpminrr=" + D(TP_MinRR) + " sweep=" + D(SweepMin) +
            " buf=" + D(SL_Buffer) + " maxsl=" + D(MaxSL) + " dep=" + D(MinDepartureATR) + " skipmajor=" + (SkipMajorSwing ? "1" : "0") +
            " fvg=" + (EnableFVG ? "on" : "off") + " imp=" + D(FVG_ImpulseATR) + " fvgrr=" + D(FVG_TP_RR) + " trend=" + (FVG_TrendFilter ? "1" : "0") +
            " weeklyR=" + D(WeeklyLossR) + " streak=" + IntegerToString(MaxLossStreak) + " maxdd=" + D(MaxDrawdownUSD) +
            " restored_positions=" + IntegerToString(ArraySize(tracks)));
   return INIT_SUCCEEDED;
}

void OnDeinit(const int reason)
{
   for(int i = ArraySize(posts) - 1; i >= 0; i--) WritePost(posts[i]);   // flush partial post-exit data
   LogEvent("STOP", "reason=" + IntegerToString(reason) + " open_shadows=" + IntegerToString(ArraySize(shadows)));
   if(hEmaH4 != INVALID_HANDLE) IndicatorRelease(hEmaH4);
   if(hEmaH1 != INVALID_HANDLE) IndicatorRelease(hEmaH1);
   Comment("");
}

//+------------------------------------------------------------------+
void OnTick()
{
   UpdateTracks();
   double sp = Spr(); hbSum += sp; hbN++; hbMax = MathMax(hbMax, sp);

   datetime cur = iTime(_Symbol, PERIOD_M5, 0);
   if(cur == 0 || cur == lastM5) return;          // run once per new 5M bar
   MqlRates r[];
   ArraySetAsSeries(r, true);
   if(CopyRates(_Symbol, PERIOD_M5, 1, 1, r) != 1) return;
   lastM5 = cur;
   MqlRates bar = r[0];

   UpdateShadows(bar);
   UpdatePosts(bar);

   RefreshZones(bar.time);
   for(int i = 0; i < ArraySize(zones); i++)
      if(zones[i].state < 2) StepZone(zones[i], bar, true);

   RefreshFvgs(bar.time);
   for(int i = 0; i < ArraySize(fvgs); i++)
      if(!fvgs[i].dead) StepFvg(fvgs[i], bar, true);

   Cleanup();
   Heartbeat();
   ShowStatus();
}

void ShowStatus()
{
   int zm = 0, zf = 0, dm = 0, df = 0;
   for(int i = 0; i < ArraySize(zones); i++) if(zones[i].state < 2 && zones[i].weak == 0) zm++;
   for(int i = 0; i < ArraySize(fvgs); i++)  if(!fvgs[i].dead) zf++;
   string why = "", st = "running";
   if(Halted(why)) st = "PAUSED (" + why + ") - review, then ResetSafetyStop=true";
   else if(WeeklyHalted()) st = "PAUSED (weekly loss limit) - resumes Monday";
   Comment("ZoneSweepEA v", EA_VER, " | ", st, " | main zones: ", zm, " | FVG gaps: ", zf,
           " | open main/FVG: ", CountOpen(0, dm), "/", CountOpen(1, df),
           " | week P/L $", D(ToUSD(WeekPLAcc())), " | EA P/L $", D(GGet("cum")), " | loss streak ", (int)GGet("streak"));
}

void Heartbeat()
{
   datetime h = iTime(_Symbol, PERIOD_H1, 0);
   if(h == lastH1) return;
   if(lastH1 != 0 && hbN > 0)
   {
      int zm = 0, zf = 0, dm = 0, df = 0;
      for(int i = 0; i < ArraySize(zones); i++) if(zones[i].state < 2 && zones[i].weak == 0) zm++;
      for(int i = 0; i < ArraySize(fvgs); i++)  if(!fvgs[i].dead) zf++;
      string why = "";
      string hdr = "hour,bid,spread_avg,spread_max,ticks,main_zones,fvg_gaps,open_main,open_fvg,balance,equity,week_pl_usd,paused";
      string line = TS(lastH1) + "," + D(SymbolInfoDouble(_Symbol, SYMBOL_BID), 3) + "," + D(hbSum / hbN, 3) + "," + D(hbMax, 3) + "," +
                    IntegerToString(hbN) + "," + IntegerToString(zm) + "," + IntegerToString(zf) + "," +
                    IntegerToString(CountOpen(0, dm)) + "," + IntegerToString(CountOpen(1, df)) + "," +
                    D(AccountInfoDouble(ACCOUNT_BALANCE)) + "," + D(AccountInfoDouble(ACCOUNT_EQUITY)) + "," +
                    D(ToUSD(WeekPLAcc())) + "," + (Halted(why) ? "SAFETY" : (WeeklyHalted() ? "WEEKLY" : "0"));
      LogLine("heartbeat", hdr, line);
   }
   lastH1 = h; hbSum = 0; hbMax = 0; hbN = 0;
}

//+------------------------------------------------------------------+
//| Track best / worst excursion (and when) of each open trade       |
//+------------------------------------------------------------------+
void UpdateTracks()
{
   double bid = SymbolInfoDouble(_Symbol, SYMBOL_BID), ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   datetime now = TimeCurrent();
   for(int i = 0; i < ArraySize(tracks); i++)
   {
      double px  = tracks[i].buy ? bid : ask;
      double fav = tracks[i].buy ? px - tracks[i].entry : tracks[i].entry - px;
      if(fav > tracks[i].mfe)  { tracks[i].mfe = fav;  tracks[i].tmfe = now; }
      if(-fav > tracks[i].mae) { tracks[i].mae = -fav; tracks[i].tmae = now; }
   }
}

//+------------------------------------------------------------------+
//| When a trade closes: trade log + safety + start post-exit track  |
//+------------------------------------------------------------------+
void OnTradeTransaction(const MqlTradeTransaction &t, const MqlTradeRequest &rq, const MqlTradeResult &rs)
{
   if(t.type != TRADE_TRANSACTION_DEAL_ADD) return;
   if(!HistoryDealSelect(t.deal)) return;
   long en = HistoryDealGetInteger(t.deal, DEAL_ENTRY);
   if(en != DEAL_ENTRY_OUT && en != DEAL_ENTRY_OUT_BY) return;
   if(HistoryDealGetString(t.deal, DEAL_SYMBOL) != _Symbol) return;
   int setup = SetupOfMagic(HistoryDealGetInteger(t.deal, DEAL_MAGIC));
   if(setup < 0) return;
   ulong pid = (ulong)HistoryDealGetInteger(t.deal, DEAL_POSITION_ID);

   double exitPx = HistoryDealGetDouble(t.deal, DEAL_PRICE);
   double profit = HistoryDealGetDouble(t.deal, DEAL_PROFIT) + HistoryDealGetDouble(t.deal, DEAL_COMMISSION)
                 + HistoryDealGetDouble(t.deal, DEAL_SWAP);
   long   rsn    = HistoryDealGetInteger(t.deal, DEAL_REASON);
   string why    = (rsn == DEAL_REASON_SL) ? "SL" : (rsn == DEAL_REASON_TP) ? "TP" : (rsn == DEAL_REASON_SO) ? "STOPOUT" : "OTHER";
   datetime ct   = (datetime)HistoryDealGetInteger(t.deal, DEAL_TIME);
   SafetyOnClose(profit);

   int idx = -1;
   for(int i = 0; i < ArraySize(tracks); i++) if(tracks[i].id == pid) { idx = i; break; }
   Track k;
   if(idx >= 0) k = tracks[idx];
   else
   {
      k.id = pid; k.setup = setup; k.sigid = ""; k.ot = 0; k.buy = HistoryDealGetInteger(t.deal, DEAL_TYPE) == DEAL_TYPE_SELL;
      k.req = 0; k.entry = 0; k.sl = 0; k.tp = 0; k.lots = HistoryDealGetDouble(t.deal, DEAL_VOLUME); k.spread = 0;
      k.mfe = 0; k.mae = 0; k.tmfe = 0; k.tmae = 0; k.zc = Blank(11); k.ctx = Blank(17); k.restored = true;
   }
   int dir      = k.buy ? 1 : -1;
   double slpts = MathAbs(k.entry - k.sl);
   double pts   = k.entry > 0 ? (exitPx - k.entry) * dir : 0;

   string hdr = "position_id,sig_id,setup,version,dir,open_time,close_time,mins_held,lots,requested,fill,slippage_pts,sl,tp,"
                "sl_pts,tp_pts,exit,exit_reason,result_pts,R,profit_usd,mfe_pts,mae_pts,mfe_R,mae_R,mins_to_mfe,mins_to_mae,"
                "spread_at_entry,restored," ZC_HDR "," CTX_HDR;
   string line = IntegerToString((long)pid) + "," + k.sigid + "," + SetupName(setup) + "," + EA_VER + "," + (k.buy ? "BUY" : "SELL") + "," +
                 (k.ot > 0 ? TS(k.ot) : "") + "," + TS(ct) + "," + D(k.ot > 0 ? (double)(ct - k.ot) / 60.0 : 0, 0) + "," +
                 D(k.lots) + "," + D(k.req, 3) + "," + D(k.entry, 3) + "," + D((k.entry - k.req) * dir) + "," +
                 D(k.sl, 3) + "," + D(k.tp, 3) + "," + D(slpts) + "," + D(MathAbs(k.tp - k.entry)) + "," +
                 D(exitPx, 3) + "," + why + "," + D(pts) + "," + D(slpts > 0 ? pts / slpts : 0) + "," + D(ToUSD(profit)) + "," +
                 D(k.mfe) + "," + D(k.mae) + "," + D(slpts > 0 ? k.mfe / slpts : 0) + "," + D(slpts > 0 ? k.mae / slpts : 0) + "," +
                 D(k.ot > 0 ? (double)(k.tmfe - k.ot) / 60.0 : 0, 0) + "," + D(k.ot > 0 ? (double)(k.tmae - k.ot) / 60.0 : 0, 0) + "," +
                 D(k.spread, 3) + "," + (k.restored ? "1" : "0") + "," + k.zc + "," + k.ctx;
   LogLine("trades", hdr, line);

   Post p;
   p.id = pid; p.setup = setup; p.buy = k.buy; p.ct = ct; p.px = exitPx; p.why = why;
   p.fav1 = 0; p.adv1 = 0; p.fav4 = 0; p.adv4 = 0; p.bars = 0;
   int n = ArraySize(posts); ArrayResize(posts, n + 1); posts[n] = p;

   if(idx >= 0) RemoveAt(tracks, idx);
}

//+------------------------------------------------------------------+
//| Signal handling (both setups)                                    |
//+------------------------------------------------------------------+
double TPDist(int setup, double dist)
{
   if(setup == 0) return TP_MinRR > 0 ? MathMax(TP_Points, TP_MinRR * dist) : TP_Points;
   return FVG_TP_RR * dist;
}

void SkipSignal(string sigid, datetime sigT, int setup, bool buy, string reason, double sl, string zc, string ctx)
{
   double price = buy ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double dist  = buy ? price - sl : sl - price;
   double tp    = dist > 0 ? (buy ? price + TPDist(setup, dist) : price - TPDist(setup, dist)) : 0;
   LogSignal(sigid, sigT, setup, buy, reason, price, sl, tp, zc, ctx);
   if(dist > 0) AddShadow(sigid, reason, setup, buy, sigT, price, sl, tp);
}

void HandleSignal(int setup, bool buy, double sl, datetime sigT, string zc, string preSkip)
{
   string sigid = SetupName(setup) + "_" + TimeToString(sigT, TIME_DATE | TIME_MINUTES) + "_" + (buy ? "B" : "S");
   StringReplace(sigid, ".", ""); StringReplace(sigid, ":", ""); StringReplace(sigid, " ", "_");
   string ctx = Ctx(buy, setup);
   if(preSkip != "") { SkipSignal(sigid, sigT, setup, buy, preSkip, sl, zc, ctx); return; }

   bool enabled = setup == 0 ? EnableMain : EnableFVG;
   string why = "";
   int odir = 0;
   if(!enabled)                     { SkipSignal(sigid, sigT, setup, buy, "SKIP_SETUP_DISABLED", sl, zc, ctx); return; }
   if(Halted(why))                  { SkipSignal(sigid, sigT, setup, buy, "SKIP_SAFETY_STOP", sl, zc, ctx); return; }
   if(WeeklyHalted())               { SkipSignal(sigid, sigT, setup, buy, "SKIP_WEEKLY_LIMIT", sl, zc, ctx); return; }
   if(CountOpen(setup, odir) >= 1)  { SkipSignal(sigid, sigT, setup, buy, "SKIP_TRADE_ALREADY_OPEN", sl, zc, ctx); return; }
   if(Spr() > MaxSpread)            { SkipSignal(sigid, sigT, setup, buy, "SKIP_SPREAD", sl, zc, ctx); return; }

   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK), bid = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double price = buy ? ask : bid;
   double dist  = buy ? price - sl : sl - price;
   double stopLvl = SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL) * _Point;
   if(dist <= 0 || dist < stopLvl)       { SkipSignal(sigid, sigT, setup, buy, "SKIP_PRICE_ALREADY_AT_SL", sl, zc, ctx); return; }
   if(dist > MaxSL)                      { SkipSignal(sigid, sigT, setup, buy, "SKIP_SL_TOO_WIDE", sl, zc, ctx); return; }
   if(setup == 1 && dist < FVG_MinSL)    { SkipSignal(sigid, sigT, setup, buy, "SKIP_SL_TOO_TIGHT", sl, zc, ctx); return; }
   double lots = LotsForRisk(dist);
   if(lots <= 0)                         { SkipSignal(sigid, sigT, setup, buy, "SKIP_LOT_TOO_SMALL", sl, zc, ctx); return; }

   double tp = buy ? price + TPDist(setup, dist) : price - TPDist(setup, dist);
   sl = NormalizeDouble(sl, _Digits);
   tp = NormalizeDouble(tp, _Digits);
   trade.SetExpertMagicNumber(MagicOf(setup));
   string cmt = "ZS_" + SetupName(setup);
   bool ok = buy ? trade.Buy(lots, _Symbol, 0, sl, tp, cmt) : trade.Sell(lots, _Symbol, 0, sl, tp, cmt);
   if(!ok || (trade.ResultRetcode() != TRADE_RETCODE_DONE && trade.ResultRetcode() != TRADE_RETCODE_PLACED))
   {
      LogEvent("ORDER_FAILED", SetupName(setup) + " " + trade.ResultRetcodeDescription());
      SkipSignal(sigid, sigT, setup, buy, "ORDER_FAILED", sl, zc, ctx);
      return;
   }
   LogSignal(sigid, sigT, setup, buy, "TAKEN", price, sl, tp, zc, ctx);

   Track k;
   k.id = trade.ResultOrder(); k.entry = trade.ResultPrice() > 0 ? trade.ResultPrice() : price;
   if(HistoryDealSelect(trade.ResultDeal()))
   {
      k.id    = (ulong)HistoryDealGetInteger(trade.ResultDeal(), DEAL_POSITION_ID);
      k.entry = HistoryDealGetDouble(trade.ResultDeal(), DEAL_PRICE);
   }
   k.setup = setup; k.sigid = sigid; k.ot = TimeCurrent(); k.buy = buy; k.req = price;
   k.sl = sl; k.tp = tp; k.lots = lots; k.spread = ask - bid; k.mfe = 0; k.mae = 0;
   k.tmfe = k.ot; k.tmae = k.ot; k.zc = zc; k.ctx = ctx; k.restored = false;
   int n = ArraySize(tracks); ArrayResize(tracks, n + 1); tracks[n] = k;
}

//+------------------------------------------------------------------+
//| MAIN setup: 1H swing zones                                       |
//+------------------------------------------------------------------+
void RefreshZones(datetime lastClosedM5)
{
   int maxShift = ZoneLifeHours + 12;
   for(int s = 3; s <= maxShift; s++)
   {
      datetime t = iTime(_Symbol, PERIOD_H1, s);
      if(t == 0) break;
      if(t + 3 * 3600 + ZoneLifeHours * 3600 <= TimeCurrent()) continue;
      double lo = iLow(_Symbol, PERIOD_H1, s), hi = iHigh(_Symbol, PERIOD_H1, s);
      bool isLow = true, isHigh = true;
      for(int k = -2; k <= 2; k++)
      {
         if(k == 0) continue;
         if(iLow(_Symbol, PERIOD_H1, s + k)  < lo) isLow  = false;
         if(iHigh(_Symbol, PERIOD_H1, s + k) > hi) isHigh = false;
      }
      if(isLow)  AddZone(t, lo, true,  lastClosedM5);
      if(isHigh) AddZone(t, hi, false, lastClosedM5);
   }
}

void AddZone(datetime t, double lvl, bool buy, datetime lastClosedM5)
{
   for(int i = 0; i < ArraySize(zones); i++)
      if(zones[i].t == t && zones[i].buy == buy) return;
   Zone z;
   z.t = t; z.lvl = lvl; z.buy = buy; z.state = 0; z.ext = lvl; z.bars = 0; z.dep = 0; z.major = false; z.weak = 0;
   datetime act = t + 3 * 3600;
   if(act < lastClosedM5)                         // replay history silently so a used zone isn't traded again
   {
      MqlRates h[];
      int n = CopyRates(_Symbol, PERIOD_M5, act, lastClosedM5 - 1, h);
      for(int j = 0; j < n && z.state < 2; j++) StepZone(z, h[j], false);
   }
   int sz = ArraySize(zones); ArrayResize(zones, sz + 1); zones[sz] = z;
}

void StepZone(Zone &z, const MqlRates &bar, bool live)
{
   datetime closeT = bar.time + PeriodSeconds(PERIOD_M5);
   if(z.state == 0)
   {
      datetime act = z.t + 3 * 3600;
      if(bar.time < act) return;
      if(bar.time >= act + ZoneLifeHours * 3600) { z.state = 2; return; }
      bool touch = z.buy ? (bar.low <= z.lvl) : (bar.high >= z.lvl);
      if(!touch) return;
      z.weak = PassFilters(z, bar.time);           // weak zones keep running as shadow-only
      z.state = 1; z.bars = 0;
      z.ext = z.buy ? bar.low : bar.high;
   }
   if(z.state == 1)
   {
      z.ext = z.buy ? MathMin(z.ext, bar.low) : MathMax(z.ext, bar.high);
      double sweep = z.buy ? z.lvl - z.ext : z.ext - z.lvl;
      bool   back  = z.buy ? bar.close > z.lvl : bar.close < z.lvl;
      if(sweep >= SweepMin && back)
      {
         z.state = 2;                               // one shot per zone
         if(!live) return;
         double sl = z.buy ? z.ext - SL_Buffer : z.ext + SL_Buffer;
         string zc = TS(z.t) + "," + D(z.lvl, 3) + ",," + D(z.dep) + "," + D((double)(closeT - z.t) / 3600.0, 1) + "," +
                     (z.major ? "1" : "0") + "," + D(sweep) + "," + IntegerToString(z.bars) + "," + CandleCols(bar, z.buy);
         string pre = "";
         if(z.weak == 1) pre = "SKIP_WEAK_ZONE";
         else if(z.weak == 2) pre = "SKIP_MAJOR_SWING";
         else if(MathAbs(bar.close - sl) > MaxSL) pre = "SKIP_SL_TOO_WIDE";
         HandleSignal(0, z.buy, sl, closeT, zc, pre);
         return;
      }
      z.bars++;
      if(z.bars > MaxWaitBarsM5)
      {
         z.state = 2;
         if(live && z.weak == 0)
         {
            string zc = TS(z.t) + "," + D(z.lvl, 3) + ",," + D(z.dep) + "," + D((double)(closeT - z.t) / 3600.0, 1) + "," +
                        (z.major ? "1" : "0") + "," + D(sweep) + "," + IntegerToString(z.bars) + ",,,";
            LogSignal("", closeT, 0, z.buy, "NO_SETUP_EXPIRED", 0, 0, 0, zc, Blank(17));
         }
      }
   }
}

// returns 0 = passes, 1 = weak departure, 2 = major swing. Uses only closed 1H candles.
int PassFilters(Zone &z, datetime touchTime)
{
   int s = iBarShift(_Symbol, PERIOD_H1, z.t, true);
   if(s < 0) return 1;
   datetime touchHour = touchTime - (touchTime % 3600);
   double atr = 0;
   for(int k = 0; k < 24; k++) atr += iHigh(_Symbol, PERIOD_H1, s + k) - iLow(_Symbol, PERIOD_H1, s + k);
   atr /= 24.0;
   if(atr <= 0) return 1;
   double best = 0; int cnt = 0;
   for(int k = 1; k <= 6; k++)
   {
      int sh = s - k;
      if(sh < 0 || iTime(_Symbol, PERIOD_H1, sh) >= touchHour) break;
      double v = z.buy ? iHigh(_Symbol, PERIOD_H1, sh) - z.lvl : z.lvl - iLow(_Symbol, PERIOD_H1, sh);
      best = MathMax(best, v); cnt++;
   }
   z.dep = best / atr;
   z.major = true;
   for(int k = -10; k <= 10; k++)
   {
      int sh = s + k;
      if(k == 0 || sh < 0) continue;
      if(k < 0 && iTime(_Symbol, PERIOD_H1, sh) >= touchHour) continue;
      if(z.buy  && iLow(_Symbol, PERIOD_H1, sh)  < z.lvl) { z.major = false; break; }
      if(!z.buy && iHigh(_Symbol, PERIOD_H1, sh) > z.lvl) { z.major = false; break; }
   }
   if(cnt == 0 || z.dep < MinDepartureATR) return 1;
   if(SkipMajorSwing && z.major) return 2;
   return 0;
}

//+------------------------------------------------------------------+
//| FVG setup: 1H fair value gaps                                    |
//+------------------------------------------------------------------+
void RefreshFvgs(datetime lastClosedM5)
{
   for(int s = 1; s <= FVG_LifeHours + 1; s++)
   {
      datetime t = iTime(_Symbol, PERIOD_H1, s);
      if(t == 0) break;
      datetime exp = t + (FVG_LifeHours + 1) * 3600;
      if(exp <= TimeCurrent()) continue;             // same rule as Cleanup, so gaps aren't re-added
      double atr = AvgRange(PERIOD_H1, s, 24);
      if(atr <= 0) continue;
      double body1 = iClose(_Symbol, PERIOD_H1, s + 1) - iOpen(_Symbol, PERIOD_H1, s + 1);
      double lo_i = iLow(_Symbol, PERIOD_H1, s),     hi_i = iHigh(_Symbol, PERIOD_H1, s);
      double lo_2 = iLow(_Symbol, PERIOD_H1, s + 2), hi_2 = iHigh(_Symbol, PERIOD_H1, s + 2);
      if(lo_i > hi_2 && body1 > FVG_ImpulseATR * atr)   AddFvg(t, exp, true,  lo_i, hi_2, body1 / atr, lastClosedM5);
      if(hi_i < lo_2 && -body1 > FVG_ImpulseATR * atr)  AddFvg(t, exp, false, lo_2, hi_i, -body1 / atr, lastClosedM5);
   }
}

void AddFvg(datetime t, datetime exp, bool buy, double top, double bot, double imp, datetime lastClosedM5)
{
   for(int i = 0; i < ArraySize(fvgs); i++)
      if(fvgs[i].t == t && fvgs[i].buy == buy) return;
   Fvg f;
   f.t = t; f.avail = t + 3600; f.exp = exp; f.buy = buy; f.top = top; f.bot = bot; f.imp = imp;
   f.in = false; f.deep = buy ? top : bot; f.dead = false; f.bars = 0;
   if(f.avail < lastClosedM5)
   {
      MqlRates h[];
      int n = CopyRates(_Symbol, PERIOD_M5, f.avail, lastClosedM5 - 1, h);
      for(int j = 0; j < n && !f.dead; j++) StepFvg(f, h[j], false);
   }
   int sz = ArraySize(fvgs); ArrayResize(fvgs, sz + 1); fvgs[sz] = f;
}

void StepFvg(Fvg &f, const MqlRates &bar, bool live)
{
   if(f.dead) return;
   if(bar.time >= f.exp) { f.dead = true; return; }
   if(bar.time < f.avail) return;
   f.bars++;
   datetime closeT = bar.time + PeriodSeconds(PERIOD_M5);
   bool sig = false; double sl = 0, depth = 0;
   if(f.buy)
   {
      if(bar.close < f.bot - FVG_FailPts) { f.dead = true; return; }
      if(!f.in && bar.low <= f.top) f.in = true;
      if(f.in) f.deep = MathMin(f.deep, bar.low);
      if(f.in && bar.close > f.top && bar.low <= f.top + 0.5) { sig = true; sl = MathMin(f.bot, bar.low) - SL_Buffer; depth = f.top - f.deep; }
   }
   else
   {
      if(bar.close > f.top + FVG_FailPts) { f.dead = true; return; }
      if(!f.in && bar.high >= f.bot) f.in = true;
      if(f.in) f.deep = MathMax(f.deep, bar.high);
      if(f.in && bar.close < f.bot && bar.high >= f.bot - 0.5) { sig = true; sl = MathMax(f.top, bar.high) + SL_Buffer; depth = f.deep - f.bot; }
   }
   if(!sig) return;
   f.dead = true;                                   // one shot per gap
   if(!live) return;
   string zc = TS(f.t) + "," + D(f.top, 3) + "," + D(f.bot, 3) + "," + D(f.imp) + "," + D((double)(closeT - f.t) / 3600.0, 1) + ",," +
               D(depth) + "," + IntegerToString(f.bars) + "," + CandleCols(bar, f.buy);
   string pre = "";
   if(FVG_TrendFilter && TrendOf(hEmaH4, PERIOD_H4) != (f.buy ? 1 : -1)) pre = "SKIP_AGAINST_TREND";
   HandleSignal(1, f.buy, sl, closeT, zc, pre);
}

//+------------------------------------------------------------------+
double LotsForRisk(double dist)
{
   double tv = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE_LOSS);
   if(tv <= 0) tv = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE);
   double ts = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   if(tv <= 0 || ts <= 0) return 0;
   double lossPerLot = dist / ts * tv;
   double step = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   double vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   double lots = MathFloor((RiskAcc() / lossPerLot) / step) * step;   // round DOWN, never over-risk
   if(lots < vmin) return 0;
   return MathMin(lots, vmax);
}

void Cleanup()
{
   datetime now = TimeCurrent();
   // finished zones are kept until expiry so RefreshZones doesn't re-add them
   for(int i = ArraySize(zones) - 1; i >= 0; i--)
      if(zones[i].t + 3 * 3600 + ZoneLifeHours * 3600 <= now) ArrayRemove(zones, i, 1);
   for(int i = ArraySize(fvgs) - 1; i >= 0; i--)
      if(fvgs[i].exp <= now) ArrayRemove(fvgs, i, 1);   // dead gaps kept until expiry so they aren't re-added
   if(ArraySize(shadows) > 500) RemoveAt(shadows, 0);
}
//+------------------------------------------------------------------+
