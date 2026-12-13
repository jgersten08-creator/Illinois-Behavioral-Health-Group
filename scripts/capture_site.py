#!/usr/bin/env python3
"""Capture IBHG's public frontend into portable static files.

Dependencies: beautifulsoup4. No credentials, CMS access or form submissions.
Original URLs and checksums are recorded in provenance/asset-manifest.json.
"""
from __future__ import annotations
import concurrent.futures as cf
import hashlib, html, json, mimetypes, os, re, sys, time
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit, parse_qs, unquote, urlencode, parse_qsl
from urllib.request import Request, urlopen
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
CACHE = Path(os.environ.get('IBHG_CAPTURE_CACHE', '/workspace/scratch/c97b3655e2ed/capture'))
AUDIT = Path(os.environ.get('IBHG_INVENTORY', '/workspace/scratch/c97b3655e2ed/audit-inventory'))
ORIGIN = 'https://illinoisbhg.com'
ASSET_HOSTS = {'brightervisionclients.com','brightervisionthemeassetsprod.com','fonts.googleapis.com','fonts.gstatic.com','code.jquery.com','pro.fontawesome.com'}
SKIP_SCRIPT = ('googletagmanager.com','google-analytics.com','firebasestorage.googleapis.com','botsrv.com','recaptcha','bvcmsForms','getdeardoc.com','widgets.revue.us')
URL_RE = re.compile(r'''url\(\s*(['"]?)(.*?)\1\s*\)''', re.I)
ABS_RE = re.compile(r'''https?://[^\s<>"'\\)]+''')
UA = 'Mozilla/5.0 (compatible; IBHGWebsiteMigration/1.0)'
ASSETS: dict[str,dict] = {}
PAGES: dict[str,dict] = {}
ERRORS=[]

def stable(u):
    u=html.unescape(u).strip()
    p=urlsplit(u)
    return urlunsplit((p.scheme,p.netloc,p.path,p.query,''))

def key(u): return hashlib.sha256(u.encode()).hexdigest()[:18]

def request(u):
    req=Request(u,headers={'User-Agent':UA})
    with urlopen(req,timeout=45) as r:
        return r.read(), dict(r.headers), r.geturl()

def page_out(u):
    p=urlsplit(u)
    path=unquote(p.path).strip('/')
    if not path: return 'index.html'
    if p.query: return '_archives/'+key(u)+'/index.html'
    return path+'/index.html'

def save_page(u):
    fp=CACHE/'pages'/(key(u)+'.html')
    try:
        if fp.exists(): b=fp.read_bytes()
        elif u==ORIGIN+'/' and (CACHE/'home-original.html').exists():
            b=(CACHE/'home-original.html').read_bytes();fp.write_bytes(b)
        else:
            b,h,final=request(u); fp.write_bytes(b)
        return u,{'source_url':u,'raw_file':str(fp),'output':page_out(u),'bytes':len(b)}
    except Exception as e:return u,{'error':str(e)}

def asset_candidate(value,base):
    if not value or value.startswith(('data:','mailto:','tel:','#','javascript:')):return None
    u=stable(urljoin(base,value))
    p=urlsplit(u)
    if p.hostname in ASSET_HOSTS:return u
    if p.hostname in ('illinoisbhg.com','www.illinoisbhg.com') and p.path.startswith(('/wp-content/','/assets/')):return u
    return None

def clean_soup(raw):
    s=BeautifulSoup(raw,'html.parser')
    for tag in list(s.find_all('script')):
        src=tag.get('src',''); val=tag.string or ''
        if any(k in src for k in SKIP_SCRIPT) or 'gtag(' in val or 'dataLayer' in val or ('application/ld+json'==tag.get('type') and '[business]' in val):tag.decompose()
    for t in s.find_all('link',href=True):
        if t['href'].startswith('/wp-content/themes/paris/font-awesome/'):t.decompose()
    return s

def extract_assets(s,base):
    found=set()
    for t in s.find_all(True):
        for attr,val in t.attrs.items():
            if not isinstance(val,str):continue
            if attr in ('src','href','poster','data-src','data-lazy-src','data-background','data-background-image','data-image-src','content'):
                a=asset_candidate(val,base)
                if a:found.add(a)
            for m in URL_RE.finditer(val):
                a=asset_candidate(m[2],base)
                if a:found.add(a)
            for u in ABS_RE.findall(val):
                a=asset_candidate(u,base)
                if a:found.add(a)
        if t.name in ('style','script'):
            val=t.string or ''
            for m in URL_RE.finditer(val):
                a=asset_candidate(m[2],base)
                if a:found.add(a)
            if t.get('type')=='application/ld+json':
                for u in ABS_RE.findall(val):
                    a=asset_candidate(u,base)
                    if a:found.add(a)
    return found

