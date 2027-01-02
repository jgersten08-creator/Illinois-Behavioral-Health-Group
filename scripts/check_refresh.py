"""Check the published patient routes and navigation without making any network requests."""
from lxml import html
from pathlib import Path
from urllib.parse import urlsplit
from collections import Counter
def has_class(name):
    return f'contains(concat(" ",normalize-space(@class)," ")," {name} ")'
root = Path('dist')
docs = {}
for path in root.rglob('*.html'):
    key = '/'+str(path.relative_to(root)).replace('index.html','').rstrip('/')
    docs[key] = html.parse(str(path),parser=html.HTMLParser(encoding='utf-8'))
counter=Counter()
for path,doc in docs.items():
    assert len(doc.xpath('//main//h1'))==1, path
    assert doc.xpath('//meta[@name="robots" and contains(@content,"noindex")]'), path
    assert not doc.xpath('//form|//a[contains(@href,"brightervision")]'),path
    assert len(doc.xpath('//header//a[@class="brand"]/img'))==1, path
    assert not doc.xpath('//footer//a[@class="brand"]|//footer//div[@class="foot-head"]'),path
    for action in doc.xpath('//footer//a[normalize-space(.)="Request an Appointment"]'):
        assert action.getparent().get('class')=='foot-contact' and action.getprevious() is None,path
        assert action.getnext().get('href')=='tel:+18473299210',path
    assert not doc.xpath('//nav[@id="nav"]//details//a[@href="/insurances-accepted" or @href="/#approach"]'),path
    for link in doc.xpath('//a'):
        raw=link.get('href','')
        url=urlsplit(raw)
        if url.netloc or url.scheme:continue
        dest = (url.path.rstrip('/') or '/') if url.path else path
        if url.fragment:
            assert dest in docs and docs[dest].xpath('//*[@id=$id]',id=url.fragment), (path,raw)
            counter['local anchors']+=1
    for link in doc.xpath('//a[normalize-space(.)="Request an Appointment"]'):
        assert link.get('href') in ('/appointment-request/','/appointment-request/#new-patient-request','#intake-options'),path
        counter['appointment links']+=1
    for link in doc.xpath('//a[contains(@href,"/myio/")]'):
        assert 'portal' in link.text_content().lower(), path
        counter['client portal links']+=1
    counter['pages including 404']+=1
assert len(docs['/appointment-request'].xpath('//main//a[contains(@href,"/prospectivepatient/")]'))==1
intake = docs['/appointment-request']
assert intake.xpath('//*[@id="intake-options"]/section[1][@id="new-patient-request"]//a[contains(@href,"/prospectivepatient/")]')
for path in ('/changing-insurance-during-adhd-testing-skokie-il','/autism-paratransit-oak-brook-il','/apprenticeship-test-adhd-skokie-il','/autism-high-school-transition-oak-brook-il','/homeschool-learning-evaluation-skokie-il','/puns-autism-evaluation-oak-brook-il','/school-records-from-abroad-skokie-il','/writing-difficulties-skokie-il','/autism-evaluation-recreation-oak-brook-il','/early-intervention-transition-autism-skokie-il','/adhd-testing-authorization-denied-oak-brook-il','/explaining-testing-results-to-children-oak-brook-il','/assessments','/autism-testing-work-accommodations-skokie-il','/act-accommodations-adhd-testing-oak-brook-il','/learning-disability-testing','/changing-testing-offices-oak-brook-il','/reading-help-skokie-il','/adhd-testing-skokie-il','/adhd-testing-oak-brook-il','/autism-testing-skokie-il','/austism-testin-oak-brook-il'):
    assert docs[path].xpath('//main//a[@href="/appointment-request/#new-patient-request" and normalize-space(.)="Request a Testing Appointment"]'),path
