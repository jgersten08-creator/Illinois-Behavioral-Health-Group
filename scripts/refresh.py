"""Rebuild the IBHG review from the saved static HTML, never the live domain.

Usage from the repository root:
  mkdir -p ../base
  git archive fad295810cab1176406c930d89def58ceae8e161 dist | tar -xf - -C ../base
  python scripts/refresh.py ../base/dist
Requires lxml. Hand-maintained shared style, imagery, fonts, and JS are in dist/assets/ibhg.
"""
from pathlib import Path
from html import escape as esc
from lxml import html
from urllib.parse import quote_plus
import sys, re, copy, json
from service_layout import condense
from finishing import polish_page

OUT=Path("dist")
SRC=Path(sys.argv[1])
assert SRC.resolve()!=OUT.resolve()
media=sorted('/'+str(i.relative_to(SRC)) for i in (SRC/'assets/images').glob('*'))
book="/appointment-request/"
intake="https://www.valant.io/prospectivepatient/IllinoisBehavioralHealth"
portal="https://www.valant.io/myio/IllinoisBehavioralHealth/login"
phone='tel:8473299210'
email='mailto:support@illinoisbhg.com'
def read(path):
    return html.parse(str(path),parser=html.HTMLParser(encoding="utf-8",remove_comments=True))
def doc(page):
    return read(SRC/page/'index.html').xpath('//main')[0]
def txt(e):
    return ' '.join(e.text_content().split())
def serial(e):
    return html.tostring(e,encoding='unicode',with_tail=False)
def pic(path,alt='',cl='',lazy=True):
    return f'<img class="{cl}" alt="{esc(alt)}" src="{path}" '+('loading="lazy"' if lazy else '')+' decoding="async">'
def link(url,lab,cl=''):
    safe=' rel="noopener noreferrer"' if url.startswith('http') else ''
    return f'<a href="{esc(url)}"'+(f' class="{cl}"' if cl else '')+safe+'>'+lab+'</a>'
def listing(entries):
    return ''.join(link(url,lab) for lab,url in entries)
def icon(t):
    paths={
    'briefcase':'M4 7h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2Zm4 0V5q0-2 2-2h4q2 0 2 2v2M2 11q10 6 20 0m-10 2v3',
    'phone':'M6 3H4a2 2 0 0 0-2 2C2.5 14 10 21.5 19 22a2 2 0 0 0 2-2v-3a1.7 1.7 0 0 0-1.3-1.8l-3.6-1a2 2 0 0 0-2 .5l-1.6 1.5a17 17 0 0 1-5.1-5.1l1.5-1.6a2 2 0 0 0 .5-2l-1-3A2 2 0 0 0 6 3Z',
    'email':'M4 5h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V7q0-2 2-2ZM3 7l9 6 9-6',
    'pin':'M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0ZM15 10a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z',
    'globe':'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M2 12h20M12 2c-5 4-5 16 0 20 5-4 5-16 0-20',
    'person':'M16 7.5a4 4 0 1 1-8 0 4 4 0 0 1 8 0M4.5 21v-1.8a5 5 0 0 1 5-5h5a5 5 0 0 1 5 5V21Z',
    'cal':'M7 2v5M17 2v5M3 10h18M5 4h14q2 0 2 2v13q0 2-2 2H5q-2 0-2-2V6q0-2 2-2ZM8 15l3 3 5-5',
    'menu':'M2 5h20M2 12h20M2 19h20',
    'close':'M4 4l16 16M4 20 20 4',
    'down':'M6 9l6 6 6-6',
    'laptop':'M4 17V6q0-2 2-2h12q2 0 2 2v11M2 17h20v1q0 2-2 2H4q-2 0-2-2Z',
    'doc':'M5 2h9l5 5v15H5ZM14 3v5h5M8 12h8M8 16h6',
    'facebook':'M14 22V13h3l.5-3.5H14V7q0-2 2-2h2V2h-3q-5 0-5 5v2.5H7V13h3v9',
    'linkedin':'M3 9h3v12H3ZM4.5 3a1.5 1.5 0 1 1 0 3 1.5 1.5 0 0 1 0-3ZM10 9h3v2c2-4 8-3 8 2v8h-3v-7q0-2.5-2.5-2.5T13 14v7h-3Z',
    'book':'M3 4q5-1 9 2 4-3 9-2v15q-5-1-9 2-4-3-9-2ZM12 6v15',
    'check':'M3 12l6 6L21 6'}
    return f'<svg class="ui i-{t}" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{paths[t]}"/></svg>'
def booking(label='Request an Appointment',cls='button main-btn'):
    return link(book,icon('cal')+label,cls)
def brand():
    return '<a href="/" class="brand" aria-label="Illinois Behavioral Health Group home">'+pic(media[102],"Illinois Behavioral Health Group","",False).replace(' decoding="async"', ' width="1920" height="444"')+'</a>'

therapy=[('Individual Therapy','/individual-therapy'),('Child &amp; Adolescent Therapy','/child-adolescent-therapy'),('Couples Counseling','/couples-counseling'),('Family Therapy','/family-therapy'),('Group Therapy','/group-therapy'),('Play Therapy','/play-therapy'),('Therapy for Anxiety','/therapy-for-anxiety-in-skokie-il'),('Therapy for Depression','/therapy-for-depression-skokie-il')]
testing=[('Psychological Testing','/psychological-testing-therapy-in-skokie-il'),('ADHD Testing','/adhd-testing-skokie-il'),('Autism Testing','/autism-testing-skokie-il')]
team=[('Clinicians','/about'),('Administrators','/administrators')]
patient=[('Client Forms','/client-forms'),('Client Portal',portal),('Conditions Treated','/conditions-treated'),('FAQs','/faqs'),('Información en Español','/informacion-en-espanol'),('Privacy Policy','/notice-of-privacy-practices')]
resources=[('Blog','/blog/'),('Mental Health Links','/mental-health-links'),('Physical Health Links','/physical-health-links')]
careers=[('Job Positions','/job-positions'),('Doctoral Internship in Clinical Psychology','/doctoral-internship-in-clinical-psychology'),('Postdoctoral Training','/postdoctoral-training'),('Internship Admissions, Support, and Initial Placement Data','/internship-admissions-support-and-initial-placement-data'),('Postdoctoral Admissions, Support, and Initial Placement Data','/postdoctoral-admissions-support-and-initial-placement-data')]
social=[('Facebook','https://m.facebook.com/IllinoisBHG/'),('LinkedIn','https://www.linkedin.com/company/illinoisbhg/'),('Psychology Today','https://www.psychologytoday.com/us/therapists/stacey-lipson-oak-brook-il/1170349'),('Google Maps','https://goo.gl/maps/ekqeW8ouHMfM2j9g6')]
def drop(title,content,cls=''):
    return f'<details class="navgroup {cls}"><summary>{title} {icon("down")}</summary><div class="flyout">{content}</div></details>'
