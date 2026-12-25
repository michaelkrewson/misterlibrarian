#!/usr/bin/env python3
"""Rebuild only concordance.html, concordancia.html and conc/ (a full build.py run also uploads verse cards)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build  # noqa: E402

chapters = build.extract_source(build.DEFAULT_SOURCE)
build.detect_bare_verse_ids(chapters)          # without this, some chapters' verse anchors come out wrong
print("english: %d words, %d refs" % build.build_concordance(chapters))
print("spanish: %d words, %d refs" % build.build_concordance_es(build._es_panels()))
