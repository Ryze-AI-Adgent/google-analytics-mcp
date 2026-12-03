import argparse
import csv
from pathlib import Path


DESCRIPTION = "Compare GA4 sessions and key events by channel and landing page."


def analyze(args):
    groups = {}
    fields = "period,channel,landing_page,sessions,key_events"
    for row in read_rows(args.input, fields):
        period = row["period"]
        key = (row["channel"], row["landing_page"])
        totals = tuple(int(row[field]) for field in ("sessions", "key_events"))
        if period not in {"previous", "current"} or min(totals) < 0:
            raise ValueError("invalid period or negative count")
        values = groups.setdefault(key, {})
        if period in values:
            raise ValueError(f"duplicate period for {key}")
        values[period] = totals
    lines = ["GA4 change by channel and landing page"]
    for (channel, page), values in sorted(groups.items()):
        for period in ("previous", "current"):
            if period not in values:
                raise ValueError(f"missing {period} period for {channel} / {page}")
        before_sessions, before_events = values["previous"]
        after_sessions, after_events = values["current"]
        event_rate = lambda events, sessions: f"{events}/{sessions} ({events / sessions:.1%})" if sessions else "undefined (0 sessions)"
        lines.append(
            f"{channel} | {page} | sessions {after_sessions - before_sessions:+d} | "
            f"key events {after_events - before_events:+d} | "
            f"{event_rate(before_events, before_sessions)} -> {event_rate(after_events, after_sessions)}"
        )
    return lines


def read_rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != fields.split(","):
            raise ValueError(f"expected columns: {fields}")
        rows = list(reader)
    if not rows or any(None in row or not all(row.values()) for row in rows):
        raise ValueError("CSV has no data or contains incomplete rows")
    return rows


def main():
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        lines = analyze(args)
    except (OSError, ValueError, ArithmeticError) as error:
        parser.exit(2, f"Input error: {error}\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
