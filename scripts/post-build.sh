#!/usr/bin/env bash

# iCalendar export: the gated post set (archive filter) is rendered by
# 'layouts/home.calendardata.json'; this converts it to
# '/projektemacher.ics' — replacing the theme's PyHugo walker, which could
# not apply the blog-level archive exclusions.
$PYTHON scripts/post-calendar.py "$PWD/docs" > docs/projektemacher.ics

find docs/post -type d -mindepth 2 -exec rm -rf {} \;
find docs/ -name 'index.json' -exec rm {} \;
rm -rf docs/tags/*

# Split the aggregated DC documents into per-post dc.xml files (the
# ResourceSync 'describedby' targets). Must run AFTER the cleanup above,
# which removes every nested directory under docs/post.
$PYTHON scripts/split-dc.py "$PWD/docs"