servicepanel='<div><b>'+link('/therapy','Therapy')+'</b>'+listing(therapy)+'</div><div><b>'+link('/assessments','Assessments')+'</b>'+listing(testing)+'<b>'+link('/online-therapy','Telehealth')+'</b>'+link('/services','View All Services','more')+'</div>'
patientpanel='<div><b>Planning your visit</b>'+listing([patient[i] for i in (0,2,3,5)])+'</div><div><b>Resources</b>'+listing(resources)+'</div>'
career_link=link('/job-positions/',icon('briefcase')+'Careers','jobs')
call=link(phone,icon('phone')+'(847) 329-9210','call')
mail=link(email,icon('email')+'support@illinoisbhg.com','mail')
clients=link(portal,icon('person')+'<span><span class="portal-prefix">Client </span>Portal</span>','portal')
spanish=link('/informacion-en-espanol',icon('globe')+'Español','es')
header=f'''<a id="top" class="skip" href="#content">Skip to content</a>
<header class="mast">
  <div class="utility"><div class="wrap"><div>{call}{mail}{link('/contact','Contact Us','small-contact')}</div><div>{career_link}{spanish}{clients}</div></div></div>
  <div class="nav-bar wrap">{brand()}
    <button id="nav-toggle" aria-controls="nav" aria-label="Open navigation" aria-expanded="false">{icon('menu')}{icon('close')}</button>
    <nav id="nav" aria-label="Main navigation">
      {drop('Services',servicepanel,'wide services-menu')}
      {drop('Our Team',listing(team))}
      {link('/locations','Locations')}
      {link('/insurances-accepted','Insurance')}
      {drop('Patient Info',patientpanel,'wide right')}
      <div class="mobile-links">{booking()}{call}{mail}</div>
    </nav>
    {link('/contact','Contact Us','button main-btn nav-contact')}
  </div>
</header>'''
def page_footer(page):
    def group(heading,body):
        return f'<section class="foot-topic"><h2>{heading}</h2><div class="foot-items">{body}</div></section>'
    action=booking()
    if page.startswith('staff/') or page in ('contact','appointment-request','informacion-en-espanol','job-positions') or page in [x[1][1:] for x in careers]:
        action='<h2>Contact</h2>'
    social_links=''.join(link(url,icon(ic)+name) for (name,url),ic in zip(social,['facebook','linkedin','book','pin']))
    return f'''<footer class="site-end"><div class="wrap">
    <div class="foot-columns">
        <section class="foot-contact" aria-label="Contact">{action}{call}{mail}</section>
        {group('Patient resources',listing([patient[0],patient[3],patient[2]]))}
        {group('Explore',listing(resources))}
        {group('Professional training',listing([("Doctoral Internship",careers[1][1]),("Postdoctoral Training",careers[2][1]),("Continuing Education","/job-positions#education")]))}
    </div>
    <nav class="outreach" aria-label="Social media and directories">{social_links}</nav>
    <div class="legal"><span>© Illinois Behavioral Health Group</span>{link('/notice-of-privacy-practices','Privacy Policy')}</div>
    </div></footer>'''

locations=['Chicago','Skokie','Northfield','Oak Brook']
def slug(s):
    return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def office_data():
    entries=doc('locations').xpath('.//div[@class="columns-row"]//p[a or span/a]')
    for i,city in zip([2,0,1,3],locations):
        item=entries[i]
        name,street,suite,region,number,fax=[' '.join(t.split()) for t in item.itertext() if t.strip()]
        fax=re.sub(r'Fax: *(\d{3})-',r'Fax (\1) ',fax)
        region=region.replace(' ,',',').replace('Illinois ','IL ')
        directions='https://www.google.com/maps/dir/?api=1&destination='+quote_plus(street+', '+region)
        yield (city,name,street,suite,region,fax,directions,item.xpath('.//a/@href')[0])
def locator(full=False):
    markers=[]
    office_rows=[]
    for i,(city,name,street,suite,region,fax,directions,detail) in enumerate(office_data()):
        key=slug(city)
        marks=f'<span class="map-name">{city}</span><svg width="36" height="44" viewBox="0 0 36 44" aria-hidden="true"><path fill="currentColor" stroke="white" stroke-width="2.2" d="M18 42C14 36 2 26 2 17a16 16 0 0 1 32 0c0 9-12 19-16 25Z"/><circle cx="18" cy="17" r="6" fill="white"/></svg>'
        markers.append(f'<a href="#{key}" aria-label="Show {city} office" aria-controls="{key}" class="map-marker point-{key}">{marks}</a>')
        address=f'<address>{street}, {suite}<br>{region}</address>'
        if full:
            building=f'<strong>{name}</strong>' if name!=city else ''
            address=building+address+f'<div class="numbers">{link(phone,"(847) 329-9210")}<span>{fax}</span></div>'
        commands=link(directions,icon('pin')+'Directions','office-route').replace('<a ',f'<a aria-label="Directions to our {city} office" ')
        office_rows.append(f'''<details name="office" class="office" id="{key}"{' open' if i==0 else ''}><summary>{art(10+i)}<span>{city}</span>{icon("down")}</summary>
          <div class="address-block">{address}<div class="directions">{commands}</div></div></details>''')
    name='h1' if full else 'h2'
    location_label='Our locations'
    return f'''<section class="locator wrap{' full-locator' if full else ''}" id="locations">
       <div class="locator-head"><{name}>{location_label}</{name}></div>
       <div class="regional-map" role="group" aria-label="Chicagoland office map. Choose an office to see its address.">
       <img src="/assets/ibhg/chicagoland.svg" width="680" height="500" alt="Illustrated map of the Chicago area along Lake Michigan">{''.join(markers)}</div>
       <div class="office-list">{''.join(office_rows)}<p class="remote">{link('/online-therapy',icon('laptop')+'Telehealth appointments')}</p></div>
    </section>'''
def map_block(a):
    if not a.xpath('.//iframe/@src'):return ''
    return '<p class="office-directory">'+link('/locations/',icon('pin')+'Office locations and directions')+'</p>'
def art(n):
    paths=[
    # A profile and sprig
    '<path d="M21 59v-7C5 41 9 12 32 11c12-.6 19 7 20 17l5 9-6 2-1 6q0 5-5 5l-7-1v10M23 44c7-4 13-12 16-23M35 32c-7-1-10-5-9-10 6 0 10 4 9 10ZM28 40c5-6 10-6 15-5-2 5-8 8-15 5Z"/>',
    # Two people and a heart
    '<circle cx="18" cy="31" r="8"/><circle cx="50" cy="31" r="8"/><path d="M4 55v-3c0-15 28-15 28 0v3M36 55v-3c0-15 28-15 28 0v3M34 26l-8-8c-5-6 4-12 8-6 4-6 13 0 8 6Z"/>',
    # Grown-up and child
    '<circle cx="22" cy="18" r="7.5"/><circle cx="46" cy="35" r="5.6"/><path d="M8 56V41a14 14 0 0 1 28 0v5m-20-5v15m13 0V41m6 15v-2a11 11 0 0 1 22 0v2M51 9v12m-6-6h12m-1 9 5 5m-5 0 5-5"/>',
    # Clinical assessment
    '<path d="M24 14h-6q-4 0-4 4v38q0 4 4 4h32q4 0 4-4V18q0-4-4-4h-6M25 11h4a5 5 0 0 1 10 0h4v9H25ZM21 31l3 3 6-7m6 4h10M21 46l3 3 6-7m6 4h10"/>',
    # Two people in conversation
    '<circle cx="17" cy="28" r="7"/><circle cx="51" cy="28" r="7"/><path d="M5 55v-5c0-15 24-15 24 0v5m10 0v-5c0-15 24-15 24 0v5M29 9h10q5 0 5 5v6q0 5-5 5h-2l-6 6v-6h-2q-5 0-5-5v-6q0-5 5-5Zm1 8h8"/>',
    # Question and conversation
    '<path d="M49 30c0 12-9 20-21 20q-5 0-10-2L8 52l3-10a20 20 0 1 1 38-12ZM49 26c15 4 16 19 10 26l2 8-9-3q-11 4-20-7M23 24a6 6 0 1 1 9 5q-3 2-3 5m0 5v.5"/>',
    # Virtual care
    '<rect x="11" y="13" width="46" height="34" rx="4"/><path d="M5 48h58l-2 4q-1 3-5 3H12q-4 0-5-3ZM24 40a10 8 0 0 1 20 0"/><circle cx="34" cy="25" r="5.5"/>',
    # Call intake
    '<path d="M17 11c-4 0-8 3-8 7 1 20 20 39 41 41 4 0 8-4 8-8v-6q0-3-4-4l-9-2q-3-1-5 1l-4 4Q24 38 22 31l4-4q2-2 1-5l-3-8q-1-3-4-3ZM37 22a10 10 0 0 1 10 10M37 13a19 19 0 0 1 19 19"/>',
    # Benefits
    '<path d="M34 7q11 8 22 9v14c0 16-12 26-22 31-10-5-22-15-22-31V16q11-1 22-9ZM24 33l7 7 14-15"/>',
    # Appointment
    '<rect x="10" y="14" width="48" height="43" rx="6"/><path d="M22 8v12M46 8v12M11 26h46M25 41l6 6 12-13"/>',
    # Office illustrations
    '<path d="M4 56h60M8 55V32h12v23m-6-18v3m0 5v3M23 55V20h5v-7h9v7h5v35M30 13V6m5 7V6M29 26v22m7-22v22m10 7V29l12-5v31m-6-20v3m0 5v3"/>',
    '<path d="M4 55h60M11 54V23h35v31M8 22h41v-5H8Zm10 32V42h9v12m8-1V41h5m-22-13v6h7v-6Zm14 0v6h7v-6Zm23 26v-9m0 0c-12 0-3-20 0-20s12 20 0 20Z"/>',
    '<path d="M5 55h58M11 55V29l22-15 23 15v26M6 31l27-19 28 19M29 55V39h9v16M18 32h5v7h-5zm26 0h5v7h-5zM33 24v5M8 55q-6-4-1-9t7 3m40-1q4-7 8-1t-1 8"/>',
    '<path d="M4 55h60M21 55V13h25v42M46 26h12v29M27 20h4m5 0h4m-13 7h4m5 0h4m-13 7h4m5 0h4m12-1h1m-1 7h1M30 55V42h7v13M12 55V40m0 4c-16 0-5-24 0-24s15 24 0 24Z"/>',
    # Patient forms, play, group
    '<path d="M15 8h25l13 13v39H15ZM40 9v13h12M23 30h22m-22 8h22m-22 8h12m-12 7h8"/>',
    '<circle cx="24" cy="23" r="12"/><path d="M11 37h24v21H11Zm27 19 11-20 11 20Zm0-29L48 9l10 18Z"/>',
    '<circle cx="34" cy="20" r="8"/><circle cx="13" cy="30" r="6"/><circle cx="55" cy="30" r="6"/><path d="M19 55v-8a15 15 0 1 1 30 0v8M4 55v-5a11 11 0 0 1 13-10M64 55v-5a11 11 0 0 0-13-10"/>']
    return f'<span class="ink art-{n}"><svg viewBox="0 0 68 68" fill="none" stroke="currentColor" stroke-width="2.05" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{paths[n]}</svg></span>'
