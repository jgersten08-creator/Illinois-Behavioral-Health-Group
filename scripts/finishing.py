"""Editorial and navigation refinements applied to the review build."""
from pathlib import Path
from lxml import html
import json,re

REFERENCES=json.loads(Path(__file__).with_name('reference_links.json').read_text())
HEADINGS={
    'Expert ADHD Testing Services':'ADHD testing',
    'Comprehensive Evaluations for Informed Care':'What an evaluation can tell you',
    'Insurance Coverage and Scheduling':'Insurance and scheduling',
    'The Importance of ADHD Testing':'When to consider ADHD testing',
    'About Us':'About our team',
    'Why Choose Illinois Behavioral Health Group for ADHD Testing?':'Our approach to ADHD testing',
    'The ADHD Testing Process':'What happens during ADHD testing?',
    'Insurance Coverage and Flexible Payment Options':'Insurance and payment options',
    'Anger Management has proven to be effective for the following types of individuals:':'Who can benefit from anger management?',
    'What Is Autism Spectrum Disorder (ASD)?':'What is autism spectrum disorder (ASD)?',
    'Who Should Consider Autism Testing?':'When to consider autism testing',
    'Our Comprehensive Testing Process':'How testing works',
    'What to Expect After Testing':'What to expect after testing',
    'What is Play Therapy?':'What is play therapy?',
    'What does Play Therapy help?':'When can play therapy help?',
    'A Safe and Supportive Space for Healing':'What to expect in therapy',
    'Children with ADHD may:':'Signs of ADHD in children',
    'Clinical Leadership Team':'Clinical leadership team',
    'Clinical Supervisors':'Clinical supervisors',
    'Client Forms':'Client forms',
    'Información en Español':'Información en español',
    'Información General de Servicios:':'Servicios en español',
    'Información Para Obtener Servicios':'Cómo programar una cita',
}
TOPICS={
    'Associations & Institutes':'Associations and institutes',
    'Suicide Awareness and Hotlines':'Suicide prevention and support',
    'Obsessive-Compulsive Disorder (OCD)':'Obsessive-compulsive disorder (OCD)',
    'Posttraumatic Stress Disorder (PTSD)':'Post-traumatic stress disorder (PTSD)',
    'Attention-Deficit Hyperactivity Disorder':'Attention-deficit/hyperactivity disorder (ADHD)',
    'Medications and Health Supplements':'Medications and supplements',
    'Addiction and Recovery':'Addiction and recovery',
    'Personality Disorders':'Personality disorders',
    'Child Abuse and Domestic Violence':'Child abuse and domestic violence',
    'Developmental Disorders':'Developmental disorders',
    'Eating Disorders':'Eating disorders',
    'Anxiety Disorders':'Anxiety disorders',
    'Women’s Health':'Women’s health',
    'General Health':'General health',
}
def text(e):
    return ' '.join(e.text_content().split())

def caption(el,value):
    for child in list(el):el.remove(child)
    el.text=value

def tune_links(root,resource):
    # Convert stand-alone article citations into readable, linked references.
    for p in root.xpath('.//p[not(.//a)]'):
        if text(p) in REFERENCES:
            raw=text(p)
            caption(p,'')
            a=html.Element('a',href=raw)
            p.append(a)
            a.text=raw
    for a in root.xpath('.//a[@href]'):
        url=a.get('href')
        if url not in REFERENCES:continue
        target,label=REFERENCES[url]
        if target is None:
            # Keep the publisher and subject of archival citations that no longer resolve reliably.
            assert label and not resource
            a.attrib.clear()
            a.tag='span'
            a.set('class','source-credit')
            caption(a,label)
            continue
        if url=='http://www.samhsa.gov/' and text(a).startswith('Substance Abuse'):
            target='https://www.samhsa.gov/'
        if resource and url in ('http://www.realwarriors.net/','http://www.giveanhour.org/','http://www.drugwatch.com/'):
            a.tail=''
        a.set('href',target)
        a.set('rel','noopener noreferrer')
        if label:caption(a,label)
        if resource:
            a.set('class','external-resource')
        elif text(a).startswith('http') or label:
            a.set('class','source-link')
    for p in root.xpath('.//p | .//strong'):
        if text(p).strip(': ').upper() in ('RESOURCES','SOURCES','REFERENCES') and not p.xpath('ancestor::p'):
            caption(p,'Sources')
            p.set('class','source-heading')

