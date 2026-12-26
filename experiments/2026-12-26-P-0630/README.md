# P-0630: how often does luck alone pass three weeks running? (26 Dec 2026)

E-021 and E-022, the 30 and 15 minute range breaks on US stocks, have each passed two forward weeks. The third is
read on 30 Dec (D-045). This is the figure to read it against, written before that week is finished.

`luck.py` takes the scanner's 36 stock rules on the 57 trading days Yahoo still holds, removes each rule's average
gain so none has an edge, keeps the costs, and draws real days at random to make 20,000 seasons the length of the
desk's own. The same days are drawn for every rule, so rules that win together still do. Then it runs the desk's
procedure: three weeks up sends a rule forward, a week above zero is a pass, a fail ends it.

| With no edge anywhere | Share of seasons |
|---|---|
| Some rule passes two weeks running | 84% |
| **Some rule passes three weeks running** | **54%** |
| One of the 15 or 30 minute range breaks (six rules) passes three | 6.4% |

The made-up desk sends 14 rules forward in a typical season, which is what the real one had sent by 19 Dec, and 44%
pass their first week. The real figure was 6 of 14.

**How to read 30 Dec.** A third pass by itself is a coin toss: a desk with nothing would show one more often than not.
The 6.4% is more interesting, because range breaks rarely do it by luck. But I picked that family after seeing it
win, so the honest number sits somewhere between 6% and 54%. A fourth and fifth week would say much more than the third.

Called: about 60% (54%, near); 10 to 15 rules sent (14, hit).

Limits: 57 days, so rare days are drawn often. Days are drawn singly, which loses any run of similar days. A pass here is a
week above zero; the desk also asks it to beat random entry, which a week above zero nearly always does.
D-045's rule and pass line are unchanged.