insurers=['Blue Cross Blue Shield','Aetna','UnitedHealthcare and Optum','Cigna Evernorth','Ascension','Prime Healthcare','Guidehealth','Advocate Medical Group','Loyola Physician Partners','Trinity Health','EHP IPA','Oak West Primary Physician Association']
def logos(indexes):
    icons=doc('').xpath('.//a[@class="grid-item"]')
    return '<div class="logos">'+''.join(link('/insurances-accepted',pic(icons[i].get('href'),insurers[i],'mark-'+slug(insurers[i]))) for i in indexes)+'</div>'
def home(a):
    names=['Individual Therapy','Couples &amp; Family','Children &amp; Teens','Testing &amp; Assessment']
    urls=['/individual-therapy','/services#couples-family','/child-adolescent-therapy','/assessments']
    cards=''.join(link(urls[i],art(i)+'<h2>'+names[i]+'</h2>','care-link') for i in range(4))
    results=['were satisfied with the comfort of our offices and telehealth visits','said their care addressed their individual needs','were satisfied with their therapist']
    stats=''
    for i,item in enumerate(a.xpath('.//div[@class="box-item"]')):
        pct=txt(item.xpath('.//h1')[0])
        stats+=f'<div><strong>{pct.strip("%")}<span>%</span></strong><p>{results[i]}</p></div>'
    cities=''.join(link('#'+slug(city),city) for city in locations)
    return f'''<section class="intro">
      <div class="hero-photo"><img alt="Illustration of a conversation during a therapy session" fetchpriority="high" src="/assets/ibhg/therapy-session.webp" width="1672" height="941"></div>
      <div class="wrap intro-text">
        <h1>Compassionate care,<br><span>meaningful change.</span></h1>
        <p>Therapy and psychological testing for children, teens, adults, couples, and families.</p>
        <div class="hero-buttons">{booking()}{link('/about','Meet Our Team','button outline')}</div>
        <nav class="cities" aria-label="Office locations">{icon('pin')}{cities}</nav>
      </div>
    </section>
    <section class="care wrap" aria-label="Explore our services">{cards}</section>
    <section class="belief" id="approach"><div class="wrap">
      {pic(media[63],"A family lifting their child into the air outdoors","family-photo")}
      <div class="belief-copy"><section><h2>Our vision</h2><p>To help people build more meaningful lives through exceptional care and advance behavioral health through research, education, and training.</p></section>
      <section><h2>Our approach</h2><p>We start by listening to what matters to you. Together, we build a plan that respects your values and fits your daily life.</p></section></div>
    </div></section>
    <section class="voices"><div class="wrap">
      <h2>What our clients say</h2><div class="responses">{stats}</div>
    </div></section>
    <section class="insure wrap"><div class="coverage-intro">{art(8)}<h2>Insurance we accept</h2><p>Check your plan or HMO site number.</p>{link('/insurances-accepted','View insurance plans','button outline')}</div>{logos([0,1,2,3,7,5])}</section>
    {locator()}
'''
def clean(node,page):
    node=copy.deepcopy(node)
    for par in node.xpath('.//p[not(*)]'):
        text=(par.text or '').strip()
        if len(text)<540 or page.startswith('notice-'):continue
        chunks=[]
        while len(text)>490:
            boundaries=[m.end() for m in re.finditer(r'(?<!Dr)(?<!Mrs)(?<!Mr)(?<!Ms)(?<!Jr)(?<!St)\. (?=[A-Z])',text) if m.end()>180 and len(text)-m.end()>150]
            if not boundaries:break
            mid=min(boundaries,key=lambda n:abs(n-365))
            chunks.append(text[:mid]);text=text[mid:]
        if chunks:
            par.text=chunks[0]
            for v in chunks[1:]+[text]:
                other=html.Element('p')
                other.text=v
                par.addnext(other)
                par=other
    for e in node.iter():
        for key in list(e.attrib):
            if key.startswith(('data-','on','fr-')) and key!='data-portable-form' or key in ['style','align','valign','width','height','face','color','bgcolor','size'] or key=='id' and e.get(key) in ('isPasted',''):
                del e.attrib[key]
        if e.tag=='a':
            url=e.get('href','')
            if not url or url=='#':
                if page=='services':url='/assessments'
                elif page=='adhd-testing-northfield-il':url='/about'
                else:url='/contact'
            if url.startswith('tel:') and '9210' in url:url=phone
            if url=='/austim-testing-northfield-il':url='/locations#northfield'
            if url.startswith('http'):e.set('rel','noopener noreferrer')
            e.set('href',url)
        if e.tag=='img':
            e.set('loading','lazy')
            if 'alt' not in e.attrib:e.set('alt','')
        if e.tag=='iframe':
            e.drop_tree()
    for p in node.xpath('.//p[not(.//img)]'):
        if not txt(p):p.drop_tree()
    return serial(node)
def titlebar(title,topic='',url='',lead='',extra=''):
    if not url and topic=='Illinois Behavioral Health Group':topic=''
    crumb=link(url,topic) if url else topic
    return f'<div class="titlebar"><div class="wrap">'+(f'<div class="kicker">{crumb}</div>' if topic else '')+'<h1>'+title+'</h1>'+('<p>'+lead+'</p>' if lead else '')+extra+'</div></div>'
def sectionlinks(items):
    return '<div class="jump">'+listing(items)+'</div>'
roster={}
for listingpage in ['about','administrators']:
    for card in doc(listingpage).xpath('.//article'):
        roster[card.xpath('./a/@href')[0].strip('/')]=(card.xpath('.//img/@src')[0],listingpage)
