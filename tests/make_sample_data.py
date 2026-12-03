"""Writes the synthetic GA4 exports in examples/data/ (standard-library Python 3.8+).

One fictional online shop (EUR), 8 full weeks: 28 Sep 2026 to 22 Nov 2026. Every file is an aggregate of the
same session-level model, so the files agree with each other. Planted problems (what the skills should find):

1. 5 Nov: the blog moved from /blog/ to /journal/ without redirects. Old URLs return a "page not found"
   page: Organic Search falls, the old /blog/ landing pages keep some sessions with very low engagement.
2. 12 and 13 Nov: ecommerce tags broken. Sessions normal, key events and revenue zero.
3. 2 Nov: the newsletter moved to a new tool with utm_medium=newsletter: Email falls, Unassigned rises.
4. "Klaviyo / Email" next to "klaviyo / email": one teammate types UTMs with capitals.
5. checkout.stripe.com and paypal.com show up as referrals and take the credit for purchases.
6. Key events: begin_checkout is marked as a key event; "Purchase" (old tag, capital P) duplicates part of
   "purchase"; generate_lead is marked but no longer fires (the form now sends sign_up).
7. Purchases: about 15 purchases without a transaction ID, 11 transaction IDs counted twice.
8. AI assistants in GA4's AI Assistant channel (chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com, claude.ai) grow
   week by week; many AI visits land on old /blog/ URLs that now show "page not found".
9. /products/linen-dress gets most Paid Social traffic and converts very poorly there.

Run from the repository root:  python tests/make_sample_data.py
"""
import csv
import datetime as dt
import os
import random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples", "data")
START = dt.date(2026, 9, 28)
DAYS = 56
MOVE = dt.date(2026, 11, 5)
BROKEN = {dt.date(2026, 11, 12), dt.date(2026, 11, 13)}
NEWSLETTER_SWITCH = dt.date(2026, 11, 2)
P2_START = dt.date(2026, 10, 26)

BLOG = ["/blog/how-to-wash-linen", "/blog/linen-vs-cotton", "/blog/capsule-wardrobe-guide", "/blog/summer-packing-list"]
JOURNAL = [p.replace("/blog/", "/journal/") for p in BLOG]
PROD = ["/products/linen-shirt", "/products/linen-dress", "/products/wool-sweater"]
COLL = ["/collections/new-in", "/collections/sale"]

# source / medium -> (channel, base sessions per weekday)
SOURCES = {
    "google / organic": ("Organic Search", 570),
    "bing / organic": ("Organic Search", 37),
    "duckduckgo / organic": ("Organic Search", 13),
    "(direct) / (none)": ("Direct", 300),
    "google / cpc": ("Paid Search", 210),
    "facebook / cpc": ("Paid Social", 125),
    "instagram / cpc": ("Paid Social", 35),
    "klaviyo / email": ("Email", 62),
    "Klaviyo / Email": ("Email", 8),
    "klaviyo / newsletter": ("Unassigned", 0),
    "(not set) / (not set)": ("Unassigned", 12),
    "partner-blog.example / referral": ("Referral", 15),
    "checkout.stripe.com / referral": ("Referral", 6),
    "paypal.com / referral": ("Referral", 2),
    "chatgpt.com / ai-assistant": ("AI Assistant", 0),
    "perplexity.ai / ai-assistant": ("AI Assistant", 0),
    "gemini.google.com / ai-assistant": ("AI Assistant", 0),
    "copilot.microsoft.com / ai-assistant": ("AI Assistant", 0),
    "claude.ai / ai-assistant": ("AI Assistant", 0),
    "l.instagram.com / referral": ("Organic Social", 40),
    "pinterest.com / referral": ("Organic Social", 15),
}
AI_GROWTH = {  # sessions per weekday at day 0 and day 55
    "chatgpt.com / ai-assistant": (8, 22),
    "perplexity.ai / ai-assistant": (2, 6),
    "gemini.google.com / ai-assistant": (1, 3.5),
    "copilot.microsoft.com / ai-assistant": (1, 1.6),
    "claude.ai / ai-assistant": (0.5, 1.8),
}
PAGE_MIX = {
    "organic": {"/": .18, PROD[0]: .09, PROD[1]: .06, PROD[2]: .05, COLL[0]: .07, COLL[1]: .05,
                BLOG[0]: .16, BLOG[1]: .13, BLOG[2]: .10, BLOG[3]: .06, "/pages/size-guide": .05},
    "direct": {"/": .60, PROD[0]: .10, PROD[1]: .08, PROD[2]: .07, COLL[0]: .08, COLL[1]: .05, "(not set)": .02},
    "cpc": {PROD[0]: .30, PROD[1]: .18, PROD[2]: .12, COLL[0]: .15, COLL[1]: .15, "/": .10},
    "social_paid": {PROD[1]: .55, PROD[0]: .15, COLL[1]: .30},
    "email": {COLL[0]: .50, COLL[1]: .30, "/": .20},
    "partner": {BLOG[0]: .25, BLOG[2]: .25, PROD[0]: .30, PROD[1]: .20},
    "checkout": {"/checkout/thank-you": 1.0},
    "ai_chat": {BLOG[1]: .35, BLOG[0]: .25, "/": .15, PROD[0]: .15, "/pages/size-guide": .10},
    "ai_search": {PROD[0]: .35, PROD[1]: .15, BLOG[1]: .30, "/": .20},
    "social": {PROD[0]: .30, PROD[1]: .20, "/": .30, COLL[0]: .20},
    "notset": {"(not set)": .70, "/": .30},
}
KIND = {"google / organic": "organic", "bing / organic": "organic", "duckduckgo / organic": "organic",
        "(direct) / (none)": "direct", "google / cpc": "cpc", "facebook / cpc": "social_paid",
        "instagram / cpc": "social_paid", "klaviyo / email": "email", "Klaviyo / Email": "email",
        "klaviyo / newsletter": "email", "(not set) / (not set)": "notset",
        "partner-blog.example / referral": "partner", "checkout.stripe.com / referral": "checkout",
        "paypal.com / referral": "checkout", "chatgpt.com / ai-assistant": "ai_chat",
        "perplexity.ai / ai-assistant": "ai_search", "gemini.google.com / ai-assistant": "ai_chat",
        "copilot.microsoft.com / ai-assistant": "ai_chat", "claude.ai / ai-assistant": "ai_chat",
        "l.instagram.com / referral": "social", "pinterest.com / referral": "social"}
