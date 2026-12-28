#!/usr/bin/env python3
"""Prepare a separate static launch folder. Does not deploy or change DNS."""
import argparse
import html
import json
import re
import shutil
from pathlib import Path
from urllib.parse import urlsplit
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--domain',required=True,help='Final HTTPS origin, for example https://illinoisbhg.com')
parser.add_argument('--forms',required=True,choices=['valant'],help='Replace disabled preview forms with secure Valant request/contact links')
parser.add_argument('--routing',default='preserve',choices=['preserve','static'],help='preserve: original query URLs using the bundled server; static: ordinary static host with archive-path redirects')
parser.add_argument('--output',default='publish',help='New output directory; must not already exist')
args=parser.parse_args()
domain=args.domain.rstrip('/')
parts=urlsplit(domain)
if parts.scheme!='https' or not parts.netloc or parts.path or parts.query or parts.fragment:
    parser.error('--domain must be an HTTPS origin with no path or query')
out=(ROOT/args.output).resolve()
if out.is_relative_to(ROOT/'dist'):
    parser.error('Keep any launch candidate outside the review folder.')
if out.exists():parser.error(f'Output already exists: {out}. Choose a new --output directory to preserve it.')

contact='''<section class="portable-form-notice" aria-label="Contact Illinois Behavioral Health Group">
<h2>Request an Appointment</h2>
<p>Use our secure appointment request to contact Illinois Behavioral Health Group about scheduling.</p>
<p style="margin:18px 0"><a class="btn" style="display:inline-block;text-decoration:none;padding:12px 24px;background:#607e9d;color:white" href="https://www.valant.io/prospectivepatient/IllinoisBehavioralHealth" target="_blank" rel="noopener">Request an Appointment</a></p>
<p>For questions about our services, call <a href="tel:8473299210">(847) 329-9210</a> or email <a href="mailto:support@illinoisbhg.com">support@illinoisbhg.com</a>.</p>
<p>Please use the <a href="https://www.valant.io/myio/IllinoisBehavioralHealth/login" target="_blank" rel="noopener">Client Portal</a> for existing patient communication.</p>
</section>'''
changed_forms=0
pages=json.loads((ROOT/'provenance/pages.json').read_text())
# Keep review-only pages out of search in both offline launch modes.
hold={'thank-you/index.html','staff/shimon-gendelman-lcpc/index.html'}
hold.update(page['output'] for page in pages if page.get('launch_hold'))

# A held article must be absent even for a visitor with the direct URL.
# Other holds (such as office pages) retain their existing noindex behavior.
review=ROOT/'dist'
drafts=set()
for page in pages:
    if not page.get('launch_hold'):
        continue
    rel=page['output']
    markup=(review/rel).read_text(encoding='utf-8')
    if 'BlogPosting' in markup or '<article class="reading">' in markup:
        slug=rel.removesuffix('/index.html')
        if not page.get('added_in_redesign') or not re.fullmatch(r'[a-z0-9-]+',slug) or urlsplit(page['source_url']).path!='/'+slug:
            parser.error(f'Check the held article route: {rel}')
        if set((review/slug).iterdir())!={review/rel}:
            parser.error(f'Check for other files under the held article: {slug}')
        drafts.add(slug)

# Only remove a complete draft card or a dedicated one-link teaser.
# Leave the surrounding markup intact and stop on unexpected references.
card=re.compile(r'<div class="post-wrap classic-left col-12">\s*'
                r'<article class="[^"]*\bstatus-draft\b[^"]*"[^>]*>'
                r'(?:(?!</?article\b).)*</article>\s*</div>',re.S)
teaser=re.compile(r'<p>[^<>.!]*<a href="/([a-z0-9-]+)">[^<>]+</a>\.</p>')
def without_drafts(value,output):
    if output=='blog/index.html':
        seen=[]
        def remove_card(match):
            links=re.findall(r'href="([^"]*)"',match[0])
            if len(links)!=3 or len(set(links))!=1 or not links[0].startswith('/') or links[0][1:] not in drafts:
                parser.error('Check the thumbnail, title and Read More links in a draft card')
            seen.append(links[0][1:])
            return ''
        value=card.sub(remove_card,value)
        if sorted(seen)!=sorted(drafts):
            parser.error('Draft cards and held articles disagree')
    if 'service-detail' in value:
        value=teaser.sub(lambda m: '' if m[1] in drafts else m[0],value)
    if 'status-draft' in value or any(slug in value for slug in drafts):
        parser.error(f'Unresolved draft reference in {output}')
    return value