# Check both directions so each landing page is reachable from the appropriate service and office.
for path, sources in {
    '/adhd-support-apprentices-skokie-il': ('/therapy-skokie-il', '/adult-adhd-counseling-skokie-il', '/add-adhd-counseling'),
    '/mealtime-conflict-parent-coaching-northfield-il': ('/therapy-northfield-il', '/parenting-coaching', '/family-therapy'),
    '/school-morning-stomachaches-oak-brook-il': ('/therapy-oak-brook-il', '/therapy-for-anxiety-oak-brook-il', '/counseling-for-anxiety'),
    '/autism-testing-two-languages-skokie-il': ('/therapy-skokie-il', '/autism-testing-skokie-il', '/autism-evaluation-skokie'),
    '/grief-and-practical-help-northfield-il': ('/therapy-northfield-il', '/grief-bereavement-counseling'),
    '/turning-18-during-adhd-testing-skokie-il': ('/therapy-skokie-il', '/adhd-testing-skokie-il', '/psychological-testing-therapy-in-skokie-il'),
    '/parent-coaching-repeated-questions-skokie-il': ('/therapy-skokie-il', '/parenting-coaching'),
    '/therapy-after-breakup-chicago-il': ('/therapy-chicago-il', '/individual-therapist-chicago-il'),
    '/adhd-questionnaires-pediatrician-skokie-il': ('/therapy-skokie-il', '/adhd-testing-skokie-il'),
    '/family-visits-after-moving-northfield-il': ('/therapy-northfield-il', '/family-therapy'),
    '/adhd-testing-plan-year-oak-brook-il': ('/therapy-oak-brook-il', '/adhd-testing-oak-brook-il'),
    '/keeping-your-therapist-new-insurance-chicago-il': ('/therapy-chicago-il', '/insurances-accepted'),
    '/school-pickup-child-therapy-skokie-il': ('/therapy-skokie-il', '/therapist-for-children-skokie-il'),
    '/couples-counseling-downsizing-northfield-il': ('/therapy-northfield-il', '/couples-counseling-northfield-il'),
    '/grief-after-a-friend-dies-chicago-il': ('/therapy-chicago-il', '/grief-bereavement-counseling'),
    '/oakton-placement-adhd-skokie-il': ('/therapy-skokie-il', '/adhd-testing-skokie-il'),
    '/request-autism-testing-without-calling-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/returning-to-school-after-absence-northfield-il': ('/therapy-northfield-il', '/therapy-for-anxiety-northfield-il'),
    '/music-audition-anxiety-chicago-il': ('/therapy-chicago-il', '/therapy-for-anxiety-chicago-il'),
    '/couples-counseling-job-loss-oak-brook-il': ('/therapy-oak-brook-il', '/couples-counseling'),
    '/nclex-adhd-accommodations-skokie-il': ('/therapy-skokie-il', '/adhd-testing-skokie-il'),
    '/anxiety-after-a-scam-northfield-il': ('/therapy-northfield-il', '/therapy-for-anxiety-northfield-il'),
    '/counseling-after-nicu-oak-brook-il': ('/therapy-oak-brook-il', '/counseling-for-new-mothers'),
    '/anxiety-after-eviction-notice-chicago-il': ('/therapy-chicago-il', '/therapy-for-anxiety-chicago-il'),
    '/anxiety-speaking-english-skokie-il': ('/therapy-skokie-il', '/therapy-for-anxiety-in-skokie-il'),
    '/out-of-state-insurance-therapy-chicago-il': ('/therapy-chicago-il', '/insurances-accepted'),
    '/school-and-pediatrician-testing-questions-skokie-il': ('/therapy-skokie-il', '/assessments'),
    '/counseling-during-dialysis-northfield-il': ('/therapy-northfield-il', '/individual-therapy'),
    '/sibling-support-autism-evaluation-oak-brook-il': ('/therapy-oak-brook-il', '/family-therapy'),
    '/helping-a-child-after-pet-loss-chicago-il': ('/therapy-chicago-il', '/grief-bereavement-counseling'),
    '/counseling-for-spouses-during-hospice-northfield-il': ('/therapy-northfield-il', '/individual-therapy'),
    '/early-intervention-transition-autism-skokie-il': ('/therapy-skokie-il', '/autism-testing-skokie-il'),
    '/adhd-testing-authorization-denied-oak-brook-il': ('/therapy-oak-brook-il', '/adhd-testing-oak-brook-il'),
    '/parent-support-after-coming-out-chicago-il': ('/therapy-chicago-il', '/parenting-coaching'),
    '/overnight-camp-anxiety-northfield-il': ('/therapy-northfield-il', '/therapy-for-anxiety-northfield-il'),
    '/parent-counseling-child-medical-visits-northfield-il': ('/therapy-northfield-il', '/individual-therapy'),
    '/school-records-from-abroad-skokie-il': ('/therapy-skokie-il', '/learning-disability-testing'),
    '/counseling-after-home-fire-chicago-il': ('/therapy-chicago-il', '/counseling-for-trauma'),
    '/counseling-after-neighborhood-shooting-chicago-il': ('/therapy-chicago-il', '/counseling-for-trauma'),
    '/autism-high-school-transition-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/parent-declines-help-northfield-il': ('/therapy-northfield-il', '/individual-therapy'),
    '/apprenticeship-test-adhd-skokie-il': ('/therapy-skokie-il', '/adhd-testing-skokie-il'),
    '/crime-victim-compensation-counseling-chicago-il': ('/therapy-chicago-il', '/counseling-for-trauma'),
    '/autism-paratransit-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/grief-before-pet-loss-northfield-il': ('/therapy-northfield-il', '/grief-bereavement-counseling'),
    '/changing-insurance-during-adhd-testing-skokie-il': ('/therapy-skokie-il', '/adhd-testing-skokie-il'),
    '/perimenopause-work-counseling-chicago-il': ('/therapy-chicago-il', '/womens-issues'),
    '/couples-counseling-retirement-oak-brook-il': ('/therapy-oak-brook-il', '/couples-counseling'),
    '/after-memory-screening-skokie-il': ('/therapy-skokie-il', '/psychological-testing-therapy-in-skokie-il'),
    '/counseling-after-parkinsons-diagnosis-northfield-il': ('/therapy-northfield-il', '/individual-therapy'),
    '/therapy-after-leaving-a-high-control-group-chicago-il': ('/therapy-chicago-il', '/counseling-for-trauma'),
    '/fear-of-flying-therapy-oak-brook-il': ('/therapy-oak-brook-il', '/therapy-for-anxiety-oak-brook-il'),
    '/child-fear-of-blood-draws-skokie-il': ('/therapy-skokie-il', '/therapy-for-anxiety-in-skokie-il'),
    '/transplant-waiting-list-counseling-northfield-il': ('/therapy-northfield-il', '/individual-therapy'),
    '/couples-counseling-before-baby-chicago-il': ('/therapy-chicago-il', '/couples-counseling'),
    '/adhd-counseling-bill-reminders-oak-brook-il': ('/therapy-oak-brook-il', '/add-adhd-counseling'),
    '/adult-autism-testing-after-sibling-diagnosis-skokie-il': ('/therapy-skokie-il', '/autism-testing-skokie-il'),
    '/counseling-after-spouse-moves-to-memory-care-northfield-il': ('/therapy-northfield-il', '/caregiver-counseling-northfield-il'),
    '/counseling-after-cta-harassment-chicago-il': ('/therapy-chicago-il', '/counseling-for-trauma'),
    '/autism-testing-before-kindergarten-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/adhd-testing-college-break-skokie-il': ('/therapy-skokie-il', '/adhd-testing-skokie-il'),
    '/counseling-adjusting-to-hearing-loss-northfield-il': ('/therapy-northfield-il', '/individual-therapy'),
    '/grief-counseling-after-coworker-dies-chicago-il': ('/therapy-chicago-il', '/grief-bereavement-counseling'),
    '/couples-counseling-chronic-pain-oak-brook-il': ('/therapy-oak-brook-il', '/couples-counseling'),
    '/caregiver-counseling-before-rehab-discharge-northfield-il': ('/therapy-northfield-il', '/caregiver-counseling-northfield-il'),
    '/therapy-while-waiting-for-cobra-chicago-il': ('/therapy-chicago-il', '/insurances-accepted'),
    '/parent-coaching-school-drill-anxiety-northfield-il': ('/therapy-northfield-il', '/parent-coaching-northfield-il'),
    '/youth-sports-anxiety-oak-brook-il': ('/therapy-oak-brook-il', '/therapy-for-anxiety-oak-brook-il'),
    '/adult-sibling-care-planning-northfield-il': ('/therapy-northfield-il', '/caregiver-counseling-northfield-il'),
    '/caregiver-counseling-spouse-memory-loss-chicago-il': ('/therapy-chicago-il', '/individual-therapist-chicago-il'),
    '/anxiety-before-surgery-northfield-il': ('/therapy-northfield-il', '/therapy-for-anxiety-northfield-il'),
    '/pediatric-autism-referral-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il', '/refer-a-patient'),
    '/puns-autism-evaluation-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/work-and-parent-care-northfield-il': ('/therapy-northfield-il', '/individual-therapy'),
    '/homeschool-learning-evaluation-skokie-il': ('/therapy-skokie-il', '/learning-disability-testing'),
    '/writing-difficulties-skokie-il': ('/therapy-skokie-il', '/learning-disability-testing'),
    '/autism-evaluation-recreation-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/fear-of-falling-northfield-il': ('/therapy-northfield-il', '/therapy-for-anxiety-northfield-il'),
    '/autism-records-college-of-dupage-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/grandparents-raising-grandchildren-chicago-il': ('/therapy-chicago-il', '/family-therapy-chicago-il', '/family-therapy'),
    '/autism-testing-job-search-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/illinois-bar-exam-adhd-testing-skokie-il': ('/therapy-skokie-il', '/adhd-testing-skokie-il'),
    '/therapy-after-friendship-ends-chicago-il': ('/therapy-chicago-il', '/individual-therapist-chicago-il'),
    '/therapist-insurance-directory-northfield-il': ('/therapy-northfield-il', '/insurances-accepted'),
    '/autism-evaluation-aac-oak-brook-il': ('/therapy-oak-brook-il', '/austism-testin-oak-brook-il'),
    '/ged-accommodations-skokie-il': ('/therapy-skokie-il', '/learning-disability-testing', '/adult-reading-help-skokie-il'),
    '/adhd-testing-two-insurance-plans-oak-brook-il': ('/therapy-oak-brook-il', '/adhd-testing-oak-brook-il', '/insurances-accepted'),
    '/parent-moving-to-assisted-living-northfield-il': ('/therapy-northfield-il', '/life-transitions', '/caregiver-counseling-northfield-il'),
    '/pet-loss-support-skokie-il': ('/therapy-skokie-il', '/grief-bereavement-counseling', '/individual-therapy-skokie-il'),
    '/therapy-night-shift-workers-chicago-il': ('/therapy-chicago-il', '/individual-therapist-chicago-il', '/individual-therapy'),
    '/after-child-adhd-diagnosis-oak-brook-il': ('/therapy-oak-brook-il', '/add-adhd-counseling', '/adhd-testing-oak-brook-il'),
    '/counseling-after-giving-up-driving-northfield-il': ('/therapy-northfield-il', '/life-transitions', '/therapy-after-retirement-northfield-il'),
    '/college-anxiety-counseling-skokie-il': ('/therapy-skokie-il', '/individual-therapy-skokie-il', '/therapy-for-anxiety-in-skokie-il'),
    '/school-routines-two-homes-chicago-il': ('/therapy-chicago-il', '/parenting-coaching', '/parent-coaching-chicago-il'),
    '/explaining-testing-results-to-children-oak-brook-il': ('/therapy-oak-brook-il', '/assessments', '/learning-disability-testing'),
    '/adult-child-moving-home-northfield-il': ('/therapy-northfield-il', '/family-therapy', '/individual-therapy'),
    '/adult-reading-help-skokie-il': ('/therapy-skokie-il', '/learning-disability-testing', '/psychological-testing-therapy-in-skokie-il'),
    '/child-grief-counseling-chicago-il': ('/therapy-chicago-il', '/grief-bereavement-counseling', '/play-therapy', '/child-adolescent-therapy'),
    '/returning-to-work-after-cancer-oak-brook-il': ('/life-transitions', '/individual-therapy', '/therapy-oak-brook-il'),
    '/school-avoidance-after-bullying-northfield-il': ('/parent-coaching-northfield-il', '/parenting-coaching', '/therapy-northfield-il'),
    '/after-an-online-adhd-screening-skokie-il': ('/adhd-testing-skokie-il', '/add-adhd-counseling', '/therapy-skokie-il'),
    '/therapy-after-iop-chicago': ('/refer-a-patient', '/individual-therapy', '/therapy-chicago-il'),
    '/after-preschool-screening-oak-brook-il': ('/autism', '/austism-testin-oak-brook-il', '/therapy-oak-brook-il'),
    '/therapy-on-a-parents-insurance-northfield-il': ('/insurances-accepted', '/individual-therapy', '/therapy-northfield-il'),
    '/therapy-after-eap-chicago': ('/insurances-accepted', '/individual-therapist-chicago-il', '/therapy-chicago-il'),
    '/couples-counseling-fertility-decisions-oak-brook-il': ('/couples-counseling', '/therapy-oak-brook-il'),
    '/hearing-access-therapy-northfield-il': ('/individual-therapy', '/therapy-northfield-il'),
    '/math-anxiety-skokie-il': ('/learning-disability-testing', '/therapy-for-anxiety-in-skokie-il', '/therapy-skokie-il'),
    '/therapy-for-new-dads-chicago-il': ('/life-transitions', '/individual-therapist-chicago-il', '/therapy-chicago-il'),
    '/therapy-after-job-loss-northfield-il': ('/life-transitions', '/therapy-for-self-esteem', '/therapy-northfield-il'),
    '/driving-anxiety-after-a-crash-oak-brook-il': ('/counseling-for-trauma', '/therapy-for-anxiety-oak-brook-il', '/therapy-oak-brook-il'),
    '/autism-testing-work-accommodations-skokie-il': ('/autism-evaluation-skokie', '/autism-testing-skokie-il', '/therapy-skokie-il'),
    '/out-of-network-therapy-costs-chicago': ('/insurances-accepted', '/individual-therapist-chicago-il', '/therapy-chicago-il'),
    '/act-accommodations-adhd-testing-oak-brook-il': ('/learning-disability-testing', '/adhd-testing-oak-brook-il', '/therapy-oak-brook-il'),
    '/empty-nest-counseling-northfield-il': ('/life-transitions', '/couples-counseling-northfield-il', '/therapy-northfield-il'),
    '/spanish-english-couples-counseling-skokie-il': ('/couples-therapist-skokie-il', '/therapy-skokie-il'),
    '/asking-about-erp-for-ocd-chicago-il': ('/cognitive-behavioral-therapy', '/obsessive-compulsive-disorder', '/therapy-chicago-il'),
    '/pregnancy-loss-counseling-oak-brook-il': ('/womens-issues', '/grief-bereavement-counseling', '/therapy-oak-brook-il'),
    '/parent-coaching-northfield-il': ('/family-therapy', '/parenting-coaching', '/therapy-northfield-il'),
    '/therapy-after-autism-diagnosis-skokie-il': ('/autism-testing-skokie-il', '/individual-therapy-skokie-il', '/therapy-skokie-il'),
    '/support-for-families-affected-by-drinking-chicago-il': ('/family-therapy', '/individual-therapy', '/therapy-chicago-il'),
    '/changing-testing-offices-oak-brook-il': ('/refer-a-patient', '/assessments', '/therapy-oak-brook-il'),
    '/switching-to-medicare-northfield-il': ('/insurances-accepted', '/therapy-northfield-il'),
    '/reading-help-skokie-il': ('/learning-disability-testing', '/therapy-skokie-il'),
    '/grief-counseling-chicago-il': ('/grief-bereavement-counseling', '/therapy-chicago-il'),
    '/therapy-for-college-students-oak-brook-il': ('/individual-therapy', '/therapy-oak-brook-il'),
    '/therapy-after-retirement-northfield-il': ('/life-transitions', '/therapy-northfield-il'),
    '/adult-adhd-counseling-skokie-il': ('/add-adhd-counseling', '/therapy-skokie-il'),
    '/parent-coaching-chicago-il': ('/parenting-coaching', '/therapy-chicago-il'),
    '/couples-counseling-oak-brook-il': ('/couples-counseling', '/therapy-oak-brook-il'),
    '/caregiver-counseling-northfield-il': ('/individual-therapy', '/therapy-northfield-il'),
    '/grief-counseling-skokie-il': ('/grief-bereavement-counseling', '/therapy-skokie-il'),
    '/couples-counseling-northfield-il': ('/couples-counseling', '/therapy-northfield-il'),
    '/therapy-for-depression-oak-brook-il': ('/therapy-for-depression', '/therapy-oak-brook-il'),
    '/trauma-counseling-skokie-il': ('/counseling-for-trauma', '/therapy-skokie-il'),
    '/family-therapy-chicago-il': ('/family-therapy', '/therapy-chicago-il'),
    '/postpartum-counseling-chicago-il': ('/counseling-for-new-mothers', '/therapy-chicago-il'),
    '/therapy-for-anxiety-oak-brook-il': ('/counseling-for-anxiety', '/therapy-oak-brook-il'),
    '/learning-disability-testing': ('/assessments', '/therapy-skokie-il', '/therapy-oak-brook-il'),
}.items():
    assert docs[path].xpath('//main//a[@href="/appointment-request/#new-patient-request"]'), path
    for source in sources:
        assert docs[source].xpath('//main//a[@href=$dest]', dest=path), (source, path)
        assert docs[path].xpath('//main//a[@href=$dest]', dest=source), (path, source)
