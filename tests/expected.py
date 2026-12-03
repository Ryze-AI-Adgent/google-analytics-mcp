"""Calculates reference values for all five skills on examples/data/ (standard-library Python 3.8+).

Each block follows the method of one SKILL.md. Use it to check a run: the skill's numbers should equal these.
Run from the repository root:  python tests/expected.py
"""
import csv
import datetime as dt
import os
import re
import statistics as st
from collections import defaultdict

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples", "data")
P2 = dt.date(2026, 10, 26)
PAY_RE = re.compile(r"stripe|paypal|klarna|adyen|mollie|afterpay|checkout\.shopify|sagepay|worldpay|braintree", re.I)


def rd(name):
    with open(os.path.join(D, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(x):
    return float(x) if x not in ("", None) else 0.0


def pct(a):
    return f"{a * 100:.1f}%"


daily = rd("traffic-acquisition-daily-8w.csv")
for r in daily:
    r["d"] = dt.datetime.strptime(r["Date"], "%Y%m%d").date()
src = rd("source-medium-weekly-8w.csv")
lp = rd("landing-pages-28d-vs-prev.csv")
ai_lp = rd("ai-sources-landing-pages-28d.csv")
ev = rd("events-28d.csv")
kadm = rd("key-events-admin.csv")
tx = rd("purchases-by-transaction-28d.csv")

days = sorted({r["d"] for r in daily})
tot = defaultdict(lambda: [0, 0, 0, 0.0])
for r in daily:
    t = tot[r["d"]]
    t[0] += int(r["Sessions"]); t[1] += int(r["Engaged sessions"]); t[2] += int(r["Key events"]); t[3] += num(r["Total revenue"])


def period(rows, key_date, p2):
    return [r for r in rows if (key_date(r) >= P2) == p2]


def sums(rows):
    s = [0, 0, 0, 0.0]
    for r in rows:
        s[0] += int(r["Sessions"]); s[1] += int(r["Engaged sessions"]); s[2] += int(r["Key events"]); s[3] += num(r["Total revenue"])
    return s


print("=" * 70, "\nTOTALS")
a1, a2 = sums(period(daily, lambda r: r["d"], False)), sums(period(daily, lambda r: r["d"], True))
for lab, a in (("prev 28d", a1), ("last 28d", a2)):
    print(f"{lab}: sessions {a[0]:,}, engaged {a[1]:,} ({pct(a[1] / a[0])}), key events {a[2]:,}, revenue {a[3]:,.2f},"
          f" revenue/session {a[3] / a[0]:.3f}")
print(f"sessions change {pct(a2[0] / a1[0] - 1)}, revenue change {pct(a2[3] / a1[3] - 1)}, key events change {pct(a2[2] / a1[2] - 1)}")

# ---------------------------------------------------------------- tracking breaks (audit D, drop layer 1)
print("=" * 70, "\nTRACKING BREAKS (key events <= 20% of trailing 7-day median while sessions >= 70%)")
breaks = []
for i, d in enumerate(days):
    if i < 7:
        continue
    prev = days[i - 7:i]
    ms = st.median(tot[x][0] for x in prev)
    mk = st.median(tot[x][2] for x in prev)
    if mk > 0 and ms > 0 and tot[d][2] <= .2 * mk and tot[d][0] >= .7 * ms:
        breaks.append(d)
        print(d, "sessions", tot[d][0], "median", ms, "key events", tot[d][2], "median", mk, "revenue", round(tot[d][3], 2))
# Revenue gap against the mean of comparable weekdays.
for d in breaks:
    same = [tot[d + dt.timedelta(days=k)][3] for k in (-14, -7, 7) if (d + dt.timedelta(days=k)) in tot]
    print("  estimated missing revenue", d, round(st.mean(same) - tot[d][3], 2), "(mean of same weekday -14, -7, +7)")

# ---------------------------------------------------------------- spikes (audit E)
print("=" * 70, "\nSPIKES (sessions >= 2x trailing 7-day median and engagement rate <= half of median)")
sp = 0
for i, d in enumerate(days):
    if i < 7:
        continue
    prev = days[i - 7:i]
    ms = st.median(tot[x][0] for x in prev)
    me = st.median(tot[x][1] / tot[x][0] for x in prev)
    if tot[d][0] >= 2 * ms and tot[d][1] / tot[d][0] <= me / 2:
        sp += 1; print("spike", d)
print("spikes:", sp)

# ---------------------------------------------------------------- channels
print("=" * 70, "\nCHANNELS last 28d vs prev 28d")
ch = defaultdict(lambda: [[0, 0, 0, 0.0], [0, 0, 0, 0.0]])
for r in daily:
    k = 1 if r["d"] >= P2 else 0
    c = ch[r["Session default channel group"]][k]
    c[0] += int(r["Sessions"]); c[1] += int(r["Engaged sessions"]); c[2] += int(r["Key events"]); c[3] += num(r["Total revenue"])
site_rps = a2[3] / a2[0]
site_er = a2[1] / a2[0]
neg = sum(min(0, v[1][0] - v[0][0]) for v in ch.values())
print(f"site last: ER {pct(site_er)}, RPS {site_rps:.3f}; sum of channel losses {neg}")
for name, (p, l) in sorted(ch.items(), key=lambda kv: -kv[1][1][0]):
    dlt = l[0] - p[0]
    rps = l[3] / l[0]
    share = l[0] / a2[0]
    verdict = "too small" if l[0] < 300 else ("strong" if rps >= 1.25 * site_rps and share >= .05 else
                                             "weak" if rps <= .5 * site_rps and share >= .05 else "average")
    print(f"{name:15s} prev {p[0]:6,} last {l[0]:6,} chg {pct(l[0] / p[0] - 1):>7s} share {pct(share):>6s} "
          f"ER {pct(l[1] / l[0]):>6s} KE {l[2]:5,} rev {l[3]:9,.2f} RPS {rps:.3f} ({rps / site_rps:.2f}x) "
          f"loss share {(dlt / neg if dlt < 0 else 0):.0%} -> {verdict}")

# ---------------------------------------------------------------- change date (drop step 3)
print("=" * 70, "\nCHANGE DATE per falling channel (first day that, with at least 6 of the next 7 days, is <= 85% of the same weekday's mean in the previous 28 days)")
for name in ("Organic Search", "Email"):
    ser = {r["d"]: int(r["Sessions"]) for r in daily if r["Session default channel group"] == name}
    wd = {k: st.mean(ser[d] for d in days if d < P2 and d.weekday() == k) for k in range(7)}
    low = {d: ser[d] <= .85 * wd[d.weekday()] for d in days}
    start = None
    for i, d in enumerate(days[:-7]):
        if d >= P2 and low[d] and sum(low[x] for x in days[i + 1:i + 8]) >= 6:
            start = d; break
    after = [ser[d] for d in days if start and d >= start]
    exp_after = st.mean(wd[d.weekday()] for d in days if start and d >= start)
    print(f"{name}: change start {start}, mean since {st.mean(after):.1f}/day vs same-weekday baseline {exp_after:.1f} "
          f"({pct(st.mean(after) / exp_after - 1)}), days since {len(after)}")
    if name == "Organic Search":
        lost_per_day = exp_after - st.mean(after)
        rps_org = ch[name][0][3] / ch[name][0][0]
        print(f"  lost sessions/day {lost_per_day:.1f}, per week {lost_per_day * 7:.0f}; prev-28d organic revenue/session {rps_org:.3f};"
              f" revenue at stake per week ~{lost_per_day * 7 * rps_org:,.0f}")
un = {r["d"]: int(r["Sessions"]) for r in daily if r["Session default channel group"] == "Unassigned"}
pre = st.mean(un[d] for d in days if d < dt.date(2026, 11, 2))
post = st.mean(un[d] for d in days if d >= dt.date(2026, 11, 2))
print(f"Unassigned mean before 2 Nov {pre:.1f}/day, from 2 Nov {post:.1f}/day")
em = {r["d"]: int(r["Sessions"]) for r in daily if r["Session default channel group"] == "Email"}
pre = st.mean(em[d] for d in days if d < dt.date(2026, 11, 2))
post = st.mean(em[d] for d in days if d >= dt.date(2026, 11, 2))
print(f"Email mean before 2 Nov {pre:.1f}/day, from 2 Nov {post:.1f}/day")

# ---------------------------------------------------------------- landing pages
print("=" * 70, "\nLANDING PAGES last vs prev")
pages = defaultdict(dict)
for r in lp:
    k = "last" if r["Date range"].startswith("Oct 26") else "prev"
    pages[r["Landing page + query string"]][k] = [int(r["Sessions"]), int(r["Engaged sessions"]), int(r["Key events"]), num(r["Total revenue"])]
lost_total = sum(min(0, v.get("last", [0])[0] - v.get("prev", [0])[0]) for v in pages.values())
print("sum of page losses", lost_total)
for pg, v in sorted(pages.items(), key=lambda kv: (kv[1].get("last", [0])[0] - kv[1].get("prev", [0])[0])):
    p = v.get("prev", [0, 0, 0, 0.0]); l = v.get("last", [0, 0, 0, 0.0])
    er_p = p[1] / p[0] if p[0] else 0; er_l = l[1] / l[0] if l[0] else 0
    rps = l[3] / l[0] if l[0] else 0
    flags = []
    if l[0] >= .01 * a2[0]:
        if er_l <= .75 * site_er and rps <= .5 * site_rps:
            flags.append("fix first")
        if rps >= 1.5 * site_rps:
            flags.append("winner")
    if p[0] and er_p and er_l <= .5 * er_p:
        flags.append("ER halved: check the page loads")
    print(f"{pg:32s} prev {p[0]:6,} last {l[0]:6,} chg {l[0] - p[0]:+6,} ER {pct(er_p)}->{pct(er_l)} "
          f"rev {l[3]:9,.2f} RPS {rps:.3f} {'; '.join(flags)}")
blog_p = sum(v.get("prev", [0])[0] for k, v in pages.items() if k.startswith("/blog/"))
blog_l = sum(v.get("last", [0])[0] for k, v in pages.items() if k.startswith("/blog/"))
jr_l = sum(v.get("last", [0])[0] for k, v in pages.items() if k.startswith("/journal/"))
print(f"/blog/ prev {blog_p:,} last {blog_l:,} (chg {blog_l - blog_p:+,}); /journal/ last {jr_l:,}; total sessions change {a2[0] - a1[0]:+,}")
ns = pages["(not set)"]
print(f"(not set) landing page share last {pct(ns['last'][0] / a2[0])}")
ty = pages["/checkout/thank-you"]
print(f"/checkout/thank-you as landing page last: {ty['last']}")
for pg in ("/products/linen-dress",):
    l = pages[pg]["last"]
    print(f"{pg}: RPS {l[3] / l[0]:.3f} vs site {site_rps:.3f}; at site RPS would earn {l[0] * site_rps:,.0f} vs {l[3]:,.0f}: gap {l[0] * site_rps - l[3]:,.0f}")

print("=" * 70, "\nLANDING PAGES since change (5-22 Nov) vs 18 days before")
sc = defaultdict(dict)
for r in rd("landing-pages-since-change.csv"):
    k = "after" if r["Date range"].startswith("Nov 5") else "before"
    sc[r["Landing page + query string"]][k] = [int(r["Sessions"]), int(r["Engaged sessions"]), int(r["Key events"]), num(r["Total revenue"])]
tb = [sum(v.get("before", [0])[0] for v in sc.values()), sum(v.get("after", [0])[0] for v in sc.values())]
loss = sum(min(0, v.get("after", [0])[0] - v.get("before", [0])[0]) for v in sc.values())
print("total before", tb[0], "after", tb[1], "change", tb[1] - tb[0], "sum of page losses", loss)
for pg, v in sorted(sc.items(), key=lambda kv: (kv[1].get("after", [0])[0] - kv[1].get("before", [0])[0])):
    b = v.get("before", [0, 0, 0, 0.0]); a = v.get("after", [0, 0, 0, 0.0])
    erb = b[1] / b[0] if b[0] else 0; era = a[1] / a[0] if a[0] else 0
    flag = "ER halved: check the page loads" if b[0] and era <= .5 * erb else ""
    print(f"{pg:32s} before {b[0]:5,} after {a[0]:5,} chg {a[0] - b[0]:+6,} ({(a[0] - b[0]) / loss if a[0] < b[0] else 0:.0%} of loss) "
          f"ER {pct(erb)}->{pct(era)} rev {b[3]:8,.2f}->{a[3]:8,.2f} {flag}")
bl = [sum(v.get(k, [0])[0] for p, v in sc.items() if p.startswith("/blog/")) for k in ("before", "after")]
jr = sum(v.get("after", [0])[0] for p, v in sc.items() if p.startswith("/journal/"))
blr = [sum(v.get(k, [0, 0, 0, 0])[3] for p, v in sc.items() if p.startswith("/blog/")) for k in ("before", "after")]
print(f"/blog/ before {bl[0]:,} after {bl[1]:,} ({bl[1] - bl[0]:+,} = {(bl[1] - bl[0]) / loss:.0%} of page losses); "
      f"/journal/ after {jr}; blog revenue {blr[0]:,.2f} -> {blr[1]:,.2f}")


# ---------------------------------------------------------------- source / medium checks (audit A-C)
print("=" * 70, "\nSOURCE / MEDIUM last 28d (weeks starting 26 Oct onward)")
sm = defaultdict(lambda: [0, 0, 0, 0.0, ""])
smp = defaultdict(lambda: [0, 0, 0, 0.0, ""])
for r in src:
    w = dt.date.fromisoformat(r["Week start"])
    t = sm if w >= P2 else smp
    s = t[r["Session source / medium"]]
    s[0] += int(r["Sessions"]); s[1] += int(r["Engaged sessions"]); s[2] += int(r["Key events"]); s[3] += num(r["Total revenue"]); s[4] = r["Session default channel group"]
assert sum(v[0] for v in sm.values()) == a2[0]
unass = {k: v for k, v in sm.items() if v[4] == "Unassigned"}
us = sum(v[0] for v in unass.values())
print(f"Unassigned share last: {us:,} / {a2[0]:,} = {pct(us / a2[0])}; rows: " + ", ".join(f"{k} {v[0]:,}" for k, v in unass.items()))
us_p = sum(v[0] for v in smp.values() if v[4] == "Unassigned")
print(f"Unassigned share prev: {pct(us_p / a1[0])}")
groups = defaultdict(list)
for k, v in sm.items():
    groups[re.sub(r"[\s_\-]+", "", k.lower())].append((k, v[0]))
for g, ks in groups.items():
    if len(ks) > 1:
        print("case/spelling split:", ks)
site_ker = a2[2] / a2[0]
print(f"site key events per session {site_ker:.3f}")
for k, v in sorted(sm.items(), key=lambda kv: -kv[1][3]):
    if v[4] != "Referral":
        continue
    ker = v[2] / v[0]
    flag = []
    if PAY_RE.search(k):
        flag.append("payment domain")
    if v[0] >= 30 and ker >= 3 * site_ker:
        flag.append(f"key event rate {ker / site_ker:.1f}x site")
    print(f"referral {k:36s} sess {v[0]:5,} KE {v[2]:4,} rev {v[3]:9,.2f} ER {pct(v[1] / v[0])} {'; '.join(flag)}")
pay = [v for k, v in sm.items() if PAY_RE.search(k)]
print(f"payment referrals last: sessions {sum(v[0] for v in pay)}, key events {sum(v[2] for v in pay)}, revenue {sum(v[3] for v in pay):,.2f}"
      f" = {pct(sum(v[3] for v in pay) / a2[3])} of revenue")

# ---------------------------------------------------------------- AI traffic
print("=" * 70, "\nAI TRAFFIC")
wk = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0.0]))
wk_tot = defaultdict(int)
for r in src:
    w = r["Week start"]
    wk_tot[w] += int(r["Sessions"])
    if r["Session default channel group"] == "AI Assistant" or r["Session source / medium"].endswith(" / ai-assistant"):
        s = wk[w][r["Session source / medium"].split(" / ")[0]]
        s[0] += int(r["Sessions"]); s[1] += int(r["Engaged sessions"]); s[2] += int(r["Key events"]); s[3] += num(r["Total revenue"])