def polish_page(content,page,icon):
    resources=page in ('mental-health-links','physical-health-links')
    article='class="reading"' in content
    service='service-detail' in content
    if page in ('biofeedback','neurofeedback'):
        content=content.replace('at 847-329-9210','at <a href="tel:8473299210">(847) 329-9210</a>')
    if not (resources or article or service or page.startswith('blog') or page in (
        'about','client-forms','informacion-en-espanol','doctoral-internship-in-clinical-psychology',
        'internship-admissions-support-and-initial-placement-data')):return content
    root=html.fragment_fromstring(content,create_parent='div')
    if resources or article or page=='doctoral-internship-in-clinical-psychology':tune_links(root,resources)
    if resources:
        heads=root.xpath('.//h2[@class="resource-topic"]')
        for h in heads:
            label=TOPICS.get(text(h),text(h))
            caption(h,label)
            key='links-'+re.sub('[^a-z0-9]+','-',label.lower()).strip('-')
            h.set('id',key)
            links=h.getnext()
            group=html.Element('section',{'class':'resource-block','aria-labelledby':key})
            h.addprevious(group)
            group.extend([h,links])
        select=html.Element('select',{'id':'topic-choice','aria-label':'Jump to a topic'})
        select.append(html.fromstring('<option value="">Jump to a topic</option>'))
        for h in heads:
            op=html.Element('option',value=h.get('id'))
            op.text=text(h)
            select.append(op)
        h=html.fromstring('<div class="topic-picker" hidden></div>')
        h.append(select)
        root.xpath('.//div[@class="topic-head" or @class="titlebar topic-head"]/div[@class="wrap"]')[0].append(h)
    if service or page in ('about','client-forms','informacion-en-espanol'):
        for h in root.xpath('.//h1|.//h2|.//h3'):
            if text(h) in HEADINGS:caption(h,HEADINGS[text(h)])
    if service:
        # Take city-specific directions straight to the matching office.
        for city in ('chicago','northfield','skokie','oak-brook'):
            if page.endswith('-'+city+'-il'):
                for a in root.xpath('.//p[@class="office-directory"]/a'):
                    a.set('href','/locations#'+city)
                    a[-1].tail=city.replace('-',' ').title()+' office and directions'
    if page=='adhd-testing-northfield-il':
        for a in root.xpath('.//a[@href="/about"]'):caption(a,'Meet our clinicians')
    if page=='about':
        for a in root.xpath('.//a[@class="person-card"]'):
            a.xpath('./img')[0].set('alt','')
            a.xpath('./span[@class="more"]')[0].text='View profile'
        for a in root.xpath('.//section[@class="clinical-officer"]//a[@class="more"]'):
            a.text='View Dr. Lipson’s profile'
    if page=='client-forms':
        forms=root.xpath('.//a[contains(@href,".pdf")]')
        assert len(forms)==3
        for a,label in zip(forms,('Registration packet (English)','Release of information','Notice of privacy practices')):
            caption(a,label)
            a.set('target','_blank')
            a.set('rel','noopener noreferrer')
            a.set('aria-label',label+' (PDF, opens in a new tab)')
        body=root.xpath('.//div[@class="default-page-content"]//p')[0]
        caption(body,'Print the registration packet and bring the signed forms to your first appointment.')
    if page=='internship-admissions-support-and-initial-placement-data':
        a=root.xpath('.//a[contains(@href,".xlsx")]')[0]
        a.getparent().text=''
        a.tail=''
        a.text='Download internship data (Excel)'
        a.set('class','button outline')
        a.insert(0,html.fromstring(icon('doc')))
        a[0].tail=a.text
        a.text=''
    if page=='doctoral-internship-in-clinical-psychology':
        for p in root.xpath('.//p[contains(.,"slipson@illinoisbhg.com") and not(.//a)]'):
            if 'application process' in text(p):
                caption(p,'For questions about the application process, contact Dr. Stacey Lipson at ')
                a=html.fromstring('<a href="mailto:slipson@illinoisbhg.com">slipson@illinoisbhg.com</a>')
                a.tail='.'
                p.append(a)
    if page.startswith('blog'):
        for post in root.xpath('.//article'):
            title=text(post.xpath('.//h2')[0])
            for p in post.xpath('.//p[not(@class)]'):
                if (p.text or '').strip().lower().startswith(title.lower()+' '):
                    p.text=p.text.strip()[len(title):].lstrip()
    if article:
        for a in root.xpath('.//a[normalize-space(.)="Schedule" and @href="/contact"]'):
            a.set('href','/appointment-request/')
    return ''.join(html.tostring(x,encoding='unicode') for x in root)