guide = '/spanish-english-couples-counseling-skokie-il'
assert docs['/informacion-en-espanol'].xpath('//main//a[@href=$target]', target=guide+'#en-espanol')
assert docs[guide].xpath('//main//*[@lang="es"]//h2[@id="en-espanol"]')
assert docs[guide].xpath('//main//a[@href="/informacion-en-espanol"]')
assert docs['/refer-a-patient'].xpath('//main//a[@href="tel:+18473299210"]')
assert docs['/contact'].xpath('//main//a[@href="/refer-a-patient"]')
assert docs['/administrators'].xpath('//main//a[@href="/staff/ryan"]')

for path in ('/couples-counseling','/family-therapy'):
    topic=docs[path].xpath(f'//main/*[{has_class("topic-head")}]')[0]
    assert topic.xpath('.//a/@href')==['/services'],path
    assert docs['/'].xpath('//nav[@id="nav"]//a[@href=$path]',path=path),path
    assert docs['/services'].xpath('//main//a[@href=$path]',path=path),path
for heading in ('Our vision','Our approach'):
    assert not docs['/about'].xpath('//main//h2[normalize-space(.)=$label]',label=heading)
    assert len(docs['/'].xpath('//section[@id="approach"]//h2[normalize-space(.)=$label]',label=heading))==1