weeks = sorted(wk_tot)
for w in weeks:
    s = sum(v[0] for v in wk[w].values())
    print(w, "AI sessions", s, "share", pct(s / wk_tot[w]), {k: v[0] for k, v in sorted(wk[w].items(), key=lambda kv: -kv[1][0])})
eng = defaultdict(lambda: [[0, 0, 0, 0.0], [0, 0, 0, 0.0]])
for w in weeks:
    k = 1 if dt.date.fromisoformat(w) >= P2 else 0
    for e, v in wk[w].items():
        for i in range(4):
            eng[e][k][i] += v[i]
A = [[sum(eng[e][k][i] for e in eng) for i in range(4)] for k in (0, 1)]
print(f"AI prev {A[0][0]} last {A[1][0]} change {pct(A[1][0] / A[0][0] - 1)}; share prev {pct(A[0][0] / a1[0])} last {pct(A[1][0] / a2[0])}")
print(f"AI last: ER {pct(A[1][1] / A[1][0])} vs site {pct(site_er)}; revenue {A[1][3]:,.2f} RPS {A[1][3] / A[1][0]:.3f} vs site {site_rps:.3f}")
for e, (p, l) in sorted(eng.items(), key=lambda kv: -kv[1][1][0]):
    trend = "too small" if min(p[0], l[0]) < 30 else ("growing" if l[0] >= 1.25 * p[0] else "falling" if l[0] <= .8 * p[0] else "flat")
    print(f"{e:24s} prev {p[0]:4} last {l[0]:4} chg {pct(l[0] / p[0] - 1) if p[0] else 'new':>7s} ER {pct(l[1] / l[0])} rev {l[3]:8,.2f} -> {trend}")
