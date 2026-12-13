#!/usr/bin/env python3
"""Record original page metadata and compare it with the portable copy."""
import csv
import hashlib
import json
import os
import re
from pathlib import Path
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
CACHE=Path(os.environ.get('IBHG_CAPTURE_CACHE','/workspace/scratch/c97b3655e2ed/capture'))
pages=json.loads((CACHE/'page-manifest.json').read_text())
rows=[];differences=[]

def extract(s):
    meta=s.find('meta',attrs={'name':'description'})
    canonical=s.find('link',rel='canonical')
    return {
        'title':s.title.get_text(' ',strip=True) if s.title else '',
        'description':meta.get('content','') if meta else '',
        'canonical':canonical.get('href','') if canonical else '',
        'h1':' | '.join(h.get_text(' ',strip=True) for h in s.find_all('h1')),
    }

for url,p in pages.items():
    original=Path(p['raw_file']).read_text()
    captured=(ROOT/'dist'/p['output']).read_text()
    old=extract(BeautifulSoup(original,'html.parser'))
    new=extract(BeautifulSoup(captured,'html.parser'))
    for key in old:
        if old[key]!=new[key]:differences.append({'url':url,'field':key,'original':old[key],'copy':new[key]})
    rows.append({'source_url':url,'local_file':p['output'],**old,'original_sha256':hashlib.sha256(original.encode()).hexdigest()})

with (ROOT/'provenance/seo-baseline.csv').open('w',newline='',encoding='utf-8-sig') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
result={'pages_compared':len(rows),'fields_compared':['title','description','canonical','h1'],'differences':differences,'intentional_changes':['Private preview adds noindex, nofollow and blocks crawlers. Remove before public launch.','Invalid placeholder ProfessionalService structured-data block removed.','Photos/fonts/styles/scripts/documents localized; original image URLs change.','Production analytics/chat/form submission disabled in preview.'],'not_available_from_public_capture':['Google Search Console performance and indexing history','Analytics account access and historical reports','Original server redirect rules and unlisted landing pages','Search Console HTML verification files not linked in public HTML','Vendor contract and licensed asset transfer rights']}
(ROOT/'provenance/seo-comparison.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
raise SystemExit(1 if differences else 0)