assert not docs['/about'].xpath('//section[@class="practice-detail"]')
assert len(docs['/about'].xpath('//section[@class="clinical-officer" and @aria-label="Chief Clinical Officer"]'))==1
hmo=docs['/insurances-accepted'].xpath('//section[@id="hmo"]')[0]
assert len(hmo.xpath('.//li'))==20
prime=hmo.xpath('.//details[summary="Prime Healthcare HMO CIN"]//li')
assert len(prime)==1 and 'Site #492' in prime[0].text_content()
assert not prime[0].xpath('.//strong|.//b')
assert len(docs['/insurances-accepted'].xpath('//section[@id="networks"]//li[normalize-space(.)="Prime Healthcare"]'))==1
ascension=hmo.xpath('.//details[summary="Ascension BCBS HMO"]//li')
assert [' '.join(row.text_content().split()) for row in ascension]==[
    'Ascension CIN Sites 197 and 494',
    'UChicago Medicine Physician Partners Sites 213 and 507',
]
assert len(docs['/'].xpath('//main//a[normalize-space(.)="Request an Appointment"]'))==1
assert len(docs['/'].xpath('//footer//a[normalize-space(.)="Request an Appointment"]'))==1
assert len(docs['/administrators'].xpath('//section[@id="administrators"]//a[@class="person-card"]'))==6
assert docs['/appointment-request'].xpath('//div[@class="intake-line"]/a[@href="tel:+18473299210"]/following-sibling::a[1][@href="mailto:support@illinoisbhg.com"]')
assert len(docs['/online-therapy'].xpath('//section[@class="split"][1]//p')[0].text_content().split())<=25
telehealth_booking=docs['/online-therapy'].xpath('//main//a[@href="/appointment-request/"]')
assert len(telehealth_booking)==1 and ' '.join(telehealth_booking[0].text_content().split())=='Request a telehealth visit'
for directory in ('/mental-health-links','/physical-health-links'):
    assert not docs[directory].xpath('//div[@class="default-page-content"]//p')
    assert docs[directory].xpath('//h2[@class="resource-topic"]/following-sibling::ul/li/a')