tot_ai_lp = sum(int(r["Sessions"]) for r in ai_lp)
assert tot_ai_lp == A[1][0], (tot_ai_lp, A[1][0])
ai_er = A[1][1] / A[1][0]
lpa = defaultdict(lambda: [0, 0, 0, 0.0])
for r in ai_lp:
    s = lpa[r["Landing page + query string"]]
    s[0] += int(r["Sessions"]); s[1] += int(r["Engaged sessions"]); s[2] += int(r["Key events"]); s[3] += num(r["Total revenue"])
for pg, v in sorted(lpa.items(), key=lambda kv: -kv[1][0]):
    flag = "check the page (ER <= 0.6x site ER)" if v[0] >= 20 and v[1] / v[0] <= .6 * site_er else ""
    print(f"AI landing {pg:30s} sess {v[0]:4} share {pct(v[0] / A[1][0])} ER {pct(v[1] / v[0])} rev {v[3]:8,.2f} {flag}")
dead = sum(v[0] for pg, v in lpa.items() if pg.startswith("/blog/"))
print(f"AI sessions on /blog/ URLs last 28d: {dead} = {pct(dead / A[1][0])}")

# ---------------------------------------------------------------- key events check
print("=" * 70, "\nKEY EVENTS")
evd = {r["Event name"]: r for r in ev}
marked = [r["Key event"] for r in kadm]
print("marked:", marked, "count", len(marked), "of 30 allowed")
ke_total = sum(int(num(r["Key events"])) for r in ev)
print("key events in events report:", ke_total, "; daily file last 28d key events:", a2[2])
for m in marked:
    r = evd.get(m)
    print(f"  {m:16s} events {int(num(r['Event count'])) if r else 0:6} key {int(num(r['Key events'])) if r else 0:6} share {pct((int(num(r['Key events'])) if r else 0) / ke_total)}")
