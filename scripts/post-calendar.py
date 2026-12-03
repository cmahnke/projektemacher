#!/usr/bin/env python3
"""Generate the Projektemacher iCalendar export from the Hugo-rendered
calendar data.

The gated post set — the archive filter, i.e. the same
'layouts/_partials/blog-posts.html' (type "archive") gate the archive page
and the Resource Lists' selection start from — is rendered by
'layouts/home.calendardata.json' into '<base>/calendar-data.json' (and
'<base>/en/calendar-data.json'). This script converts those records into
the all-day-event calendar the site publishes at '/projektemacher.ics'.

It replaces the theme's PyHugo file-walker
(themes/projektemacher-base/scripts/post-calendar.py), which parsed raw
front matter and could not apply the blog-level 'archive: false'
exclusions. Gate parity is by construction: Hugo computes the set, this
script only formats it. Exits non-zero when the rendered JSON is missing —
a silently stale .ics would be worse than a failed build step.
"""

import json
import os
import sys
from datetime import datetime, timedelta

from icalendar import Calendar, Event

DEFAULT_BLOG = "Projektemacher"


def load_records(base):
    """Read both language renderings; dedupe by (path, lang)."""
    records = {}
    aggregates = ("calendar-data.json", os.path.join("en", "calendar-data.json"))
    for aggregate in aggregates:
        path = os.path.join(base, aggregate)
        if not os.path.isfile(path):
            if aggregate == aggregates[0]:
                sys.exit(f"post-calendar: {path} not found — run hugo first")
            continue
        with open(path, encoding="utf-8") as fh:
            for record in json.load(fh):
                key = (record.get("path"), record.get("lang"))
                records[key] = record
    return list(records.values())


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "docs"
    records = load_records(base)

    cal = Calendar()
    cal.add("prodid", "-//Projektemacher Calendar//projektemacher.org//")
    cal.add("version", "2.0")

    for record in records:
        day = datetime.strptime(record["date"], "%Y-%m-%d").date()
        event = Event()
        event.add("summary", record.get("title") or "Untitled")
        event.add("categories", [record.get("blog") or DEFAULT_BLOG])
        event.add("dtstart", datetime.combine(day, datetime.min.time()))
        event.add("dtend", datetime.combine(day + timedelta(days=1), datetime.min.time()))
        cal.add_component(event)

    sys.stdout.buffer.write(cal.to_ical())
    return 0


if __name__ == "__main__":
    sys.exit(main())