ENG = {"organic": .62, "direct": .55, "cpc": .66, "social_paid": .46, "email": .71, "partner": .63,
       "checkout": .80, "ai_chat": .72, "ai_search": .70, "social": .50, "notset": .35}
BUY = {"organic": .016, "direct": .022, "cpc": .028, "social_paid": .014, "email": .035, "partner": .020,
       "checkout": .45, "ai_chat": .024, "ai_search": .030, "social": .009, "notset": .010}


def weekday_mult(d):
    return {5: .85, 6: .80}.get(d.weekday(), 1.0)


def alloc(total, mix):
    """Largest-remainder split of an integer total over a {key: share} mix."""
    keys = list(mix)
    s = sum(mix.values())
    raw = [total * mix[k] / s for k in keys]
    base = [int(r) for r in raw]
    rest = total - sum(base)
    order = sorted(range(len(keys)), key=lambda i: raw[i] - base[i], reverse=True)
    for i in order[:rest]:
        base[i] += 1
    return {k: b for k, b in zip(keys, base) if b}


def main():
    rng = random.Random(20261201)
    rows = []  # date, source, channel, page, sessions, engaged, purchases, revenue
    for i in range(DAYS):
        d = START + dt.timedelta(days=i)
        for src, (ch, base) in SOURCES.items():
            kind = KIND[src]
            if src in AI_GROWTH:
                a, b = AI_GROWTH[src]
                base = a + (b - a) * i / (DAYS - 1)
            if src == "klaviyo / email" and d >= NEWSLETTER_SWITCH:
                base = 12
            if src == "klaviyo / newsletter" and d >= NEWSLETTER_SWITCH:
                base = 56
            mean = base * weekday_mult(d) * rng.uniform(.93, 1.07)
            n = int(round(mean))
            if n <= 0:
                continue
            mix = dict(PAGE_MIX[kind])
            if d >= MOVE and kind == "organic":
                # Google still sends 15% of the old blog traffic to the dead URLs, 5% finds /journal/.
                for b, j in zip(BLOG, JOURNAL):
                    old = mix[b]
                    mix[b] = old * .15
                    mix[j] = old * .05
                n = int(round(n * sum(mix.values()) / sum(PAGE_MIX[kind].values())))
            # partner sites and AI assistants keep linking to the old /blog/ URLs (no change in volume)
            for page, s in alloc(n, mix).items():
                er = ENG[kind]
                br = BUY[kind]
                dead = d >= MOVE and page.startswith("/blog/")
                if dead:
                    er, br = .05, 0.0
                if kind == "social_paid" and page == PROD[1]:
                    er, br = .31, .003
                if kind == "cpc" and page == PROD[1]:
                    br = .022
                eng = sum(1 for _ in range(s) if rng.random() < er)
                exp = s * br
                buys = int(exp) + (1 if rng.random() < exp - int(exp) else 0)
                rev = 0.0
                for _ in range(buys):
                    rev += round(rng.uniform(38, 96), 2)
                if d in BROKEN:
                    buys, rev = 0, 0.0
                rows.append((d, src, ch, page, s, eng, buys, round(rev, 2)))
    os.makedirs(OUT, exist_ok=True)

    # key events = purchase + Purchase (old tag) + begin_checkout
    def key_parts(buys, r):
        dup = sum(1 for _ in range(buys) if r.random() < .35)
        bc = int(round(buys * 2.4))
        return dup, bc
    r2 = random.Random(7)
    full = []
    for row in rows:
        dup, bc = key_parts(row[6], r2)
        full.append(row + (dup, bc))

    # 1. daily by channel
    chans = ["Organic Search", "Direct", "Paid Search", "Paid Social", "Email", "Referral", "Organic Social", "Unassigned", "AI Assistant"]
    agg = {}
    for d, src, ch, page, s, e, b, rev, dup, bc in full:
        a = agg.setdefault((d, ch), [0, 0, 0, 0.0])
        a[0] += s; a[1] += e; a[2] += b + dup + bc; a[3] += rev
    with open(os.path.join(OUT, "traffic-acquisition-daily-8w.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Date", "Session default channel group", "Sessions", "Engaged sessions", "Key events", "Total revenue"])
        for i in range(DAYS):
            d = START + dt.timedelta(days=i)
            for ch in chans:
                a = agg.get((d, ch), [0, 0, 0, 0.0])
                w.writerow([d.strftime("%Y%m%d"), ch, a[0], a[1], a[2], f"{a[3]:.2f}"])

    # 2. weekly by source / medium
    agg = {}
    for d, src, ch, page, s, e, b, rev, dup, bc in full:
        wk = START + dt.timedelta(days=7 * ((d - START).days // 7))
        a = agg.setdefault((wk, src, ch), [0, 0, 0, 0.0])
        a[0] += s; a[1] += e; a[2] += b + dup + bc; a[3] += rev
    with open(os.path.join(OUT, "source-medium-weekly-8w.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Week start", "Session source / medium", "Session default channel group", "Sessions",
                    "Engaged sessions", "Key events", "Total revenue"])
        for k in sorted(agg, key=lambda k: (k[0], -agg[k][0])):
            a = agg[k]
            w.writerow([k[0].isoformat(), k[1], k[2], a[0], a[1], a[2], f"{a[3]:.2f}"])

    # 3. landing pages, two periods
    def label(a, b):
        return f"{a.strftime('%b')} {a.day}, {a.year} - {b.strftime('%b')} {b.day}, {b.year}"
    p1 = label(START, P2_START - dt.timedelta(days=1))
    p2 = label(P2_START, START + dt.timedelta(days=DAYS - 1))
    agg = {}
    for d, src, ch, page, s, e, b, rev, dup, bc in full:
        per = p2 if d >= P2_START else p1
        a = agg.setdefault((page, per), [0, 0, 0, 0.0])
        a[0] += s; a[1] += e; a[2] += b + dup + bc; a[3] += rev
    with open(os.path.join(OUT, "landing-pages-28d-vs-prev.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Landing page + query string", "Date range", "Sessions", "Engaged sessions", "Key events", "Total revenue"])
        pages = sorted({k[0] for k in agg}, key=lambda p: (-agg.get((p, p1), [0])[0], p))
        for page in pages:
            for per in (p2, p1):
                a = agg.get((page, per), [0, 0, 0, 0.0])
                w.writerow([page, per, a[0], a[1], a[2], f"{a[3]:.2f}"])

    # 3b. landing pages, 18 days since the blog move against the 18 days before
    b1, b2 = MOVE - dt.timedelta(days=18), START + dt.timedelta(days=DAYS - 1)
    q1, q2 = label(b1, MOVE - dt.timedelta(days=1)), label(MOVE, b2)
    agg = {}
    for d, src, ch, page, s, e, b, rev, dup, bc in full:
        if d < b1:
            continue
        per = q2 if d >= MOVE else q1
        a = agg.setdefault((page, per), [0, 0, 0, 0.0])
        a[0] += s; a[1] += e; a[2] += b + dup + bc; a[3] += rev
    with open(os.path.join(OUT, "landing-pages-since-change.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Landing page + query string", "Date range", "Sessions", "Engaged sessions", "Key events", "Total revenue"])
        pages = sorted({k[0] for k in agg}, key=lambda p: (-agg.get((p, q1), [0])[0], p))
        for page in pages:
            for per in (q2, q1):
                a = agg.get((page, per), [0, 0, 0, 0.0])
                w.writerow([page, per, a[0], a[1], a[2], f"{a[3]:.2f}"])

    # 3c. landing page by channel, last 28 days
    agg = {}
    for d, src, ch, page, s, e, b, rev, dup, bc in full:
        if d >= P2_START:
            a = agg.setdefault((page, ch), [0, 0, 0, 0.0])
            a[0] += s; a[1] += e; a[2] += b + dup + bc; a[3] += rev
    with open(os.path.join(OUT, "landing-page-by-channel-28d.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Landing page + query string", "Session default channel group", "Sessions", "Engaged sessions", "Key events", "Total revenue"])
        for k in sorted(agg, key=lambda k: -agg[k][0]):
            a = agg[k]
            w.writerow([k[0], k[1], a[0], a[1], a[2], f"{a[3]:.2f}"])

    # 4. AI sources by landing page, last 28 days
    agg = {}
    for d, src, ch, page, s, e, b, rev, dup, bc in full:
        if d >= P2_START and src in AI_GROWTH:
            key = (src.split(" / ")[0], page)
            a = agg.setdefault(key, [0, 0, 0, 0.0])
            a[0] += s; a[1] += e; a[2] += b + dup + bc; a[3] += rev
    with open(os.path.join(OUT, "ai-sources-landing-pages-28d.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Session source", "Landing page + query string", "Sessions", "Engaged sessions", "Key events", "Total revenue"])
        for k in sorted(agg, key=lambda k: -agg[k][0]):
            a = agg[k]
            w.writerow([k[0], k[1], a[0], a[1], a[2], f"{a[3]:.2f}"])

    # 5. events report, last 28 days
    last = [x for x in full if x[0] >= P2_START]
    sess = sum(x[4] for x in last)
    buys = sum(x[6] for x in last)
    dup = sum(x[8] for x in last)
    bc = sum(x[9] for x in last)
    r3 = random.Random(11)
    users = int(sess * .78)
    events = [
        ("page_view", int(sess * 3.1), users, ""),
        ("session_start", sess, users, ""),
        ("user_engagement", int(sess * 2.2), int(users * .74), ""),
        ("scroll", int(sess * 1.3), int(users * .55), ""),
        ("first_visit", int(users * .71), int(users * .71), ""),
        ("view_item", int(sess * .92), int(users * .41), ""),
        ("add_to_cart", int(bc * 1.9), int(bc * 1.2), ""),
        ("begin_checkout", bc, int(bc * .86), bc),
        ("add_payment_info", int(bc * .55), int(bc * .5), ""),
        ("purchase", buys, int(buys * .97), buys),
        ("sign_up", 412, 398, ""),
        ("Purchase", dup, int(dup * .97), dup),
    ]
    with open(os.path.join(OUT, "events-28d.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Event name", "Event count", "Total users", "Key events"])
        for e in sorted(events, key=lambda e: -e[1]):
            w.writerow(e)
    with open(os.path.join(OUT, "key-events-admin.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Key event", "Counting method", "Marked as key event"])
        w.writerow(["purchase", "Once per event", "2024-03-11"])
        w.writerow(["Purchase", "Once per event", "2023-06-02"])
        w.writerow(["begin_checkout", "Once per event", "2025-01-20"])
        w.writerow(["generate_lead", "Once per session", "2024-03-11"])

    # 6. purchases by transaction ID, last 28 days
    tx = []
    nid = 104100
    ordered = sorted([x for x in last if x[6]], key=lambda x: x[0])
    per_day = {}
    for x in ordered:
        per_day.setdefault(x[0], [0, 0.0])
        per_day[x[0]][0] += x[6]; per_day[x[0]][1] += x[7]
    not_set = [0, 0.0]
    doubles = 0
    for d in sorted(per_day):
        n, rev = per_day[d]
        avg = rev / n
        k = 0
        while k < n:
            amount = round(avg * r3.uniform(.7, 1.3), 2)
            if not_set[0] < 16 and r3.random() < .03:
                not_set[0] += 1; not_set[1] += amount; k += 1
                continue
            if doubles < 11 and k + 1 < n and r3.random() < .03:
                tx.append((str(nid), d, 2, round(amount * 2, 2))); nid += 1; doubles += 1; k += 2
                continue
            tx.append((str(nid), d, 1, amount)); nid += 1; k += 1
    total_rev = sum(x[7] for x in last)
    written = sum(t[3] for t in tx) + not_set[1]
    scale = total_rev / written
    with open(os.path.join(OUT, "purchases-by-transaction-28d.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Transaction ID", "Ecommerce purchases", "Purchase revenue"])
        w.writerow(["(not set)", not_set[0], f"{not_set[1] * scale:.2f}"])
        for t in tx:
            w.writerow([t[0], t[2], f"{t[3] * scale:.2f}"])
    print("purchases", buys, "rows", len(tx), "not set", not_set[0], "doubles", doubles)


if __name__ == "__main__":
    main()