def team_page(a,page):
    isstaff=page=='about'
    items=[("Clinical leadership","#clinical-leadership-team"),("Supervisors","#clinical-supervisors"),("Clinicians","#clinicians"),("Administrators","/administrators")] if isstaff else [("Our clinicians","/about")]
    def render_card(item,lead=''):
        t=item.xpath('.//h3')[0]
        fullname=' '.join(t.itertext()).strip()
        named=fullname.split('PsyD ',1)
        if len(named)>1: person=named[0]+'PsyD';role=named[1]
        elif t.xpath('.//br'):person=fullname.split()[0];role=fullname[len(person):].strip()
        else:person=fullname;role=''
        url=item.xpath('.//a/@href')[0]
        photo=item.xpath('.//img/@src')[0]
        return link(url,pic(photo,person)+f'<h3>{esc(person)}</h3>'+(f'<p>{esc(role or lead)}</p>' if role or lead else '')+'<span class="more" aria-hidden="true">Read more</span>','person-card')
    out=titlebar('Our clinicians' if isstaff else 'Our administrators',extra=sectionlinks(items))
    groups=a.xpath('.//div[contains(@class,"staff-grid-section")]')
    out+='<div class="people wrap">'
    if isstaff:
        lead=groups[0].xpath('.//article')[0]
        target=lead.xpath('.//a/@href')[0]
        src=lead.xpath('.//img/@src')[0]
        role=txt(groups[0].xpath('.//h1')[0])
        name=txt(lead.xpath('.//h3')[0])
        out+=f'''<section class="clinical-officer" aria-label="{role}">{link(target,pic(src,name,'',False))}<div>
        <h2 class="kicker">{role}</h2><h3>{name}</h3>
        <p>Dr. Lipson works with children and families in English and Spanish. As Training Director, she also oversees our doctoral internship and postdoctoral training programs.</p>
        {link(target,"Read more","more")}</div></section>'''
        groups=groups[1:]
    for g in groups:
        heading=txt(g.xpath('.//h1')[0]) if isstaff else "Administrators"
        out+='<section id="'+slug(heading)+'">'+('<h2>'+heading+'</h2>' if isstaff else '')+'<div class="roster">'+''.join(render_card(e) for e in g.xpath('.//article'))+'</div></section>'
    return out+'</div>'
def profile(a,page):
    e=a.xpath('.//*[@class="page-title" or @class="section-title"]')[0]
    name=' '.join(e.itertext()).strip().replace('<br>',' ')
    prof=a.xpath('.//div[@class="default-page-content"]')[0]
    photos=prof.xpath('.//img')
    url,listingpage=roster.get(page,(None,'about'))
    if photos:
        url=photos[0].get('src')
        photos[0].drop_tree()
    back='Administrators' if listingpage=='administrators' else 'Clinicians'
    if back=='Administrators':
        name,role=name.split(' ',1)
        name=esc(name)+' <small>'+esc(role)+'</small>'
    else:
        name=esc(name)
        if 'PsyD ' in name:
            person,position=name.split('PsyD ',1)
            name=person+'PsyD <small>'+position+'</small>'
        if page.startswith('staff/stacey-lipson-'):name+=' <small>Chief Clinical Officer</small>'
    return f'''<div class="bio"><div class="wrap bio-inner"><div>{pic(url,txt(e).split('PsyD')[0].strip(', ') if 'PsyD' in txt(e) else txt(e).replace('<br>',' '),'',False) if url else ''}</div>
        <div><div class="kicker">{link("/"+listingpage,"Our "+back)}</div><h1>{name}</h1>
        <div class="prose">{clean(prof,page)}</div><div class="hero-buttons">{booking()}{link('/'+listingpage,'All '+back,'button outline')}</div></div></div></div>'''
def accordion(a,page):
    title=txt(a.xpath('.//h1')[0])
    intro=a.xpath('.//div[@class="default-page-content"]')[0]
    out=titlebar(title,'Patient information')+'<div class="wrap questions"><div class="prose">'+clean(intro,page)
    for i,item in enumerate(a.xpath('.//div[contains(@class,"acc-item__header")]')):
        head=txt(item)
        body=item.getnext()
        out+=f'<details class="qa" id="{slug(head)}"><summary>{esc(head)}</summary>{clean(body,page)}</details>'
    img=a.xpath('.//img/@src')[-1]
    out+='</div><aside>'+pic(img)+'<h2>Have a question?</h2><p>Talk with our team about services and appointments.</p>'+call+link('/contact','Contact Us','button outline')+'</aside></div>'
    return out
def insurance(a,page):
    container=a.xpath('.//div[@class="default-page-content"]')[0]
    plain=[]; groups=[]
    for e in container.xpath('./p'):
        if not txt(e):continue
        if e.getnext() is not None and e.getnext().tag=='ul':
            sites=e.getnext()
            if txt(e)=='Ascension BCBS HMO':
                sites=html.fromstring(
                    '<ul><li><strong>Ascension CIN</strong><br> Sites 197 and 494</li>'
                    '<li><strong>UChicago Medicine Physician Partners</strong><br> Sites 213 and 507</li></ul>')
            groups.append('<details class="qa"><summary>'+esc(txt(e))+'</summary>'+clean(sites,page)+'</details>')
        else:plain.append('<li>'+icon('check')+esc(txt(e))+'</li>')
    groups.append('<details class="qa" id="prime-healthcare-hmo"><summary>Prime Healthcare HMO CIN</summary>'
                  '<ul><li>Site #492 · '+link(phone,'Call to confirm the start date')+'</li></ul></details>')
    search='''<div class="insurance-search" hidden><label for="insurance-query">Find your plan or HMO site</label><div class="search-wrap"><svg class="ui" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.8" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="m15 15 7 7"/></svg><input type="search" id="insurance-query" autocomplete="off" placeholder="Insurer, group or site number"></div></div>'''
    return titlebar('Insurance we accept','',lead='Coverage varies by plan. Please confirm your benefits with your insurer or call our team at '+link(phone,'(847) 329-9210')+'.',extra=search)+f'''<div class="wrap plans">{logos([0,1,2,3,7,5])}
    <details class="partner-list"><summary>More insurance partners {icon('down')}</summary>{logos([6,4,8,9,10,11])}</details>
    <div role="status" id="plan-status"></div>
    <div class="plan-sections">
    <section id="networks"><h2>{art(8)}Plans and networks</h2><ul class="plan-list">{''.join(sorted(plain))}</ul></section>
    <section id="hmo"><h2>{art(11)}BCBS HMO medical groups</h2><p>Select a group to view participating site numbers.</p>{''.join(groups)}</section></div></div>'''
def contact(a,page):
    # Original offline form samples remain in the archived version, out of the patient path.
    region=a.xpath('.//div[contains(@class,"contact-form-section")]')[0]
    directions=next(row[6] for row in office_data() if row[0]=='Skokie')
    office=link(directions,icon('pin')+'<span>5550 W. Touhy Ave., Suite 404<br>Skokie, IL 60077</span>')
    if page=='appointment-request':
        title='Request an appointment'
        lead=''
        detail=f'''<section>{art(7)}<h2>Call our intake team</h2><p>Ask about therapy, testing, insurance, or appointment times.</p>
        <div class="intake-line">{call}<a class="mail" href="{email}" aria-label="Email support at support@illinoisbhg.com">{icon('email')}<span class="full-email">support@illinoisbhg.com</span><span class="short-email">Email support</span></a></div></section>
        <section>{art(9)}<h2>Request care online</h2><p>New patients can send a request through Valant.</p>
        {link(intake,icon('doc')+'Open new patient form','button main-btn')}</section>'''
        tasks=[(8,'Check insurance','/insurances-accepted'),(10,'Choose an office','/locations'),(14,'Client forms','/client-forms'),(5,'Common questions','/faqs')]
        extra='<section class="request-support"><h2>Planning your first visit</h2><div>'+''.join(link(path,art(i)+name) for i,name,path in tasks)+'</div></section>'
    else:
        title='Contact us'
        lead='For appointments and questions about our services, reach our team at one number for all four offices.'
        detail=f'''<section>{art(7)}<h2>Contact our office</h2><div class="details-list">{call}{mail}{office}</div>{link('/locations','View all office locations','more')}</section>
        <section>{art(9)}<h2>Request an appointment</h2><p>Looking for a therapist or a psychological evaluation? Get in touch with our intake team to discuss options for you or your family.</p>{booking()}</section>'''
        extra=''
    return titlebar(title,'Illinois Behavioral Health Group',lead=lead)+f'''<div class="wrap contact-body"><div class="contact-choices" id="intake-options">{detail}</div>
        <div class="returning">{icon('person')}<div>Already a client? {link(portal,'Sign in to the client portal')}</div></div>{extra}</div>'''