for path,doc in docs.items():
    assert not doc.xpath('//div[@class="article-banner"]'),path
    assert not doc.xpath('//h2[text()="Ready to get started?"]'),path
    assert len(doc.xpath('//footer//nav[@class="outreach"]/a'))==4,path
    assert not doc.xpath('//details[@class="extras" and not(normalize-space(div))]'),path
    is_service=bool(doc.xpath(f'//main//*[{has_class("service-detail")}]'))
    if is_service:
        counter['service and location pages']+=1
        assert doc.xpath(f'//main/*[{has_class("topic-head")}]//span[{has_class("ink")}]/svg'),path
        for section in doc.xpath('//section[@class="split"]'):
            assert len(section.xpath('./img'))==1 and len(section.xpath('.//h2'))==1,path
            counter['photo and text pairs']+=1
    if is_service or path=='/conditions-treated':
        topics=doc.xpath(f'//main/*[{has_class("topic-head")}]')
        assert len(topics)==1,path
        topic=topics[0]
        options=topic.xpath(f'.//*[{has_class("topic-options")}]')
        if path=='/services':
            assert ' '.join(topic.xpath('string(.//h1)').split())=='Our services',path
            assert not options and not topic.xpath('.//a|.//nav|.//button|.//select'),path
        else:
            assert len(options)==1 and options[0].tag=='nav',path
            links=topic.xpath('.//a')
            assert len(links)==1 and options[0].xpath('./*')==links,path
            assert links[0].get('href')=='/services' and ' '.join(links[0].text_content().split())=='All services',path
            assert not topic.xpath('.//button|.//select'),path
            counter['service navigation links']+=1
        footer_booking=doc.xpath('//footer//a[@href="/appointment-request/"]')
        assert len(footer_booking)==1 and ' '.join(footer_booking[0].text_content().split())=='Request an Appointment',path
        counter['service headers']+=1