def fetch_asset(u):
    meta_path=CACHE/'asset-meta'/(key(u)+'.json')
    raw_path=CACHE/'asset-raw'/key(u)
    try:
        if meta_path.exists() and raw_path.exists():
            info=json.loads(meta_path.read_text()); b=raw_path.read_bytes()
        else:
            b,h,final=request(u)
            typ=h.get('Content-Type',h.get('content-type','')).split(';')[0].strip()
            if typ=='text/html':raise ValueError('Asset returned HTML instead of asset data')
            cd=h.get('Content-Disposition',h.get('content-disposition','')) or parse_qs(urlsplit(u).query).get('response-content-disposition',[''])[0]
            filename=re.search(r'filename\*?=(?:UTF-8\x27\x27)?[\x22\x27]?([^;\x22\x27]+)',cd,re.I)
            name=unquote(filename[1]) if filename else Path(urlsplit(u).path).name or 'asset'
            name=re.sub(r'[^a-zA-Z0-9._-]+','-',name).strip('-')[:100] or 'asset'
            ext=Path(name).suffix
            typ_ext={'text/css':'.css','application/javascript':'.js','text/javascript':'.js','image/jpeg':'.jpg','image/png':'.png','image/webp':'.webp','image/gif':'.gif','image/svg+xml':'.svg','font/woff2':'.woff2','font/woff':'.woff','application/font-woff':'.woff','application/pdf':'.pdf','application/vnd.openxmlformats-officedocument.spreadsheetml.sheet':'.xlsx'}.get(typ)
            if not ext or len(ext)>8:
                ext=typ_ext or mimetypes.guess_extension(typ) or '.bin'
                name+=ext
            cat='images' if typ.startswith('image/') else 'styles' if ext=='.css' else 'scripts' if ext=='.js' else 'fonts' if ext in ('.woff','.woff2','.ttf','.eot','.otf') else 'documents' if ext in ('.pdf','.xlsx','.doc','.docx') else 'misc'
            stem=Path(name).stem
            local='assets/'+cat+'/'+stem+'-'+key(u)[:10]+ext
            info={'source_url':u,'path':local,'content_type':typ,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'raw_file':str(raw_path)}
            raw_path.write_bytes(b); meta_path.write_text(json.dumps(info,indent=2))
        out=DIST/info['path'];out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
        return u,info
    except Exception as e:return u,{'source_url':u,'error':str(e)}

def capture_pages():
    data=json.loads((AUDIT/'sitemap_inventory.json').read_text())
    urls=sorted(set([ORIGIN+'/']+[u for group in data.values() for u in group]))
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        for i,(u,v) in enumerate(pool.map(save_page,urls),1):
            if 'error' in v:ERRORS.append({'page':u,**v})
            else:PAGES[u]=v
            if i%20==0 or i==len(urls):print(f'Pages {i}/{len(urls)}',flush=True)
    # Reuse captured archives. Category captures are supplied by the inventory task.
    for n in range(2,18):
        fp=AUDIT/f'blog-page-{n}.html'
        if fp.exists():
            u=f'{ORIGIN}/blog?page={n}'
            PAGES[u]={'source_url':u,'raw_file':str(fp),'output':f'blog/page/{n}/index.html','bytes':fp.stat().st_size}
    extra=Path('/workspace/scratch/c97b3655e2ed/blog-portability/archive-map.json')
    if extra.exists():
        items=json.loads(extra.read_text())
        for item in items:
            u=item['source_url'];PAGES[u]=item
    (CACHE/'page-manifest.json').write_text(json.dumps(PAGES,indent=2))

def capture_assets():
    wanted=set()
    for u,p in PAGES.items():
        wanted.update(extract_assets(clean_soup(Path(p['raw_file']).read_text()),u))
    for round in range(6):
        pending=sorted(wanted-set(ASSETS))
        if not pending:break
        print(f'Asset pass {round+1}: {len(pending)} resources',flush=True)
        with cf.ThreadPoolExecutor(max_workers=8) as pool:
            for i,(u,v) in enumerate(pool.map(fetch_asset,pending),1):
                ASSETS[u]=v
                if 'error' in v:ERRORS.append(v)
                if i%40==0 or i==len(pending):print(f'Assets {i}/{len(pending)}',flush=True)
        for u,info in ASSETS.items():
            if 'error' in info or not info['path'].endswith('.css'):continue
            raw=Path(info['raw_file']).read_text(errors='replace')
            for m in URL_RE.finditer(raw):
                a=asset_candidate(m[2],u)
                if a:wanted.add(a)
            for val in re.findall(r'''@import\s+['"]([^'"]+)['"]''',raw):
                a=asset_candidate(val,u)
                if a:wanted.add(a)
    (CACHE/'asset-manifest.json').write_text(json.dumps(ASSETS,indent=2))