def blog(a,page):
    posts=a.xpath('.//div[@class="posts-list-wrap"]')[0]
    for anchor in posts.xpath('.//a[contains(@class,"content-btn")]'):
        row=anchor.xpath('ancestor::article')[0]
        title=txt(row.xpath('.//h3')[0])
        anchor.set('aria-label','Read '+title)
    for thumb in posts.xpath('.//a[@class="thumbnail-wrap"]'):
        post=thumb.get('href','')
        if not thumb.xpath('.//img'):
            src=doc(post.strip('/')).xpath('.//header/img/@src')
            if 'winter-blues' in post:src=[media[218]]
            elif 'gratitude' in post:src=[media[135]]
            elif 'mindfulness' in post:src=[media[74]]
            elif 'resilience' in post:src=[media[0]]
            elif 'infidelity' in post:src=[media[55]]
            elif 'adhd' in post:src=[media[23]]
            if not src:src=[media[181]]
            thumb.append(html.fromstring(pic(src[0])))
        for prefix,number in [('/the-mental-health-impact-of-chronic-illness',229),('/discover-healing-paths-',68),('/navigating-the-journey-together-marriage-',216)]:
            if post.startswith(prefix):
                photo=thumb.xpath('.//img')[0]
                photo.set('src',media[number])
                for attr in ('width','height','srcset','sizes'):photo.attrib.pop(attr,None)
        thumb.set('tabindex','-1')
        thumb.set('aria-hidden','true')
    for nav in posts.xpath('.//nav'):
        nav.set('aria-label','Blog pages');nav.attrib.pop('role',None)
    for el in posts.xpath('.//a[contains(@class,"page-numbers")]'):
        if txt(el)=='»':el.text='Next'
        if txt(el)=='«':el.text='Previous'
    for e in posts.xpath('.//h3'):e.tag='h2'
    label=''
    if '/category/' in page: label=page.split('/')[2].replace('--',' / ').replace('-',' ').title()
    if '/author/' in page: label='Stacey Lipson'
    return titlebar('Blog'+(' · '+esc(label) if label else ''),'Resources',extra=(sectionlinks([('All articles','/blog/')]) if label else ''))+'<div class="wrap archive">'+clean(posts,page)+'</div>'
def article(a,page):
    box=a.xpath('.//div[@class="page-content clearfix"]')[0]
    title=txt(box.xpath('.//*[@class="page-title"]')[0])
    body=box.xpath('.//div[@class="default-page-content"]')[0]
    meta=''.join(clean(v,page) for v in box.xpath('./div[not(@class="default-page-content")]'))
    extra=''
    for e in body.xpath('.//h1'):e.tag='h2'
    return f'<article class="reading"><div class="kicker">{link("/blog/","Blog")}</div><h1>{esc(title)}</h1><div class="byline">{meta}</div>{extra}<div class="prose">{clean(body,page)}</div>{link("/blog/","All Articles","button outline")}</article>'

labels={'services':'Our services','therapy':'Therapy','family-therapy':'Family therapy','couples-counseling':'Couples counseling','play-therapy':'Play therapy','therapy-for-anxiety-in-skokie-il':'Therapy for anxiety','therapy-for-depression-skokie-il':'Therapy for depression'}
specialties=['add-adhd-counseling','anger-management','autism','biofeedback','child-adolescent-therapy','cognitive-behavioral-therapy','conflict-resolution','counseling-for-anxiety','counseling-for-new-mothers','counseling-for-trauma','dialectical-behavior-therapy','disordered-eating','emdr','emotion-focused-therapy','grief-bereavement-counseling','group-therapy','lgbtqia-individual-therapy','life-transitions','mindfulness-based-therapy','neurofeedback','obsessive-compulsive-disorder','parenting-coaching','pre-marital-counseling','ptsd','social-anxiety-disorder-counseling','therapy-for-depression','therapy-for-self-esteem','therapy-for-teens','womens-issues']
def more_specialties():
    items=[]
    for slugstr in specialties:
        el=doc(slugstr).xpath('.//h1')[0]
        items.append((esc(txt(el)),'/'+slugstr))
    return '<section class="specialties"><h2>More specialties and approaches</h2><div class="directory">'+listing(items)+'</div></section>'
def general(a,page):
    # Retain all original rich text and inline links, using a single page heading.
    is_service=page in ('therapy','services')
    context='Our services'; parent='/services'
    if page in ('mental-health-links','physical-health-links'):context='Resources';parent=''
    if page in ('notice-of-privacy-practices','client-forms','informacion-en-espanol','thank-you'): context='Patient information';parent=''
    if page in [i[1][1:] for i in careers]:context='Careers &amp; clinical training';parent='/job-positions'
    if page.startswith(('therapy-chicago','therapy-skokie','therapy-oak','therapy-northfield')):context='Our locations';parent='/locations'
    if page=='informacion-en-espanol':context='Illinois Behavioral Health Group'
    add=''
    if page in labels:title=labels[page]
    else:
        heads=a.xpath('.//h1|.//*[@class="page-title"]')
        title=esc(txt(heads[0]))
        heads[0].drop_tree()
    if is_service:
        context="Illinois Behavioral Health Group";parent=''
        add=sectionlinks([('Individual','#individual'),('Couples &amp; family','#couples-family'),('Play therapy','#play'),('Group therapy','/group-therapy'),('Testing','/assessments'),('Telehealth','/online-therapy')])
    if page=='therapy':add=sectionlinks([('Individual','#individual'),('Couples &amp; family','#couples-family'),('Play therapy','#play'),('Group therapy','/group-therapy'),('Children &amp; teens','/child-adolescent-therapy')])
    if page=='assessments':
        add=sectionlinks(testing)
    if page=='child-adolescent-therapy':add=sectionlinks([('Play Therapy','/play-therapy'),('Therapy for Teens','/therapy-for-teens')])
    if page=='job-positions':
        title='Careers and clinical training'
        context='';parent=''
        add=sectionlinks([('Testing positions','#testing-positions'),('Therapist positions','#therapist-positions'),('How to apply','#apply'),('Continuing education','#education'),('Training programs','#training')])
    if page=='individual-therapy':title='Individual therapy'
    out=titlebar(title,context,parent,extra=add)
    for e in a.xpath('.//h1'):e.tag='h2'
    out+='<div class="wrap content-body '+('index-services' if is_service else '')+' '+page+'">'
    banner=a.xpath('.//header/img/@src')
    split=False;first=True;idx=0
    for block in a:
        block_type=block.get('data-section-type','')
        if block_type=='interior_page_banner__' or not txt(block):continue
        if block_type=='content_field_split_color':
            split=True
            cont=block.xpath('.//div[@class="col-content__inner"]')[0]
            if page in ['assessments','individual-therapy'] and (page=='assessments' or idx==0):
                headers=['What to expect during testing','What we assess','Insurance and prior evaluations'] if page=='assessments' else ['What does individual therapy look like?']
                cont.insert(0,html.fromstring('<h2>'+headers[idx]+'</h2>'))
            src=block.xpath('.//div[@class="col-image"]//img')[0]
            sec_id=''
            if is_service:
                sec_id=' id="'+['individual','couples-family','family','play','testing','telehealth'][idx]+'"'
                if idx==4 and page=='therapy':sec_id=' id="group"'
                if idx==4 and page=='therapy':cont.xpath('.//a[contains(@class,"content-btn")]')[0].set('href','/group-therapy')
                if idx==1:
                    actions=cont.xpath('.//div[@class="btn-wrap"]')[0]
                    actions.xpath('.//a')[0].text="Couples counseling"
                    actions.append(html.fromstring(link('/family-therapy','Family therapy','btn content-btn')))
            out+=f'<section class="split"'+sec_id+'><div class="prose">'+(art([0,1,2,15,3 if page=='services' else 16,6][idx]) if is_service else '')+clean(cont,page)+'</div>'+pic(src.get('src'),src.get('alt',''),'split-img',idx>0)+'</section>'
            idx+=1
        else:
            cont=block.xpath('.//div[@class="page-content clearfix"]|.//div[@class="container"]')[ -1 ]
            if first and banner and page not in ('notice-of-privacy-practices','thank-you') and not a.xpath('.//figure'):
                out+='<div class="article-banner">'+pic(banner[0],'','',False)+'</div>'
            out+='<div class="prose copy">'+clean(cont,page)+'</div>'
        first=False
    if page=='emdr':out+=sectionlinks([('Virtual EMDR','/virtual-emdr')])
    if page=='therapy-skokie-il':
        out+='<section class="specialties"><h2>Explore care in Skokie</h2>'+sectionlinks([('Individual therapy','/individual-therapy-skokie-il'),('Couples counseling','/couples-therapist-skokie-il'),('Couples therapy','/couples-therapy-skokie-il'),('Family therapy','/family-therapy-services-in-skokie-il'),('Autism evaluation','/autism-evaluation-skokie')])+'</section>'
    if is_service:out+=more_specialties()
    if page=='job-positions':out+='<section class="specialties" id="training"><h2>Clinical training</h2><div class="training">'+listing(careers[1:])+'</div></section>'
    return out+map_block(a)+'</div>'

