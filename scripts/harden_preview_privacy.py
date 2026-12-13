#!/usr/bin/env python3
"""Apply prospective referrer privacy to the existing offline preview.

This reads local files only. It does not recapture the original website,
change access permissions, remove credits, or alter any past request logs.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
POLICY = '<meta name="referrer" content="no-referrer"/>'
OLD_CREDIT = '<a href="https://brightervision.com">'
NEW_CREDIT = '<a href="https://brightervision.com" rel="noreferrer" referrerpolicy="no-referrer">'

def protect_frame(match):
    tag = match.group(0)
    if re.search(r'\breferrerpolicy\s*=', tag, re.I):
        return re.sub(r'\breferrerpolicy\s*=\s*([\"\x27]).*?\1',
                      'referrerpolicy="no-referrer"', tag, flags=re.I)
    return tag.replace('<iframe', '<iframe referrerpolicy="no-referrer"', 1)

changed = 0
for path in sorted((ROOT / 'dist').rglob('*.html')):
    original = path.read_text(encoding='utf-8')
    updated = original
    if POLICY not in updated:
        updated, count = re.subn(r'(<head\b[^>]*>)', lambda m: m[0] + POLICY,
                                 updated, count=1, flags=re.I)
        if count != 1:
            raise RuntimeError(f'Missing HTML head: {path}')
    updated = updated.replace(OLD_CREDIT, NEW_CREDIT)
    updated = re.sub(r'<iframe\b[^>]*>', protect_frame, updated)
    if updated != original:
        path.write_text(updated, encoding='utf-8')
        changed += 1
print(f'Applied future referrer privacy to {changed} HTML pages.')