assert counter['service and location pages']==208
assert counter['service headers']==209 and counter['service navigation links']==208
assert len(docs['/'].xpath('//main//a[normalize-space(.)="Meet Our Team"]'))==1
assert 'meet our clinicians' not in docs['/'].xpath('//main')[0].text_content().lower()
for path, doc in docs.items():
    assert len(doc.xpath('//header//a[@href="/job-positions/" and contains(.,"Careers")]'))==1, path
    assert len(doc.xpath('//header//a[@href="/contact" and normalize-space(.)="Contact Us"]'))==2, path
    assert not doc.xpath('//iframe[contains(@src,"maps")]'),path
for path in ('/','/locations'):
    doc=docs[path]
    offices=doc.xpath('//details[@class="office"]')
    assert len(offices)==4
    assert len(doc.xpath('//a[starts-with(@class,"map-marker ")]'))==4
    for office in offices:
        name=office.xpath('./summary/span/text()')[-1]
        key=office.get('id')
        assert doc.xpath('//a[@aria-controls=$key and @href=$href]',key=key,href='#'+key)
        if path=='/':assert doc.xpath('//nav[@class="cities"]/a[@href=$href]',href='#'+key)
        dest=office.xpath('.//a[@class="office-route"]/@href')[0]
        assert dest.startswith('https://www.google.com/maps/dir/?api=1&destination=') and name.replace(' ','+') in dest
        counter['office routes']+=1