lower = defaultdict(list)
for n in evd:
    lower[n.lower()].append(n)
print("case duplicates:", [v for v in lower.values() if len(v) > 1])
buys = int(evd["purchase"]["Event count"])
print(f"key events per purchase: {ke_total / buys:.2f}")
ns = [r for r in tx if r["Transaction ID"] == "(not set)"][0]
dbl = [r for r in tx if r["Transaction ID"] != "(not set)" and int(r["Ecommerce purchases"]) > 1]
tx_p = sum(int(r["Ecommerce purchases"]) for r in tx)
tx_rev = sum(num(r["Purchase revenue"]) for r in tx)
extra = sum(int(r["Ecommerce purchases"]) - 1 for r in dbl)
extra_rev = sum(num(r["Purchase revenue"]) * (1 - 1 / int(r["Ecommerce purchases"])) for r in dbl)
print(f"transactions file: purchases {tx_p}, revenue {tx_rev:,.2f}, IDs {len(tx) - 1}")
print(f"(not set) ID: {ns['Ecommerce purchases']} purchases ({pct(int(ns['Ecommerce purchases']) / tx_p)}), revenue {num(ns['Purchase revenue']):,.2f}")
print(f"IDs counted twice: {len(dbl)}, extra purchases {extra} ({pct(extra / tx_p)}), extra revenue ~{extra_rev:,.2f}: " + ", ".join(r['Transaction ID'] for r in dbl))
scenario = buys - extra
print(f"purchase-only scenario: purchase key events ~{scenario} ({buys} - {extra} doubles); key events would fall from {ke_total} to about {scenario} (+ sign_up {evd['sign_up']['Event count']} if marked)")