def main_content(a,page):
    if page=='':return home(a)
    if page=='404':return '<div class="wrap reading prose">'+clean(a[0],page)+'</div>'
    if page in ['about','administrators']:return team_page(a,page)
    if page.startswith('staff/'):return profile(a,page)
    if page=='locations':
        return locator(True)
    if page in ['faqs','conditions-treated']:return accordion(a,page)
    if page=='insurances-accepted':return insurance(a,page)
    if page in ['contact','appointment-request']:return contact(a,page)
    if page=='blog' or page.startswith('blog/'):return blog(a,page)
    if a.xpath('.//div[contains(@class,"single-post-template")]'):return article(a,page)
    return general(a,page)
def career_layout(content):
    """Give applicants a short path to each opening, contact, or training track."""
    root=html.fragment_fromstring(content,create_parent='main')
    body=root.xpath('.//div[@class="default-page-content"]')[0]
    sections={}
    for elem in body:
        if elem.tag in ('h2','h3'):
            key=elem.get('id') or slug(txt(elem))
            sections[key]=[txt(elem)]
        else:
            sections[key].append(elem)
    def block(nodes):
        return ''.join(serial(el) for el in nodes)
    def role(key,number):
        name,degree,place,*description=sections[key]
        details=block(description)
        if key=='testing-positions':
            label,*items=sections['position-highlights']
            details+='<h4>'+esc(label)+'</h4>'+block(items)
        return f'''<details class="role" id="{key}"><summary>{art(number)}
        <span class="role-info"><strong>{esc(name)}</strong>
        <span>{esc(txt(degree))}</span>
        <span class="workplace">{icon('pin')}{esc(txt(place))}</span></span>
        <span class="toggle-role"><span class="show">View details</span><span class="hide">Close</span>{icon('down')}</span>
        </summary><div class="job-text">{details}</div></details>'''
    def feature(key):
        title,*items=sections[key]
        return f'<details class="qa benefit"><summary>{esc(title)}</summary><div class="job-text">{block(items)}</div></details>'
    apply_title,*instructions=sections['apply']
    edu_title,*edu=sections['education']
    why,*culture=sections['why-ibhg']
    programs=root.xpath('.//div[@class="training"]/a')
    def track(j):
        return f'''<div class="track">{icon('book')}<div>{serial(programs[j])}{serial(programs[j+2])}</div></div>'''
    nav=[('Open positions','openings','briefcase'),('How to apply','apply','doc'),('Clinical training','training','book'),('Continuing education','education','cal')]
    shortcuts=''.join(link('#'+key,icon(mark)+label) for label,key,mark in nav)
    return f'''<div class="wrap careers-lead">
    <div class="story-intro"><div><h1>{esc(txt(root.xpath('.//h1')[0]))}</h1>
    <nav aria-label="Careers and training" class="career-nav">{shortcuts}</nav></div>
    <figure class="post-thumbnail"><img src="{media[26]}" alt="A group discussion in a sunlit office" fetchpriority="high" decoding="async"></figure></div></div>
    <div class="wrap career-body">
      <section id="openings"><h2>Open positions</h2>
        {role('testing-positions',3)}{role('therapist-positions',0)}
      </section>
      <section id="apply" class="apply-now">
        <h2>{icon('email')}{esc(apply_title)}</h2><div>{block(instructions)}</div>
      </section>
      <section class="practice-life"><div class="job-text">
        <h2>{esc(why)}</h2>{block(culture)}</div>
        <div class="benefits">{feature('work-environment')}{feature('compensation-benefits')}{feature('our-culture')}</div>
      </section>
      <section id="training"><h2>Clinical training</h2><div class="tracks">{track(0)}{track(1)}</div></section>
      <section id="education"><h2>{esc(edu_title)}</h2><div class="education-copy">{block(edu)}</div></section>
    </div>'''