def skip_articles(directory,names):
    return set(drafts).intersection(names) if Path(directory)==review else set()

shutil.copytree(review,out,ignore=skip_articles)
archive_links={}
for page in pages:
    source=urlsplit(page['source_url'])
    if source.query:
        archive_links['/'+page['output'].removesuffix('index.html')]=source.path+'?'+source.query

def restore_archive(match):
    value=html.unescape(match.group(2))
    parsed=urlsplit(value)
    path=parsed.path.rstrip('/')+'/'
    if path in archive_links and (not parsed.netloc or parsed.netloc==parts.netloc):
        target=archive_links[path]+('#'+parsed.fragment if parsed.fragment else '')
        return 'href='+match.group(1)+html.escape(target,quote=True)+match.group(1)
    return match.group(0)

for file in out.rglob('*.html'):
    output=file.relative_to(out).as_posix()
    value=without_drafts(file.read_text(encoding='utf-8'),output)
    value=value.replace('https://illinoisbhg.com',domain)
    if args.routing=='preserve':
        value=re.sub(r'''href=(["'])(.*?)\1''',restore_archive,value,flags=re.I)
    # Match archive metadata to the routing mode. Category and author filters
    # remain accessible and are omitted from the main search sitemap.
    alias='/'+output.removesuffix('index.html')
    if alias in archive_links:
        public=domain+(archive_links[alias] if args.routing=='preserve' else alias)
        escaped=html.escape(public,quote=True)
        value=value.replace('href="'+domain+'/blog" rel="canonical"', 'href="'+escaped+'" rel="canonical"')
        value=value.replace('property="og:url" content="'+domain+alias+'"', 'property="og:url" content="'+escaped+'"')
        value=value.replace('"'+domain+alias+'#webpage"', '"'+public+'#webpage"')
        value=value.replace('"url":"'+domain+alias+'"', '"url":"'+public+'"')
    if file.name!='404.html' and output not in hold:
        value=re.sub(r'<meta\b(?=[^>]*\bname=[\"\x27]robots[\"\x27])[^>]*>','',value,flags=re.I)
    value,count=re.subn(r'<form\b(?=[^>]*data-portable-form)[^>]*>[\s\S]*?</form>',contact,value,flags=re.I)
    changed_forms+=count
    if count:
        value=value.replace('please complete the form below.','please use the contact options below.')
        value=re.sub(r'<p[^>]*>\s*Please note by providing a telephone number and submitting this form[\s\S]*?</p>','',value,flags=re.I)
    file.write_text(value,encoding='utf-8')

for name in ('_headers','.htaccess'):
    file=out/name
    if file.exists():
        text=file.read_text()
        text='\n'.join(line for line in text.splitlines() if 'X-Robots-Tag' not in line)+'\n'
        file.write_text(text)

urls=[]
class CanonicalParser(HTMLParser):
    def __init__(self):super().__init__();self.canonical=None
    def handle_starttag(self,tag,attrs):
        values=dict(attrs)
        if tag=='link' and values.get('rel')=='canonical':self.canonical=values.get('href')

for page in pages:
    if page['output'] in hold or page['output'].startswith(('blog/author/','blog/category/')):
        continue
    cp=CanonicalParser();cp.feed((out/page['output']).read_text())
    url=cp.canonical or domain+(urlsplit(page['source_url']).path or '/')
    if url not in urls:urls.append(url)
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+html.escape(url)+'</loc></url>\n' for url in urls)+'</urlset>\n')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+domain+'/sitemap.xml\n')
if args.routing=='preserve':
    (out/'assets/portable.js').write_text('// Production uses original URLs through scripts/serve.mjs or equivalent server routing.\n')
print(f'Prepared {out}\nPages: {len(list(out.rglob("*.html")))}\nForms replaced with Valant contact panels: {changed_forms}\nRouting mode: {args.routing}\nSearch indexing enabled only for launch content in the separate output. The confirmation, unlisted profile, pages on hold and error page remain excluded.\nReview docs/MIGRATION.md and docs/ROUTING.md, and test your chosen host before switching DNS.')