careers=docs['/job-positions']
assert careers.xpath('//main//details[@class="role"]/@id')==['testing-positions','therapist-positions']
assert careers.xpath('//main//nav[@class="career-nav"]/a/@href')==['#openings','#apply','#training','#education']
assert careers.xpath('//main//section[@id="apply"]//a/@href')==['mailto:slipson@illinoisbhg.com','/']
assert careers.xpath('//main//section[@id="education"]//a/@href')==['mailto:ksorensen@illinoisbhg.com']
assert careers.xpath('//main//section[@id="training"]//a/@href')==[
    '/doctoral-internship-in-clinical-psychology','/internship-admissions-support-and-initial-placement-data',
    '/postdoctoral-training','/postdoctoral-admissions-support-and-initial-placement-data',
]
assert docs['/insurances-accepted'].xpath('//label[@for="insurance-query" and normalize-space(.)="Find your plan or HMO site"]')
for path in ('/','/about','/administrators','/contact','/appointment-request','/insurances-accepted'):
    assert not docs[path].xpath('//main//*[@data-scene]'),path
for path,doc in docs.items():
    for panel in doc.xpath('//main//*[@data-scene]'):
        src=panel.xpath('.//img/@src')[0]
        assert panel.get('style')=='--landscape:url('+src+')',path
        assert doc.xpath('//link[starts-with(@href,"/assets/ibhg/landscape.css")]'),path
        counter['blended photos']+=1