def editorial(content,page):
    if page=='job-positions':
        content=content.replace('<h2><strong><span>1) Licensed Clinical Psychologist (PsyD/PhD) – Psychological/Neuropsychological Testing Focus</span></strong></h2>', '<h2 id="testing-positions">Clinical psychologist for psychological and neuropsychological testing</h2><p class="credentials">Licensed clinical psychologist (PsyD/PhD)</p>')
        content=content.replace('<h3><span><strong><span>2) Licensed Psychologist or Licensed Therapist (PsyD/PhD, LCPC, LCSW, LMFT, LPC, LSW, or ALMFT)</span></strong></span></h3>','<h2 id="therapist-positions">Licensed psychologist or therapist</h2><p class="credentials">PsyD/PhD, LCPC, LCSW, LMFT, LPC, LSW, or ALMFT</p>')
        content=content.replace('<h3><span><strong><span>Apply Today</span></strong></span></h3>', '<h2 id="apply">How to apply</h2>')
        content=re.sub(r'<p><strong><u>Continuing Education\s*</u></strong></p>' , '<h2 id="education">Continuing education</h2>',content)
        content=re.sub(r'<p>This role is ideal for a psychologist who enjoys diagnostic work,.*?training-focused environment.</p>', '<p>Work with colleagues on complex diagnostic cases, build your testing caseload, and supervise doctoral trainees in a practice that emphasizes clinical training.</p>', content)
        content=content.replace('75% therapy /25% testing','75% therapy and 25% testing')
        for recipient in ['slipson@illinoisbhg.com','ksorensen@illinoisbhg.com']:
            content=content.replace(recipient,link('mailto:'+recipient,recipient))
    if page in specialties:
        for before,after in [
            ("I’m confident I can help. My practice offers the most effective forms of treatment, to get the relief from anxiety that you deserve.","our therapists can work with you to find an approach to managing anxiety that fits your needs."),
            ("I am confident that I can help and invite you to contact me today","we invite you to contact our team"),
            ("I invite you to","we invite you to"),("I encourage you to","we encourage you to"),
            ("As a licensed mental health professional, I have extensive training in helping patients overcome and grow from their OCD. And together, we’ll create a strategy that works explicitly for you.", "Our therapists work with people who have OCD to develop strategies that fit their daily lives."),
            ("Contact me today. I look forward to speaking with you about how I can help.","Contact our team to discuss how we can help."),
            ("Contact me today to see how I can help.","Contact our team to discuss your options."),
            ("contact me today","contact our team"),("Contact me today","Contact our team"),
            ("please give my office a call","please call our office"),
            ("I offer ADHD testing","We offer ADHD testing"),
            ("I would be happy to share how I can help your child achieve success and grow.","We can discuss your child’s needs and what support might help them thrive."),
            ("I would be happy to speak with you about how I may be able to help.","We can discuss how our therapists can help."),
            ("I would be happy to speak with you about how I can help.","We can talk with you about your needs and preferences."),
            ("dialectic behavioral therapy","dialectical behavior therapy"),
            ("I would be happy to discuss how I may be able to help.","We can discuss your options together."),
            ("please get in touch with me","please get in touch with us"),
            ("please reach out to me","please reach out to our team"),
            ("As an LGBTQIA+ therapist, I am committed to helping clients of all genders, sexual identities and expressions feel not only safe but truly respected.","Our LGBTQIA+ therapy services are designed to help clients of all genders, sexual identities, and expressions feel safe and respected."),
            ("I’m here to lend that helping hand and offer","Our therapists offer"),
            ("I’m here to share what I have learned over the years so you can gain control over your own actions and your home.","Our coaches share practical tools to help you respond to challenges at home."),
            ("Then please get in touch with us. we invite you to ask as many questions as you need to see if you think we will be a good fit for one another.","Get in touch with our team. Ask as many questions as you need to decide whether coaching is a good fit for your family."),
            ("I have personally seen amazing transformation through therapy and want to offer the help you need to enjoy life again.","We can talk through your goals and help you take the next step."),
            ("I want you to know that you are not alone and there are people who can help.","You are not alone. There are people who can help."),
            ("Many of my clients","Many of our clients"),
            ("I understand the social stigmas that come with the label of being depressed and thus aim to help clients sort out their environmental, biological, and circumstantial factors while offering support and care through a very dark time in their lives.","We understand the stigma that can accompany depression. Our clinicians offer support as you explore the role of your environment, biology, and life circumstances."),
            ("I would be honored to walk with you on your journey.","We would be glad to talk through your options."),
            ("This is not an exhaustive list of reasons why a teen may want to speak with a therapist by any means.","Teens may have many other reasons to speak with a therapist."),
            ("free consultation</p>","free consultation.</p>"),
            ("how I can help","how we can help")]:
            content=content.replace(before,after)
    if page=='healthy-posture-for-gardening-season':
        content=content.replace(" And if you are already dealing with back or neck pain and would like a free chiropractic consultation, give us a call or stop by our office.","")
    if page=='group-therapy':
        start=content.index('<p><strong>Current Groups:')
        finish=content.index('</p>',content.index('Please contact our Intake Team',start))+4
        content=content[:start]+f'''<div class="schedule"><h2>Group therapy schedule</h2>
        <p><strong>DBT skills for interpersonal effectiveness</strong><span>Tuesdays at 1 p.m. · October 27 start</span></p>
        <p><strong>DBT distress tolerance</strong><span>Mondays at 5 p.m. · October 26 start</span></p>
        <p><strong>Loved ones of someone struggling with addiction</strong><span>Start date to be announced</span></p></div>
        <p>To confirm dates and openings, call our intake team at {link(phone,'(847) 329-9210')} and select option 1, or email {link(email,'support@illinoisbhg.com')}.</p>'''+content[finish:]
    if page=='postdoctoral-admissions-support-and-initial-placement-data':
        content=content.replace('Content coming soon...', 'Admissions and placement data will be posted here when available. In the meantime, visit the '+link('/postdoctoral-training','postdoctoral training program')+' for application details or '+link('/contact','contact our office')+' with questions.')
    if page in ('services','online-therapy'):
        content=content.replace('At Illinois Behavioral Health Group, we know your time and energy are limited resources; that’s why we offer an affordable, convenient, and easy to use our Telehealth therapy option that can be enjoyed from the comfort of your living room.', 'Telehealth lets you meet with your IBHG therapist from the comfort of home.').replace('Virtual therapy at Illinois Behavioral Health Group can help you to meet your needs AND skip the commute to the therapy office altogether.', 'A video visit lets you make time for therapy and skip the commute.').replace('as a supplemental to','as a supplement to')
        content=content.replace('Set up is easy! To setup an appointment with any of our highly qualified therapists, please <a href="/appointment-request" rel="nofollow">click here</a>. Make sure that your computer has video capability so that you and your therapist can see each other. Once you have met with your therapist for the first time, you can arrange for another meeting with him/her directly.', 'To get started, '+link(book,'request a telehealth appointment')+'. Check that your computer has a working camera so you and your therapist can see each other. After the first session, you can schedule follow-up visits directly with your therapist.')
        content=content.replace('Insurance covers Telehealth services.','Telehealth coverage varies by plan. '+link('/insurances-accepted','View the insurance list')+' or call '+link(phone,'(847) 329-9210')+' to ask about your benefits.')
    if page=='faqs':
        content=content.replace('No , we do not','No, we do not').replace('For more detailed information about the conditions that we treat, please <a href="/conditions-treated">click here to read more</a>.','See the '+link('/conditions-treated','conditions we treat')+' for more detail.')
        content=content.replace('Please call our main number at (847) 329-9210 in order to set up your initial appointment.', 'Call '+link(phone,'(847) 329-9210')+' or '+link(book,'request an appointment online')+'.')
        content=content.replace('Forms can be found in the patient portal section of our website or in any one of our four offices.', 'You can find '+link('/client-forms','registration forms')+' on our website, in the '+link(portal,'client portal')+', or at any of our four offices.')
        content=content.replace('Illinois Behavioral Health Group accepts most major insurances and all forms of payment.', 'Illinois Behavioral Health Group accepts '+link('/insurances-accepted','most major insurance plans')+' and all forms of payment.')
    if page in ('mental-health-links','physical-health-links'):
        content=content.replace('over-all','overall')
        content=re.sub(r'<p><strong>([^<]+)</strong></p><ul>',r'<h2 class="resource-topic">\1</h2><ul>',content)
        content=re.sub(r'<a [^>]*>National Center for PTSD\s*</a>(?=<a [^>]*>Real Warriors)', '',content)
    if page=='informacion-en-espanol':
        paragraphs=[
            'En Illinois Behavioral Health Group, nuestros terapeutas le ayudan a definir sus metas y a enfrentar los desafíos de la vida con mayor confianza y satisfacción personal. Ofrecemos terapia individual, familiar y de pareja en español.',
            'Contamos con cuatro consultorios en Chicago, Skokie, Northfield y Oak Brook. Atendemos a personas que buscan apoyo para la depresión, la ansiedad, los ataques de pánico, el trauma, las adicciones y el manejo del enojo. Las sesiones suelen durar entre 45 y 53 minutos y, por lo general, se realizan una vez por semana.',
            'Para programar una evaluación inicial, llame al '+link(phone,'(847) 329-9210')+'. Durante la llamada, nuestra coordinadora de admisiones le pedirá sus datos personales y la información de su seguro médico. Le ayudará a programar su primera cita con un terapeuta adecuado para usted. Nos comunicaremos directamente con su aseguradora y le avisaremos si necesitamos más información.',
            'Por favor, traiga su tarjeta de seguro médico y una identificación con fotografía a la primera cita. Su terapeuta hará una evaluación inicial para conocer los motivos de su consulta. Juntos establecerán sus metas y elaborarán un plan de tratamiento.',
            'Será un placer brindarle servicios de salud mental de alta calidad.']
        replacement=iter(paragraphs)
        content=re.sub(r'<p>.*?</p>',lambda m:'<p>'+next(replacement)+'</p>',content,count=5,flags=re.S)
        content=content.split('<section class="action">')[0]+f'''<section class="action"><div class="wrap"><div class="action-note">{art(7)}<div><h2>¿Cómo podemos ayudarle?</h2><p>Llame a nuestro equipo para programar una cita en español.</p></div></div>{link(phone,icon('phone')+'(847) 329-9210','button main-btn')}</div></section>'''
    return content.replace('THE MENTAL HEALTH IMPACT OF CHRONIC ILLNESS','The Mental Health Impact of Chronic Illness')
