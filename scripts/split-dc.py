#!/usr/bin/env python3
"""Split the aggregated DC document(s) into per-post dc.xml files.

Hugo renders <base>/dc.xml (and <base>/en/dc.xml) via
'layouts/home.dc-xml.xml': one '<record path="...">' per post page, where
the path attribute is the page's RelPermalink. This script writes
<base>/<path>dc.xml for every record — the per-post Dublin Core files the
ResourceSync Resource Lists reference via 'rs:ln rel="describedby"'
(ANSI/NISO Z39.99-2017 §14.5).

Runs after the deploy cleanup in scripts/post-build.sh: that cleanup
removes every nested directory under docs/post (blog content is served by
the blog origins), so the DC files must be (re)created afterwards.
"""

import os
import sys
import xml.etree.ElementTree as ET

ET.register_namespace("oai_dc", "http://www.openarchives.org/OAI/2.0/oai_dc/")
ET.register_namespace("dc", "http://purl.org/dc/elements/1.1/")
ET.register_namespace("xsi", "http://www.w3.org/2001/XMLSchema-instance")


def split_document(base, aggregate):
    """Write one dc.xml per <record> of the aggregated document."""
    count = 0
    for record in ET.parse(aggregate).getroot().findall("record"):
        rel = (record.get("path") or "").strip("/")
        if not rel:
            print(f"split-dc: record without path in {aggregate}, skipping", file=sys.stderr)
            continue
        # The path must be a directory-style page URL. File-style URLs
        # (e.g. 'print.html' for pages without an HTML output, or rendered
        # JSON indices) cannot host a dc.xml next to them — skip those.
        if rel.endswith((".html", ".json", ".xml", ".csv")):
            print(f"split-dc: file-style path '{rel}' in {aggregate}, skipping", file=sys.stderr)
            continue
        metadata = record.find("metadata")
        if metadata is None:
            print(f"split-dc: record without metadata in {aggregate}, skipping", file=sys.stderr)
            continue
        target = os.path.join(base, rel, "dc.xml")
        target_dir = os.path.dirname(target)
        if os.path.exists(target_dir) and not os.path.isdir(target_dir):
            print(f"split-dc: '{target_dir}' exists and is not a directory, skipping", file=sys.stderr)
            continue
        os.makedirs(target_dir, exist_ok=True)
        with open(target, "wb") as fh:
            fh.write('<?xml version="1.0" encoding="utf-8"?>\n'.encode("utf-8"))
            fh.write(ET.tostring(metadata, encoding="unicode").encode("utf-8"))
            fh.write(b"\n")
        count += 1
    return count


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "docs"
    total = 0
    for aggregate in ("dc.xml", os.path.join("en", "dc.xml")):
        path = os.path.join(base, aggregate)
        if not os.path.isfile(path):
            print(f"split-dc: {path} not found, skipping")
            continue
        count = split_document(base, path)
        print(f"split-dc: {count} records from {path}")
        total += count
    print(f"split-dc: {total} dc.xml files written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
