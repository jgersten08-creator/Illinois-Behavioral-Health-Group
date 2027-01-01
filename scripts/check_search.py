"""Check the review and optionally offline launch candidates. No requests leave the machine."""
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from lxml import html, etree
import argparse, json, re, hashlib
root=Path(__file__).resolve().parents[1]
source=root/'dist'
origin='https://illinoisbhg.com'
records=json.loads((root/'provenance/pages.json').read_text())
holds={'staff/shimon-gendelman-lcpc/index.html','thank-you/index.html'}
office_holds={
    f'child-and-adolescent-therapy-{office}-il/index.html'
    for office in ('chicago','northfield','oak-brook')
}
draft_posts={
    'how-to-request-a-first-therapy-appointment/index.html',
    'how-to-schedule-couples-counseling/index.html',
    'questions-to-ask-when-school-suggests-testing/index.html',
    'what-to-text-a-grieving-friend-weeks-later/index.html',
    'why-do-i-replay-conversations/index.html',
    'online-therapy-without-privacy-at-home/index.html',
    'how-to-write-a-testing-referral-question/index.html',
    'what-to-bring-to-a-first-in-person-therapy-visit/index.html',
}
assert {row['output'] for row in records if row.get('launch_hold')}==(office_holds | draft_posts)
holds.update(office_holds | draft_posts)
skip_sitemap=('blog/category/','blog/author/')
def parse(file):
    return html.parse(str(file),html.HTMLParser(encoding='utf-8'))
def one(doc,query):
    vals=doc.xpath(query)
    assert len(vals)==1 and vals[0].strip(),(doc.docinfo.URL,query)
    return vals[0].strip()
def has_class(name):
    return f'contains(concat(" ",normalize-space(@class)," ")," {name} ")'