def localized(value,base):
    if value.startswith('#'):return value
    u=stable(urljoin(base,value))
    bits=urlsplit(u)
    if bits.hostname in ('illinoisbhg.com','www.illinoisbhg.com'):
        path=bits.path.rstrip('/') or '/'
        query=bits.query
        if path=='/blog':
            pairs=dict(parse_qsl(query))
            if pairs.get('page')=='1':pairs.pop('page',None)
            query=urlencode([(k,pairs[k]) for k in ('authors','categories','page') if k in pairs])
        u=urlunsplit(('https','illinoisbhg.com',path,query,''))
    if u in ASSETS and 'path' in ASSETS[u]:return '/'+ASSETS[u]['path']+('#'+urlsplit(value).fragment if urlsplit(value).fragment else '')
    if u in PAGES:
        out=PAGES[u]['output']
        if not urlsplit(u).query:
            target=urlsplit(u).path or '/'
        else:target='/'+out.removesuffix('index.html')
        return target+('#'+urlsplit(value).fragment if urlsplit(value).fragment else '')
    return value

def rewrite_css(raw,base):
    raw=URL_RE.sub(lambda m:'url('+m[1]+localized(m[2],base)+m[1]+')',raw)
    return re.sub(r'''(@import\s+['"])([^'"]+)(['"])''',lambda m:m[1]+localized(m[2],base)+m[3],raw)

def write_pages():
    for u,p in PAGES.items():
        s=clean_soup(Path(p['raw_file']).read_text())
        for t in s.find_all(True):
            for attr,val in list(t.attrs.items()):
                if not isinstance(val,str):continue
                if attr in ('src','href','poster','data-src','data-lazy-src','data-background','data-background-image','data-image-src'):
                    # SEO canonical URLs keep the production domain; navigation stays local.
                    if not(t.name=='link' and 'canonical' in t.get('rel',[])):t[attr]=localized(val,u)
                elif attr=='style':t[attr]=rewrite_css(val,u)
                elif 'brightervisionclients.com' in val or 'brightervisionthemeassetsprod.com' in val:
                    t[attr]=ABS_RE.sub(lambda m:localized(m[0],u),val)
            if t.name=='style' and t.string:t.string=rewrite_css(t.string,u)
            if t.name=='script' and t.get('type')=='application/ld+json' and t.string:
                t.string=ABS_RE.sub(lambda m:localized(m[0],u) if 'brightervisionclients.com' in m[0] else m[0],t.string)
        # Preserve the visual form but never transmit a preview submission to the live provider.
        for form in s.find_all('form'):
            if not form.select('[data-formaction]'):continue
            form['data-portable-form']='preview';form['action']='#';form['method']='post'
            for b in form.select('[data-formaction]'):
                for a in ('data-formaction','data-sitekey','data-redirecturl'):b.attrs.pop(a,None)
                b['type']='button';b['disabled']='';b['aria-disabled']='true'
            note=s.new_tag('div',attrs={'class':'portable-form-notice','role':'note'})
            note.append(BeautifulSoup('<p><strong>Preview: messages are not sent from this form.</strong><br>To request an appointment, <a href="https://www.valant.io/prospectivepatient/IllinoisBehavioralHealth" target="_blank" rel="noopener">use the secure appointment request</a> or call <a href="tel:8473299210">(847) 329-9210</a>.</p>','html.parser'))
            form.insert(0,note)
            for field in form.select('input,textarea,select'):field['disabled']=''
        if s.head:
            for old in s.head.find_all('meta',attrs={'name':'robots'}):old.decompose()
            s.head.append(s.new_tag('meta',attrs={'name':'robots','content':'noindex, nofollow'}))
            s.head.append(s.new_tag('link',rel='stylesheet',href='/assets/portable.css'))
        if s.body:s.body.append(s.new_tag('script',src='/assets/portable.js',defer=''))
        out=DIST/p['output'];out.parent.mkdir(parents=True,exist_ok=True);out.write_text(str(s),encoding='utf-8')
    for u,v in ASSETS.items():
        if 'path' in v and v['path'].endswith('.css'):
            (DIST/v['path']).write_text(rewrite_css(Path(v['raw_file']).read_text(errors='replace'),u))

def main():
    for part in ('pages','asset-meta','asset-raw'):(CACHE/part).mkdir(parents=True,exist_ok=True)
    DIST.mkdir(parents=True,exist_ok=True)
    capture_pages();capture_assets();write_pages()
    prov=ROOT/'provenance';prov.mkdir(exist_ok=True)
    (prov/'pages.json').write_text(json.dumps([{k:v for k,v in p.items() if k!='raw_file'} for p in PAGES.values()],indent=2))
    (prov/'asset-manifest.json').write_text(json.dumps([{k:v for k,v in a.items() if k!='raw_file'} for a in ASSETS.values()],indent=2))
    (prov/'capture-errors.json').write_text(json.dumps(ERRORS,indent=2))
    print(json.dumps({'pages':len(PAGES),'assets':sum('path' in a for a in ASSETS.values()),'errors':ERRORS,'total_asset_bytes':sum(a.get('bytes',0) for a in ASSETS.values())},indent=2),flush=True)

if __name__=='__main__':main()