def metadata(meta,content,page):
    names={'':'Illinois Behavioral Health Group | Therapy & Testing in Chicagoland','blog':'Behavioral Health Blog','job-positions':'Careers and Clinical Training','faqs':'Frequently Asked Questions','about':'Our Clinicians','administrators':'Our Administrators','contact':'Contact Us','services':'Therapy, Testing & Telehealth','individual-therapy':'Individual Therapy','appointment-request':'Request an Appointment','insurances-accepted':'Insurance We Accept','locations':'Chicagoland Office Locations'}
    h=html.fromstring(content).xpath('descendant-or-self::h1')
    if not h:return meta
    title=names.get(page,' '.join(' '.join(h[0].itertext()).split()))
    if page.startswith('staff/stacey-lipson'):title='Stacey Lipson, PsyD | Chief Clinical Officer'
    if page.startswith('blog/page/'):title='Behavioral Health Blog | Page '+page.split('/')[-1]
    if page.startswith('blog/category/') and '/page/' in page:title+=' | Page '+page.split('/')[-1]
    if page:title+=' | Illinois Behavioral Health Group'
    meta=re.sub(r'<title>.*?</title>',lambda m:'<title>'+esc(title)+'</title>',meta,flags=re.S)
    meta=re.sub(r'<meta content="[^"]*" property="og:title">',lambda m:'<meta content="'+esc(title)+'" property="og:title">',meta)
    meta=meta.replace('Mitchel Dornfeld','Mitchell Dornfeld')
    if page=='locations':
        meta=meta.replace('Illinois Behavioral Health Group provides therapy for all ages from young children to older adults in Evanston, Chicago, Skokie &amp; Northfield Illinois.', 'Find addresses, phone numbers and directions for our offices in Chicago, Skokie, Northfield and Oak Brook, Illinois.')
        meta=meta.replace('Illinois Behavioral Health Group provides therapy for all ages from young children to older adults in Evanston, Chicago, Skokie & Northfield Illinois.', 'Find addresses, phone numbers and directions for our offices in Chicago, Skokie, Northfield and Oak Brook, Illinois.')
    if page=='psychological-testing-therapy-in-skokie-il':
        summary='Illinois Behavioral Health Group offers psychological testing in Skokie and Oak Brook, Illinois. Learn what testing can assess and how results guide care.'
        meta=re.sub(r'<meta content="[^"]*" (name="description"|property="og:description")>',lambda m:'<meta content="'+summary+'" '+m[1]+'>',meta)
        def testing_locations(match):
            data=json.loads(match[2])
            if data.get('@type')!='Service':return match[0]
            data['description']=summary
            skokie=data['areaServed']
            skokie['address']['addressLocality']='Skokie'
            oak_brook=copy.deepcopy(skokie)
            oak_brook['address'].update(streetAddress='1100 Jorie Boulevard, Suite 220',addressLocality='Oak Brook',postalCode='60523')
            data['areaServed']=[skokie,oak_brook]
            return match[1]+json.dumps(data,ensure_ascii=False,separators=(',',':'))+match[3]
        meta=re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',testing_locations,meta,flags=re.S)
    if page=='':
        summary='Meet the clinicians at Illinois Behavioral Health Group. Explore therapy and psychological testing in Chicago, Skokie, Northfield, and Oak Brook, plus telehealth.'
        meta=re.sub(r'<meta content="[^"]*" (name="description"|property="og:description")>',lambda m:'<meta content="'+summary+'" '+m[1]+'>',meta)
    return meta

def build():
    for path in sorted(SRC.rglob('*.html')):
        relative=path.relative_to(SRC)
        page='/'.join(relative.parts[:-1]) if path.name!='404.html' else '404'
        d=read(path)
        head=d.find("head")
        for e in head.xpath('./style|./link[@rel="stylesheet"]|./meta[@charset]|./script[not(@type="application/ld+json")]'):e.drop_tree()
        for e in head.xpath('./meta[@name="viewport"]'):e.set('content','width=device-width, initial-scale=1')
        meta=''.join(serial(e) for e in head)
        a=d.xpath('//main')[0]
        if page=='therapy-for-anxiety-chicago-il':
            for e in a.xpath('.//p[contains(.,"section of placeholder text")]'):
                e.drop_tree()
        if page=='postdoctoral-training':
            for e in a.xpath('.//a[contains(@href,"Program-Brochure-IBHG")]'):
                e.text='2027–2028 program brochure (PDF)'
                e.getparent().text='Postdoctoral training materials — '
                e.tail=' and '
                e.getnext().text='program brochure, alternate version (PDF)'
                e.getnext().tail='.'
        if page=='autism-testing-chicago-il':
            for e in a.xpath('.//h1'):
                if e.text:e.text=e.text.replace('Skokie','Chicago')
        if page.startswith('staff/'):
            person_name=' '.join(a.xpath('.//*[@class="page-title" or @class="section-title"]')[0].itertext()).replace('<br>',' ').strip()
            if page in roster and roster[page][1]=='administrators':
                headTitle=esc(person_name)+' | Illinois Behavioral Health Group'
                meta=re.sub(r'<title>.*?</title>','<title>'+headTitle+'</title>',meta,flags=re.S)
        try: rendered=main_content(a,page)
        except Exception:
            print("Failed page",page);raise
        content=rendered
        if page in [entry[1][1:] for entry in careers]:
            content=rendered+f'''<section class="action"><div class="wrap"><h2>Careers and clinical training</h2><div class="hero-buttons">{link("/job-positions","Job Positions","button outline")}{link("/job-positions#training","Training Programs","button main-btn")}</div></div></section>'''
        content=content.replace('Skokie , IL','Skokie, IL').replace('We will try my best','We will do our best').replace('manage my care them directly','manage my care with them directly')
        if page=='job-positions':content=rendered
        content=editorial(content,page)
        if page=='job-positions':content=career_layout(content)
        content=condense(content,page,art,media)
        if page=='therapy':
            cities=listing([(city,url) for city,*_,url in office_data()])
            town_links=f'<nav class="therapy-towns" aria-label="Therapy by location"><h2>{icon("pin")}Therapy by location</h2><div>{cities}</div></nav>'
            content=content.replace('<section class="specialties"',town_links+'<section class="specialties"',1)
        content=polish_page(content,page,icon)
        meta=metadata(meta,content,page)
        lang=' lang="es"' if page=='informacion-en-espanol' else ''
        flow='<link rel="stylesheet" href="/assets/ibhg/landscape.css?v=26">' if page not in ('','contact','appointment-request') else ''
        output=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">{meta}
<link rel="preload" as="font" href="/assets/ibhg/DMSans_700Bold.ttf" type="font/ttf" crossorigin>
<link rel="stylesheet" href="/assets/ibhg/site.css?v=26">{flow}<script defer src="/assets/portable.js"></script><script defer src="/assets/ibhg/navigation.js?v=26"></script>
</head><body>{header}
<main id="content"{lang}>{content}</main>
{page_footer(page)}</body></html>'''
        if page=='appointment-request':
            output=output.replace('href="/appointment-request/"','href="#intake-options"')
        (OUT/relative).write_text(output,encoding='utf-8')
if __name__=='__main__':build()
