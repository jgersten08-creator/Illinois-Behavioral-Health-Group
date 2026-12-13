#!/usr/bin/env python3
"""Check local HTML/CSS resources and required capture coverage (no HTTP requests)."""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--directory',default='dist')
args=parser.parse_args()
dist=(ROOT/args.directory).resolve()
missing=[];remote_assets=[];local_links=0;pages=0;forms=0
expected=json.loads((ROOT/'provenance/pages.json').read_text())

def check(value,file,kind):
    global local_links
    value=value.strip();p=urlsplit(value)
    if not value or value.startswith(('#','data:','mailto:','tel:','javascript:')):return
    if p.netloc:
        if any(x in p.netloc for x in ('brightervisionclients.com','brightervisionthemeassetsprod.com','fonts.googleapis.com','fonts.gstatic.com','code.jquery.com','pro.fontawesome.com')) and kind!='a':
            remote_assets.append({'file':str(file.relative_to(dist)),'url':value,'kind':kind})
        return
    if p.scheme:return
    local_links+=1
    file_path=dist/unquote(p.path.lstrip('/')) if p.path.startswith('/') else file.parent/unquote(p.path)
    if not file_path.exists() and not (file_path/'index.html').exists():
        missing.append({'file':str(file.relative_to(dist)),'target':value,'kind':kind})

class Parse(HTMLParser):
    def __init__(self,file):super().__init__();self.file=file;self.style=False
    def handle_starttag(self,tag,attrs):
        global forms
        a=dict(attrs)
        if tag=='form':forms+=1
        if tag=='style':self.style=True
        for key in ('href','src','poster','data-src','data-background','data-image-src'):
            if key in a and not (tag=='link' and a.get('rel')=='canonical'):check(a[key],self.file,tag)
        if 'style' in a:
            for value in re.findall(r'''url\(\s*['"]?([^)'"\s]+)''',a['style']):check(value,self.file,'inline-css')
    def handle_endtag(self,tag):
        if tag=='style':self.style=False
    def handle_data(self,value):
        if self.style:
            for item in re.findall(r'''url\(\s*['"]?([^)'"\s]+)''',value):check(item,self.file,'inline-css')

for file in dist.rglob('*.html'):
    pages+=1;p=Parse(file);p.feed(file.read_text(encoding='utf-8'))
for file in dist.rglob('*.css'):
    for item in re.findall(r'''url\(\s*['"]?([^)'"\s]+)''',file.read_text(errors='replace')):check(item,file,'css')
coverage_missing=[page['output'] for page in expected if not (dist/page['output']).is_file()]
known=[item for item in missing if urlsplit(item['target']).path.rstrip('/')=='/austim-testing-northfield-il']
missing=[item for item in missing if item not in known]
result={'html_pages':pages,'expected_pages':len(expected),'coverage_missing':coverage_missing,'local_references_checked':local_links,'missing_local_references':missing,'known_original_broken_links':known,'remaining_remote_asset_references':remote_assets,'forms':forms,'bytes':sum(p.stat().st_size for p in dist.rglob('*') if p.is_file())}
report=ROOT/'provenance'/'validation.json';report.write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
raise SystemExit(1 if coverage_missing or missing or remote_assets else 0)