def check(folder,mode):
    seen_titles=set();seen_desc=set();wanted=set();stats=Counter()
    preview=mode=='review'
    omitted=set() if preview else draft_posts
    expected_drafts=len(draft_posts)-len(omitted)
    assert sum(not item.get("added_in_redesign") for item in records)==254
    assert len(list(folder.rglob('*.html')))==len(records)+1-len(omitted)
    if not preview:
        for rel in omitted:
            assert not (folder/rel).exists(),rel
        slugs={rel.removesuffix('/index.html') for rel in omitted}
        for file in folder.rglob('*.html'):
            markup=file.read_text(encoding='utf-8')
            assert 'status-draft' not in markup and not any(s in markup for s in slugs),file
        # Preserve the order and links of all published cards on the first page.
        published=f'//main//article[{has_class("status-publish")}]//h2/a/@href'
        original=parse(source/'blog/index.html').xpath(published)
        assert original and parse(folder/'blog/index.html').xpath('//main//article//h2/a/@href')==original
    for item in records:
        rel=item['output']
        if rel in omitted:
            continue
        u=item['source_url']
        doc=parse(folder/rel)
        title=one(doc,'//title/text()')
        desc=one(doc,'//meta[@name="description"]/@content')
        assert title not in seen_titles and desc not in seen_desc,(rel,title,desc)
        seen_titles.add(title);seen_desc.add(desc)
        assert '<br' not in desc and '<br' not in title
        assert one(doc,'//meta[@property="og:title"]/@content')==title
        assert one(doc,'//meta[@property="og:description"]/@content')==desc
        cover=one(doc,'//meta[@property="og:image"]/@content')
        assert cover.startswith(origin+'/assets/') and (folder/urlsplit(cover).path.lstrip('/')).is_file(),(rel,cover)
        canonical=one(doc,'//link[@rel="canonical"]/@href')
        expected=u
        if urlsplit(u).query:
            stats['archive URLs']+=1
            if mode=='static':expected=origin+'/'+rel.removesuffix('index.html')
            if preview:expected=origin+'/blog'
        assert canonical==expected,(rel,canonical,expected)
        graph=json.loads(one(doc,'//script[@type="application/ld+json"]/text()'))['@graph']
        page=graph[0]
        assert page['name']==title and page['description']==desc
        assert one(doc,'//meta[@property="og:url"]/@content')==page['url']
        if not preview:
            assert page['url']==canonical and page['@id']==canonical+'#webpage',(rel,page['url'],canonical)
        assert all('[' not in str(n.get('name','')) for n in graph)
        if rel in ('index.html','locations/index.html'):
            branches={n['address']['addressLocality'] for n in graph if n['@type']=='MedicalClinic'}
            assert branches=={'Chicago','Skokie','Northfield','Oak Brook'}
        if rel.startswith('staff/'):
            assert page['@type']=='ProfilePage' and page['mainEntity']['@type']=='Person'
            if 'stacey-lipson' in rel:assert page['mainEntity']['jobTitle']=='Chief Clinical Officer'
            stats['bios']+=1
        if doc.xpath('//article[@class="reading"]'):
            assert page['mainEntity']['@type']=='BlogPosting'
            if rel in draft_posts:
                post=page['mainEntity']
                assert item.get('added_in_redesign') and item.get('launch_hold')
                assert post['headline']==one(doc,'//main//h1/text()')
                assert 'datePublished' not in post and 'author' not in post
                assert post['publisher']['@id']==origin+'/#organization'
                publisher=next(n for n in graph if n.get('@id')==post['publisher']['@id'])
                credit='From '+publisher['name']
                assert one(doc,'//main//div[@class="byline"]/text()')==credit
                listing=parse(folder/'blog/index.html')
                row=listing.xpath('//main//article[.//h2/a[@href=$href]]',href=urlsplit(u).path)
                assert len(row)==1 and ' '.join(row[0].xpath('string(.//div[@class="post-info__meta"])').split())==credit
                assert doc.xpath('//main//a[@href="/appointment-request/#new-patient-request"]')
                assert post['image']==cover==origin+one(doc,'//main//figure/img/@src')
                assert row[0].xpath('.//img/@src')==[urlsplit(cover).path]
                # Require the shared photo frame and its matching background on both views.
                intro=doc.xpath(f'//main//div[{has_class("story-intro")}]')
                assert len(intro)==1,rel
                for frame in (row[0],intro[0]):
                    assert 'blog-feature' in frame.get('class','').split() and frame.get('data-scene'),rel
                    assert f'--landscape:url({urlsplit(cover).path})' in frame.get('style','').replace(' ',''),rel
                assert row[0].xpath('.//a[normalize-space(.)="Read More"]/@href')==[urlsplit(u).path]
                stats['drafts']+=1
            else:
                assert page['mainEntity']['datePublished']
                stats['articles']+=1
            assert one(doc,'//nav[@class="post-next"]/a[@class="relevant"]/@href')
        group=next(n for n in graph if n.get('@id')==origin+'/#organization')
        identifier=group['identifier']
        assert identifier['propertyID']=='NPI' and identifier['value']=='1881392678'
        assert identifier['url'] in group['sameAs']
        if rel=='insurances-accepted/index.html':
            assert one(doc,'//*[@id="provider-name"]//a/@href')==identifier['url']
            assert one(doc,'//*[@id="provider-name"]//a/text()')==identifier['value']
        # The visible navigation path and the structured path must agree.
        if page.get('breadcrumb'):
            crumb=next(n for n in graph if n.get('@id')==page['breadcrumb']['@id'])
            assert crumb['@type']=='BreadcrumbList'
            first,last=crumb['itemListElement']
            assert (first['position'],last['position'])==(1,2)
            assert first['item'].startswith(origin+'/')
            parent=urlsplit(first['item']).path
            assert (folder/parent.strip('/')/'index.html').is_file()
            assert any(link.rstrip('/')==parent for link in doc.xpath('//main//a/@href')),rel
            assert last['name']==' '.join(doc.xpath('string(//main//h1)').split()),rel
            assert last['item']==canonical,rel
            stats['breadcrumb trails']+=1
        if page.get('mainEntity',{}).get('@type')=='Service':
            service=page['mainEntity']
            assert service['name']==' '.join(doc.xpath('string(//main//h1)').split()),rel
            assert service['description']==desc and service['url']==canonical,rel
        assert not doc.xpath('//main//a[@rel="nofollow" and starts-with(@href,"/") and not(starts-with(@href,"/assets/"))]'),rel
        assert not doc.xpath('//img[not(@width) or not(@height)]'),rel
        for dest in ('/assessments#adhd-testing','/assessments#autism-testing','/counseling-for-anxiety','/therapy-for-depression'):
            assert doc.xpath('//header//a[@href=$url]',url=dest), (rel,dest)
        if rel=='assessments/index.html':
            testing_groups={'adhd-testing':'ADHD testing','autism-testing':'Autism testing'}
            for kind,label in testing_groups.items():
                targets=doc.xpath('//main//*[@id=$target]',target=kind)
                assert len(targets)==1,(rel,kind)
                target=targets[0]
                headings=target.xpath('./h3')
                assert len(headings)==1 and ' '.join(headings[0].text_content().split())==label+' in Skokie and Oak Brook',(rel,kind)
                description=headings[0].getnext()
                assert description is not None and description.tag=='p' and description.text_content().strip(),(rel,kind)
                assert not target.xpath(f'./p[{has_class("testing-offices")}]'),(rel,kind)

        if doc.xpath('//article[@class="reading"]') and 'ADHD' in doc.xpath('string(//main//h1)').upper():
            assert doc.xpath('//main//a[@href="/assessments#adhd-testing"]'),rel
            stats['ADHD article links']+=1
        if rel=='faqs/index.html':
            assert len(doc.xpath('//main//details[@id]'))==24
            assert doc.xpath('//main//details[@id="testing-locations"]//a[@href="tel:+18473299210"]')
        is_service=bool(doc.xpath(f'//main//*[{has_class("service-detail")}]'))
        if is_service or rel=='conditions-treated/index.html':
            topics=doc.xpath(f'//main/*[{has_class("topic-head")}]')
            assert len(topics)==1,rel
            topic=topics[0]
            options=topic.xpath(f'.//*[{has_class("topic-options")}]')
            if rel=='services/index.html':
                assert ' '.join(topic.xpath('string(.//h1)').split())=='Our services',rel
                assert not options and not topic.xpath('.//a|.//nav|.//button|.//select'),rel
            else:
                assert len(options)==1 and options[0].tag=='nav',rel
                links=topic.xpath('.//a')
                assert len(links)==1 and options[0].xpath('./*')==links,rel
                assert links[0].get('href')=='/services' and ' '.join(links[0].text_content().split())=='All services',rel
                assert not topic.xpath('.//button|.//select'),rel
                stats['service navigation links']+=1
            footer_booking=doc.xpath('//footer//a[@href="/appointment-request/"]')
            assert len(footer_booking)==1 and ' '.join(footer_booking[0].text_content().split())=='Request an Appointment',rel
            stats['service headers']+=1
            if is_service:stats['service pages with footer intake']+=1
            if rel=='online-therapy/index.html':
                body_booking=doc.xpath('//main//a[@href="/appointment-request/"]')
                assert len(body_booking)==1 and ' '.join(body_booking[0].text_content().split())=='Request a telehealth visit',rel
        blocked=bool(doc.xpath('//meta[@name="robots" and contains(@content,"noindex")]'))
        assert blocked==(preview or rel in holds),rel
        if not blocked and not rel.startswith(skip_sitemap):wanted.add(canonical)
        assert not doc.xpath('//form|//script[starts-with(@src,"http")]')
        stats['pages']+=1
    assert stats['drafts']==expected_drafts
    assert stats['breadcrumb trails']==305+expected_drafts and stats['ADHD article links']==10
    assert stats['articles']==68 and stats['bios']==48 and stats['service pages with footer intake']==190
    assert stats['service headers']==191 and stats['service navigation links']==190
    assert parse(folder/'404.html').xpath('//meta[@name="robots" and contains(@content,"noindex")]')
    assert ('Disallow: /' in (folder/'robots.txt').read_text())==preview
    assert ('noindex' in (folder/'_headers').read_text())==preview
    if preview:
        assert not (folder/'sitemap.xml').exists()
    else:
        locs=etree.parse(str(folder/'sitemap.xml')).xpath('//*[local-name()="loc"]/text()')
        assert set(locs)==wanted and len(locs)==len(wanted)
        assert (folder/'robots.txt').read_text().strip().endswith(origin+'/sitemap.xml')
        stats['sitemap entries']=len(locs)
    for asset in json.loads((root/'provenance/asset-manifest.json').read_text()):
        if asset.get('path','').startswith('assets/documents/'):
            assert hashlib.sha256((folder/asset['path']).read_bytes()).hexdigest()==asset['sha256']
            stats['downloads']=stats['downloads']+1
    assert stats['downloads']==7
    print(mode,dict(stats))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preserve',type=Path)
    parser.add_argument('--static',type=Path)
    options=parser.parse_args()
    check(source,'review')
    for mode,candidate in vars(options).items():
        if candidate:check(candidate,mode)
