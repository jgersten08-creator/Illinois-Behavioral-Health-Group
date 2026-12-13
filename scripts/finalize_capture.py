#!/usr/bin/env python3
"""Resolve known source defects and add a proper static error document."""
import json,re
from pathlib import Path
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1];DIST=ROOT/'dist'
fixes=[]
known=('add-adhd-counseling','autism','conditions-treated','counseling-for-anxiety','ptsd')
for f in DIST.rglob('*.html'):
    data=f.read_text()
    for slug in known:
        bad='https://brightervisionthemeassetsprod.com/'+slug
        if bad in data:
            data=data.replace(bad+'/', '/'+slug).replace(bad,'/'+slug)
            fixes.append({'page':str(f.relative_to(DIST)),'original':bad,'replacement':'/'+slug,'reason':'Source page link incorrectly used the theme CDN instead of the existing content URL.'})
    f.write_text(data)

fallback=DIST/'assets/fallbacks';fallback.mkdir(exist_ok=True)
(fallback/'transparent.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1" height="1" viewBox="0 0 1 1"></svg>')
(fallback/'close.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16"><path d="M3 3l10 10M13 3L3 13" fill="none" stroke="white" stroke-width="2"/></svg>')
for f in DIST.rglob('*.css'):
    data=f.read_text()
    for name in ('bx_loader.gif','controls.png','times-solid-white.svg'):
        replacement='/assets/fallbacks/close.svg' if name=='times-solid-white.svg' else '/assets/fallbacks/transparent.svg'
        data=re.sub(r'''url\(\s*(['"]?)[^)]*?'''+re.escape(name)+r'''\1\s*\)''','url('+replacement+')',data)
    f.write_text(data)

s=BeautifulSoup((DIST/'client-forms/index.html').read_text(),'html.parser')
for m in s.find_all('main'):
    if not m.find_parent('main'):
        m.clear();m.append(BeautifulSoup('<section style="padding:90px 24px;text-align:center;max-width:900px;margin:auto"><h1>We couldn’t find that page.</h1><p>Please use the navigation to find the information you need, or contact our office at (847) 329-9210.</p><p><a class="btn" href="/">Return to the homepage</a></p></section>','html.parser'))
        break
if s.title:s.title.string='Page not found | Illinois Behavioral Health Group'
for c in s.find_all('link',rel='canonical'):c.decompose()
(DIST/'404.html').write_text(str(s))
(ROOT/'provenance/source-fixes.json').write_text(json.dumps({'corrected_links':fixes,'unused_missing_theme_images':'Two unused slider image references use a transparent local fallback; unused error-close icon uses a local SVG.','known_source_broken_links':[{'page':'/autism','target':'/austim-testing-northfield-il','status':'404 on the original site; preserved as an unresolved original content issue.'}]},indent=2))
print('Finalized source link corrections, local fallbacks, and custom 404.')