# ---------------------------------------------------------------- ga4-channel-landing-pages verdicts
print("=" * 70, "\nCHANNEL SKILL: page verdicts (pages with >= 1% of sessions) and page x channel rows")
excl = ("/checkout/",)
for pg, v in sorted(pages.items(), key=lambda kv: -kv[1].get("last", [0])[0]):
    l = v.get("last", [0, 0, 0, 0.0]); p = v.get("prev", [0, 0, 0, 0.0])
    if l[0] < .01 * a2[0]:
        continue
    er = l[1] / l[0]; rps = l[3] / l[0]
    if pg.startswith(excl):
        verdict = "left out (checkout page)"
    elif p[0] and er <= .5 * (p[1] / p[0]):
        verdict = "page check"
    elif er <= .75 * site_er and rps <= .5 * site_rps:
        verdict = "fix first"
    elif rps >= 1.5 * site_rps:
        verdict = "winner"
    elif pg.startswith("/blog/") and er >= site_er:
        verdict = "average (content page)"
    else:
        verdict = "average"
    print(f"{pg:30s} {l[0]:6,} ER {pct(er)} ({er / site_er:.2f}x) RPS {rps:.3f} ({rps / site_rps:.2f}x) -> {verdict}")
pc = rd("landing-page-by-channel-28d.csv")
assert sum(int(r["Sessions"]) for r in pc) == a2[0]
for r in pc:
    s = int(r["Sessions"])
    if s < .01 * a2[0] or r["Landing page + query string"].startswith(excl):
        continue
    er = int(r["Engaged sessions"]) / s; rv = num(r["Total revenue"]); rps = rv / s
    if er <= .75 * site_er and rps <= .5 * site_rps:
        print(f"FIX FIRST row: {r['Landing page + query string']} from {r['Session default channel group']}: sessions {s:,}, "
              f"ER {pct(er)} ({er / site_er:.2f}x), revenue {rv:,.2f}, RPS {rps:.3f} ({rps / site_rps:.2f}x), "
              f"money at stake {s:,} x {site_rps:.3f} - {rv:,.2f} = {s * site_rps - rv:,.0f}")
ref_clean = [ch["Referral"][1][i] - sum(v[i] for k, v in sm.items() if PAY_RE.search(k)) for i in range(4)]
print(f"Referral without payment rows: sessions {ref_clean[0]}, revenue {ref_clean[3]:,.2f}, RPS {ref_clean[3] / ref_clean[0]:.3f} ({ref_clean[3] / ref_clean[0] / site_rps:.2f}x)")
em2 = sm["klaviyo / email"]; em3 = sm["Klaviyo / Email"]
print(f"Email spellings: klaviyo / email {em2[0]}, Klaviyo / Email {em3[0]}")