testing=docs['/psychological-testing-therapy-chicago-il']
assert testing.xpath('//section[@data-scene="139"]//h2[normalize-space(.)="The evaluation process"]')
for path in ('/', '/locations'):
    assert len(docs[path].xpath('//div[@class="regional-map"]/img[not(@loading="lazy")]'))==1
print('Verified', dict(counter))

# The map is for directions. City-specific therapy content is available from Therapy.
for key in ('/','/locations'):
    assert not docs[key].xpath('//a[normalize-space(.)="Office details"]')
    for office in docs[key].xpath('//details[@class="office"]'):
        assert len(office.xpath('.//a[starts-with(@href,"https://")]'))==1
        assert office.xpath('.//a[@class="office-route" and starts-with(@aria-label,"Directions to our ")]')
assert len(docs['/therapy'].xpath('//nav[@class="therapy-towns"]//a'))==4
assert 'Skokie and Oak Brook' in docs['/psychological-testing-therapy-in-skokie-il'].xpath('string(//h1)')
from zipfile import ZipFile
import re
from collections import defaultdict
destinations=defaultdict(set)
external=set()
files=set()
for key,doc in docs.items():
    assert not doc.xpath('//a[not(@href) or @href="" or @href="#" or starts-with(@href,"http:")]'),key
    ids=doc.xpath('//@id')
    assert len(ids)==len(set(ids)),key
    photos=doc.xpath('//div[contains(@class,"archive")]//article/@data-scene')
    assert len(photos)==len(set(photos)),key
    for label in doc.xpath('//main//a[@class="person-card"]'):
        page=label.get('href').rstrip('/')
        person=label.xpath('string(./h2 | ./h3)').split(',')[0].strip().lower()
        assert person and person in docs[page].xpath('string(//h1)').lower(),page
    for item in doc.xpath('//a/@href'):
        url=urlsplit(item)
        if url.scheme=='tel':
            assert re.fullmatch(r'\+?[\d() -]+',url.path),item
        elif url.scheme=='mailto':
            assert re.fullmatch(r'[^@ ]+@[^@ ]+\.[a-z]+',url.path),item
        elif url.scheme:
            assert url.scheme=='https' and url.netloc,item
            external.add(item)
        elif url.path.startswith('/assets/'):
            files.add(root/url.path.lstrip('/'))
        else:
            dest=(url.path.rstrip('/') or '/') if url.path else key
            assert dest in docs,(key,item)
            destinations[key].add(dest)
for file in files:
    if file.suffix=='.pdf':
        contents=file.read_bytes()
        assert contents.startswith(b'%PDF-') and b'%%EOF' in contents[-2000:],file
    if file.suffix=='.xlsx':
        with ZipFile(file) as book:
            assert 'xl/workbook.xml' in book.namelist() and book.testzip() is None
seen=set()
queue=['/']
while queue:
    current=queue.pop()
    if current in seen:continue
    seen.add(current)
    queue.extend(destinations[current]-seen)
# Preserve unpublished directory entries and confirmation pages at their original addresses.
assert set(docs)-seen <= {'/404.html','/thank-you','/staff/shimon-gendelman-lcpc'},set(docs)-seen
print('Checked',len(seen),'linked pages,',len(files),'downloads,',len(external),'distinct HTTPS destinations')
