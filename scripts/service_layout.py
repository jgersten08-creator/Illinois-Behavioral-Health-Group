"""Presentation and copy for the review. Keep specialty content with its related image."""
import re
from html import escape
from lxml import html

# Each row starts at a known content boundary in the source. Indices reference local
# photos. Use the full-size version when a landscape banner cuts off a face.
PAGES={
'austism-testin-oak-brook-il':(3,'Autism testing in Oak Brook',[(0,'What an evaluation can tell you',196),(3,'Early identification and support',117),(6,'What families can expect',49)]),
'autism':(2,'Autism',[(0,'When to consider an evaluation',117),(6,'What you might notice',6),(8,'Understanding your child’s needs',231),(11,'Where to find an evaluation',20)]),
'autism-evaluation-skokie':(3,'Autism evaluation in Skokie',[(0,'Understanding autism',68),(4,'What happens during an evaluation',31),(8,'Who can benefit from an evaluation?',20),(11,'Your results and next steps',192),(15,'Support for your family',63)]),
'autism-testing-chicago-il':(3,'Autism testing in Chicago',[(0,'Talking through your concerns',196),(3,'Testing and recommendations',117),(7,'Support after testing',70)]),
'biofeedback':(0,'Biofeedback',[(0,'How biofeedback works',53),(4,'What to expect',49)]),
'child-adolescent-therapy':(2,'Child and adolescent therapy',[(0,'How therapy can help your child',117),(5,'Approaches we use',6),(11,'When to reach out',179)]),
'cognitive-behavioral-therapy':(0,'Cognitive behavioral therapy',[(0,'How thoughts and feelings connect',48),(4,'Skills to practice between sessions',23)]),
'conflict-resolution':(4,'Conflict resolution',[(0,'When disagreements keep coming up',36),(5,'What happens after an argument',134),(7,'Common sources of conflict',242),(9,'Working toward a resolution',90)]),
'counseling-for-anxiety':(0,'Counseling for anxiety',[(0,'When worry gets in the way',68),(3,'Recognizing anxiety',74)]),
'counseling-for-new-mothers':(2,'Counseling for new mothers',[(0,'Adjusting to life with a baby',60),(3,'Postpartum symptoms',179)]),
'counseling-for-trauma':(0,'Counseling for trauma',[(0,'Finding support after trauma',62),(3,'Recognizing trauma symptoms',38),(13,'Approaches to treatment',196)]),
'couples-therapist-chicago-il':(1,'Couples counseling in Chicago',[(0,'Working through a difficult time',42),(2,'How counseling can help',12),(4,'What you can work on together',150)]),
'couples-therapist-skokie-il':(1,'Couples counseling in Skokie',[(0,'A place for both partners',174),(3,'Building communication skills',216)]),
'couples-therapy-skokie-il':(1,'Couples therapy in Skokie',[(0,'What brings couples to therapy?',216),(4,'Talking through difficult issues',90)]),
'dialectical-behavior-therapy':(0,'Dialectical behavior therapy',[(0,'Understanding intense emotions',214),(3,'Practicing new skills',23),(6,'When DBT may help',74),(9,'Finding a DBT therapist',27)]),
'disordered-eating':(0,'Disordered eating',[(0,'Your relationship with food',196),(4,'Understanding eating patterns',68),(6,'Changes you may notice',106),(8,'Getting support',229)]),
'emdr':(0,'EMDR therapy',[(0,'What is EMDR?',48),(2,'How EMDR works',49),(5,'What people seek help with',107),(8,'Discussing EMDR with a therapist',214)]),
'emotion-focused-therapy':(4,'Emotion-focused therapy',[(0,'Making sense of your emotions',229),(3,'What you can work on',38)]),
'family-therapy-services-in-skokie-il':(16,'Family therapy in Skokie',[(0,'Working together as a family',250),(2,'Communication and trust',56),(5,'A plan for your family',84)]),
'grief-bereavement-counseling':(0,'Grief and bereavement counseling',[(0,'Living with loss',176),(3,'How grief can feel',107),(10,'Support at your own pace',38)]),
'group-therapy':(16,'Group therapy',[(0,'What happens in a group?',41),(3,'Group therapy schedule',247)]),
'individual-therapist-chicago-il':(0,'Individual therapy in Chicago',[(0,'Space to talk about what matters',236),(1,'How individual therapy works',68),(3,'What you can work on',214)]),
'individual-therapy-skokie-il':(0,'Individual therapy in Skokie',[(0,'One-on-one support',196),(3,'What to expect at the office',65),(5,'Your goals for therapy',38)]),
'lgbtqia-individual-therapy':(4,'LGBTQIA+ individual therapy',[(0,'Affirming care',37),(6,'Finding a therapist you trust',36)]),
'life-transitions':(0,'Life transitions',[(0,'Adjusting to a change',233),(2,'Changes that can bring uncertainty',251),(6,'When to speak with a therapist',139)]),
'marriage-counseling-chicago-il':(1,'Marriage counseling in Chicago',[(0,'Making time for your relationship',42),(2,'How marriage counseling works',246),(4,'What to expect together',12)]),
'mindfulness-based-therapy':(0,'Mindfulness-based therapy',[(0,'Bringing attention to the present',53),(2,'When mindfulness may help',74)]),
'neurofeedback':(0,'Neurofeedback',[(0,'How neurofeedback works',115),(3,'What to expect in training',48)]),
'obsessive-compulsive-disorder':(0,'Obsessive-compulsive disorder',[(0,'Understanding OCD',214),(2,'Recognizing common signs',23)]),
'parenting-coaching':(2,'Parent coaching',[(0,'When daily routines get difficult',242),(5,'What you can work on',130),(10,'Setting goals with a coach',90)]),
'pre-marital-counseling':(1,'Premarital counseling',[(0,'Planning a life together',12),(5,'When to consider counseling',42),(7,'Working through disagreements',90),(10,'Conversations before marriage',45)]),
'psychological-testing-therapy-chicago-il':(3,'Psychological testing in Chicago',[(0,'What testing can clarify',152),(2,'The evaluation process',31),(5,'Using your results',49)]),
'ptsd':(0,'Post-traumatic stress disorder',[(0,'Understanding PTSD',8),(3,'Recognizing symptoms',38),(6,'Treatment options',68)]),
'social-anxiety-disorder-counseling':(0,'Social anxiety counseling',[(0,'When social situations feel overwhelming',264),(5,'Situations that may feel difficult',139)]),
'therapist-for-children-skokie-il':(2,'Child therapy in Skokie',[(0,'A space for your child',211),(3,'Working with your child',117),(7,'Planning a first visit',179)]),
'therapy-chicago-il':(4,'Therapy in Chicago',[(0,'Individual therapy',68),(3,'Couples and family therapy',84),(7,'Visiting our Chicago office',65)]),
'therapy-for-anxiety-chicago-il':(0,'Therapy for anxiety in Chicago',[(0,'When anxiety affects daily life',86),(2,'Finding an approach that fits',74),(7,'Talking with a therapist',196)]),
'therapy-for-anxiety-northfield-il':(0,'Therapy for anxiety in Northfield',[(0,'When worry interrupts daily life',87),(1,'Understanding your anxiety',196),(6,'Ways to meet with a therapist',112)]),
'therapy-for-depression':(0,'Therapy for depression',[(0,'Recognizing negative thoughts',94),(3,'Talking about how you feel',139)]),
'therapy-for-depression-chicago-il':(0,'Therapy for depression in Chicago',[(0,'When everyday tasks feel difficult',169),(2,'How we plan your care',23),(6,'Where to start',112)]),
'therapy-for-depression-northfield-il':(0,'Therapy for depression in Northfield',[(0,'When depression affects daily life',10),(1,'Finding an approach that fits',48),(6,'In-person and online visits',112)]),
'therapy-for-self-esteem':(0,'Therapy for self-esteem',[(0,'How you see yourself',135),(2,'Patterns you might notice',23),(5,'Building self-esteem',196)]),
'therapy-for-teens':(2,'Therapy for teens',[(0,'When your teen is struggling',225),(2,'Challenges teens face',211),(6,'Ways to meet with a therapist',139),(14,'Choosing the right support',56)]),
'therapy-northfield-il':(4,'Therapy in Northfield',[(0,'Individual therapy',214),(3,'Couples and family therapy',250),(7,'Visiting our Northfield office',65)]),
'therapy-oak-brook-il':(4,'Therapy in Oak Brook',[(0,'Individual therapy',229),(5,'Couples and family therapy',56),(8,'Psychological testing',20),(11,'Visiting our Oak Brook office',65)]),
'therapy-skokie-il':(4,'Therapy in Skokie',[(0,'Individual therapy',68),(3,'Couples and family therapy',231),(7,'Visiting our Skokie office',65)]),
'virtual-emdr':(6,'Virtual EMDR',[(0,'How online EMDR works',112),(2,'Is virtual EMDR a good fit?',71)]),
'womens-issues':(0,'Women’s mental health',[(0,'What brings women to therapy?',36),(3,'Common mental health concerns',233),(7,'Finding support',229)])
}

EXISTING={
'individual-therapy':(0,'Individual therapy'),
'family-therapy':(16,'Family therapy'),
'couples-counseling':(1,'Couples counseling'),
'play-therapy':(15,'Play therapy'),
'add-adhd-counseling':(2,'ADHD counseling'),
'anger-management':(0,'Anger management'),
'assessments':(3,'Psychological and neuropsychological assessments'),
'psychological-testing-therapy-in-skokie-il':(3,'Psychological testing in Skokie and Oak Brook'),
'autism-testing-skokie-il':(3,'Autism testing in Skokie'),
'therapy-for-anxiety-in-skokie-il':(0,'Therapy for anxiety in Skokie'),
'therapy-for-depression-skokie-il':(0,'Therapy for depression in Skokie'),
'online-therapy':(6,'Telehealth'),
'services':(4,'Our services'),
'therapy':(4,'Therapy'),
**{'adhd-testing-'+c.lower().replace(' ','-')+'-il':(3,'ADHD testing in '+c) for c in ['Skokie','Chicago','Northfield','Oak Brook']}
}

def text(n):return ' '.join(' '.join(n.itertext()).split())
def render(n):return html.tostring(n, encoding='unicode',with_tail=False).replace('viewbox=', 'viewBox=')
def node(s):return html.fromstring(s)
def replace(n,s):
    n.getparent().replace(n,node(s))

def photo(assets, num, first):
    load='fetchpriority="high"' if first else 'loading="lazy"'
    return f'<img class="split-img photo-{num}" src="{assets[num]}" alt="" {load} decoding="async">'

def row(assets,num,body,first=False,extra=''):
    return node(f'<section class="split" {extra}><div class="prose">{body}</div>{photo(assets,num,first)}</section>')

# Topic introductions are deliberately short. Long definitions stay with the topic.
LEADS={
'autism':(5,'You may have questions about how your child communicates, responds to their name, or handles a change in routine. An evaluation can help you understand those patterns.|Children and adults can seek an evaluation. Signs can appear in early childhood, though some people first recognize them later in life.'),
'biofeedback':(2,'A biofeedback session lets you see how your body responds to stress. At IBHG, we use heart rate variability (HRV) training to track changes in the time between heartbeats as you breathe.|You can practice these skills alongside talk therapy.'),
'child-adolescent-therapy':(2,'Changes in mood, behavior, or routines can be hard to understand. A therapist can help your child put feelings into words and find ways to cope with loss, stress, or challenges at home.'),
'conflict-resolution':(5,'You might be having the same argument with a partner, a teenager, or someone at work. Counseling gives you time to look at what starts the disagreement and practice a different response.|Your therapist helps you put your needs into words and understand what the other person is trying to say.'),
'counseling-for-anxiety':(3,'Worry can interrupt sleep, distract you at work, or make everyday decisions feel overwhelming. In therapy, you and your clinician look at what sets off your anxiety and practice ways to respond.'),
'counseling-for-new-mothers':(3,'Caring for a newborn can bring exhaustion, worry, and unexpected changes in mood. You can talk with a therapist about what has changed since giving birth and the support you need.'),
'counseling-for-trauma':(3,'After a frightening experience, reminders of what happened can affect your sleep, relationships, or daily routines. Therapy gives you space to discuss those changes at a pace you choose.'),
'dialectical-behavior-therapy':(2,'Dialectical behavior therapy (DBT) helps you notice strong emotions and practice how to respond. The work centers on four skills.'),
'disordered-eating':(4,'You may find yourself skipping meals, feeling out of control around food, or spending much of the day thinking about weight. A therapist can help you talk through these concerns without judgment.'),
'emotion-focused-therapy':(3,'When a feeling is hard to name, it can be difficult to explain what you need. Emotion-focused therapy (EFT) helps you notice these feelings and understand how they shape your choices and relationships.'),
'group-therapy':(3,'A therapist guides a conversation among people facing similar challenges. You can share experiences, learn from others, and practice new skills.|Some groups focus on a particular skill. Others offer ongoing support alongside individual therapy.'),
'lgbtqia-individual-therapy':(6,'You can talk openly about identity, relationships, or experiences with stigma. Your therapist will listen to what matters to you and help you set your own goals.|You can also ask about support during a transition, including documentation for hormone replacement therapy (HRT).'),
'life-transitions':(2,'A move, a job change, a new baby, or a loss can unsettle your routines. Therapy gives you time to sort through what has changed, what you miss, and what you want to do next.'),
'parenting-coaching':(5,'Parent coaching focuses on situations you face at home. Bring a specific challenge, like getting out the door in the morning, and work with a coach on practical responses you can try with your child.'),
'pre-marital-counseling':(5,'Before marriage, it can help to talk about how you each picture daily life together. Premarital counseling gives you time to discuss expectations, decisions, and recurring disagreements, whether you’re considering marriage, engaged, or newly married.'),
'social-anxiety-disorder-counseling':(5,'Worry about criticism, mistakes, or embarrassment can make it hard to speak up or spend time with others. If you find yourself avoiding everyday interactions, a therapist can help you explore what makes those moments difficult.'),
'therapy-for-teens':(2,'As teens become more independent, changes in school, family life, and friendships can feel difficult to discuss at home. A therapist can offer a private place to talk about stress, mood, eating concerns, or substance use.'),
'womens-issues':(3,'Work, relationships, caregiving, and changes in health can each affect how you feel. In therapy, you decide which concerns to focus on and what kind of support would help.'),
'virtual-emdr':(2,'Virtual eye movement desensitization and reprocessing (EMDR) takes place by video. Your therapist guides you through memories and beliefs connected to difficult experiences, using eye movements, sounds, or tapping.|EMDR has eight phases. The number of visits varies with your needs, experiences, and response to treatment.')
}
# Preserve inline links when shortening text, including referrals between services.
def paragraphs(copy):
    return ''.join('<p>'+escape(p)+'</p>' for p in copy.split('|'))

def restructure(page,body,assets):
    cfg=PAGES[page][2]
    old=body.xpath('./div[@class="prose copy"]')[0]
    source=old.xpath('.//div[@class="default-page-content"]')[0]
    if source[0].tag=='div':source=source[0]
    original=list(source)
    before=[a.get('href') for a in source.xpath('.//a')]
    body.remove(body[0])
    body.remove(old)
    # The schedule keeps its own heading and contact methods.
    if page=='group-therapy':
        original[3].remove(original[3][0])
    if page=='autism-evaluation-skokie':
        original[1].drop_tree()
    if page.startswith('therapy-') and page in ('therapy-chicago-il','therapy-oak-brook-il','therapy-skokie-il','therapy-northfield-il'):
        original[1].drop_tree()
    for j,(start,label,img) in enumerate(cfg):
        end=cfg[j+1][0] if j+1<len(cfg) else len(original)
        parts=original[start:end]
        head=f'<h2>{escape(label)}</h2>'
        if not j and page in LEADS:
            cut,lead=LEADS[page]
            head+=paragraphs(lead)
            parts=parts[cut:]
        elif parts and parts[0].tag in ['h2','h3','h4'] and not (page=='child-adolescent-therapy' and j==1):
            parts=parts[1:]
        out=[]
        for i,e in enumerate(parts):
            if e.getparent() is None or not text(e):continue
            if e.tag in ('h2','h3','h4'):
                e.tag='h3'
                if page=='therapy-for-depression' and text(e).startswith('Do these'):continue
                if page=='child-adolescent-therapy' and e is original[2]:continue
            if page=='child-adolescent-therapy' and e is original[4]:
                out.append('<p>Your child’s therapist may combine approaches to fit your family’s needs.</p>')
                continue
            if page=='counseling-for-trauma' and e is original[4]:
                e.text='The '
                e[0].tail=' describes four groups of symptoms.'
            if page=='therapy-for-teens' and e is original[7]:continue
            if page=='therapy-for-teens' and e is original[3]:continue
            if page=='biofeedback' and e is original[2]:
                out.append('<p>People ask about biofeedback for these concerns.</p>')
                continue
            if page=='therapy-for-self-esteem' and e is original[3]:
                out.append('<h3>Related concerns</h3>');continue
            if page=='emdr' and e is original[6]:e.text=(e.text or '').replace('EMDR had been','EMDR has been')
            if page=='grief-bereavement-counseling' and e is original[2]:continue
            if page=='autism-evaluation-skokie' and e is original[0]:continue
            if page in ('therapy-chicago-il','therapy-oak-brook-il','therapy-northfield-il','therapy-skokie-il') and e is original[0]:continue
            if e.tag=='h3' and not e.xpath('.//a') and len(text(e).split())>0:
                h=text(e)
                h={'What are The Benefits of Family Therapy?':'How family therapy can help','Tailored Treatment':'Personalized care','Get Started Today':'Scheduling an evaluation','Contact Us for Couples Counseling in Skokie':'Scheduling an appointment','Finding a DBT Therapist':'Finding a DBT therapist','Effective Forms of Therapy for Children and Adolescents':'Support for your child'}.get(h,h)
                if h.startswith(('Take the First Step','Start Your Journey','Start Your Path','Schedule Your','Get Started Today','Reach Out','Take a Confident','Build a Strong','Contact Us for','Invest in Your','Begin Your Journey','Take a Positive','Start Your','Take the Next','Schedule a Guided')):h='Appointments'
                out.append('<h3>'+escape(h.rstrip(':'))+'</h3>')
            else:
                out.append(render(e).replace('a censor placed','a sensor placed').replace('We us an autism','We use an autism').replace('We us a','We use a'))
        new=row(assets,img,head+''.join(out),j==0)
        body.insert(j,new)
    after=[a.get('href') for a in body.xpath('./section[@class="split"]//a')]
    assert set(before)<=set(after),(page,set(before)-set(after))

def telehealth(body,assets):
    body.clear()
    body.set('class','wrap content-body online-therapy')
    body.append(row(assets,71,'''<h2>Therapy from home</h2>
        <p>When getting to the office is difficult, meet with your IBHG therapist by video.</p>
        <div class="btn-wrap"><a class="button main-btn" href="/appointment-request/">Request a telehealth visit</a></div>''',True))
    body.append(row(assets,114,'''<h2>Your first video visit</h2>
        <p>Choose a private space and check your camera and microphone. You and your therapist can talk through your concerns and decide how often to meet.</p>
        <p>Many people meet weekly. You can schedule follow-ups with your therapist or combine video visits with in-person care.</p>'''))
    body.append(row(assets,25,'''<h2>Privacy and coverage</h2>
        <h3>Will my visit be recorded?</h3><p>No. Your therapist joins from a private space. IBHG does not record or save your video.</p>
        <h3>Does insurance cover telehealth?</h3><p>Coverage varies by plan. <a href="/insurances-accepted">View accepted insurance</a> or call <a href="tel:8473299210">(847) 329-9210</a> to ask about benefits.</p>'''))
    body.append(node('<p class="care-notice"><strong>Telehealth is not for emergencies.</strong> For immediate help, contact a crisis service or go to the nearest emergency department.</p>'))

DIRECTORY={
'individual':(0,214,'Individual therapy','Talk one-on-one with a therapist about what’s on your mind. Together, you can explore patterns, set goals, and practice ways to handle everyday challenges.','/individual-therapy'),
'couples-family':(1,216,'Couples counseling','Work through recurring disagreements about money, parenting, or intimacy. Your therapist helps both partners speak openly, listen, and make decisions together.','/couples-counseling'),
'family':(16,84,'Family therapy','Bring different perspectives into the same conversation. Family members practice communicating, setting boundaries, and responding to changes at home.','/family-therapy'),
'play':(15,6,'Play therapy','Children use games, art, and play to express feelings they may struggle to put into words. Parents can take part when it helps their child.','/play-therapy'),
'testing':(3,20,'Psychological and neuropsychological assessments','An evaluation can clarify concerns about learning, attention, mood, or behavior. Your clinician reviews the findings with you and recommends next steps for school, work, or treatment.','/assessments'),
'telehealth':(6,71,'Telehealth','Meet with your therapist by video from home. You can also combine video visits with in-person care.','/online-therapy'),
'group':(16,247,'Group therapy','Meet people facing similar challenges in a therapist-led group. Share experiences, learn from one another, and practice skills together.','/group-therapy'),
}
def directory(body,assets,art):
    for s in body.xpath('./section[@class="split"]'):
        key=s.get('id')
        i,num,title,copy,url=DIRECTORY[key]
        label='testing' if key=='testing' else title.lower()
        content=f'''{art(i)}<h2>{title}</h2><p>{copy}</p><div class="btn-wrap"><a href="{url}" class="content-btn" aria-label="Learn more about {label}">Learn more</a></div>'''
        body.replace(s,row(assets,num,content,key=='individual','id="'+key+'"'))

# Use sentence breaks while leaving the words, links and inline emphasis intact.
def short_paragraphs(root):
    def split(p):
        total=len(text(p).split())
        if total<=53 or p.get('class') or p.get('id') or p.xpath('.//img|.//br|.//button|.//svg'):return
        options=[]
        prior=0
        for ix,part in enumerate([p.text or '']+[a.tail or '' for a in p]):
            if ix:prior+=len(text(p[ix-1]).split())
            for m in re.finditer(r'(?<!\bDr)(?<!\bMs)(?<!\bMr)(?<!\bMrs)(?<!\bProf)(?<!\bSt)(?<!\bJr)(?<!\b[A-Z])(?<!\be\.g)(?<!\bi\.e)[.!?][”’"]?\s+(?=[“"‘A-ZÀ-Ž0-9]|$)',part):
                n=prior+len(part[:m.end()].split())
                if n>=13 and total-n>=11:options.append((abs(n-min(36,total/2)),ix,m.end(),part))
            prior+=len(part.split())
        if not options:return
        _,ix,off,part=min(options)
        second=html.Element('p')
        second.text=part[off:]
        if ix:p[ix-1].tail=part[:off].rstrip()
        else:p.text=part[:off].rstrip()
        for item in list(p)[ix:]:second.append(item)
        second.tail=p.tail
        p.tail='\n'
        p.addnext(second)
        split(p)
        split(second)
    for p in root.xpath('.//p'):
        if p.getparent().tag not in ('li','summary','a') and not p.xpath('ancestor::*[@class="post-info"]'):split(p)

def revise_rows(page,body,assets):
    rs=body.xpath('./section[@class="split"]')
    def setrow(ix,heading,markup,num=None):
        old=rs[ix]
        if num is None:num=assets.index(old.xpath('./img/@src')[0])
        new=row(assets,num,'<h2>'+heading+'</h2>'+markup,ix==0)
        assert {a.get('href') for a in old.xpath('.//a')}<={a.get('href') for a in new.xpath('.//a')},page
        body.replace(old,new)
        rs[ix]=new
    if page=='psychological-testing-therapy-in-skokie-il':
        setrow(0,'When to consider testing', '''<p>If you or a loved one is struggling with attention, learning, or changes in mood, you may be wondering what’s behind it.</p>
        <p>Our clinicians in Skokie and Oak Brook tailor each evaluation to your questions and use the results to recommend next steps.</p>''',68)
        for section,num,label in [(rs[1],159,'What is psychological testing?'),(rs[2],229,'Why choose psychological testing?')]:
            section.xpath('./img')[0].set('src',assets[num])
            section.xpath('.//h2')[0].text=label
    if page=='family-therapy':
        setrow(0,'When can family therapy help?', '''<p>Family therapy gives each person a chance to be heard. Your therapist helps you notice patterns, talk through different needs, and work together on changes at home.</p>
        <h3>Common reasons families come in</h3>'''+render(rs[0].xpath('.//ul')[0]))
        setrow(1,'What families can practice', '''<p>In sessions, family members can work on everyday problems together, listen to each other’s perspectives, and rebuild trust.</p>
        <ul><li>Set and respect boundaries</li><li>Work through disagreements with less conflict</li><li>Strengthen communication and connection</li></ul>
        <p>Families can also learn how to support someone facing substance use, disordered eating, or behavioral concerns.</p>''')
    if page=='individual-therapy':
        setrow(0,'What happens in a session?', '''<p>You meet one-on-one with a licensed <a href="/individual-therapist-chicago-il">individual therapist</a>. You might start with a change in your life, a relationship, or feelings of anxiety or depression.</p>
        <p>Together, you explore patterns in your thoughts and behavior, set goals, and practice new ways to handle challenges.</p>''',214)
        setrow(1,'Is individual therapy right for you?', '''<p>Individual sessions give you a private place to talk at your own pace. Here are some reasons people come in.</p>
        <ul><li>Understand why the same worries keep coming back</li><li>Talk to someone they trust without feeling judged</li><li>Understand how their emotions affect daily life</li><li>Decide what they want to change and where to start</li></ul>''')
        setrow(2,'Working toward your goals','''<p>Your therapist will ask about your experiences and what you want to change. An initial <a href="/psychological-testing-therapy-chicago-il">assessment</a> can help clarify your needs.</p>
        <p>You’ll choose a plan together and review what’s working as you go. <a href="/contact">Contact us</a> to discuss getting started.</p>''',65)
        body.remove(rs[3]);rs.pop()
    if page=='couples-counseling':
        setrow(0,'A conversation for both partners','''<p>Meet with a <a href="/couples-therapist-chicago-il">couples therapist</a> to talk about the parts of your relationship that feel difficult. Both partners have time to share their perspective and describe what they want to change.</p><p>Couples often come in to work on trust, communication, intimacy, or a major life change.</p>''')
        setrow(1,'What to expect','''<p>Your therapist will ask about your strengths as a couple, the challenges you face, and the goals you share. Together, you can identify recurring disagreements and the feelings behind them.</p><p>In sessions, you’ll practice listening, explaining your needs, and resolving conflict. That can mean talking through money, family expectations, parenting, or cultural differences.</p>''',90)
        setrow(3,'Rebuilding trust and connection','''<p>Therapy gives you time to understand each other’s reactions, strengthen emotional intimacy, and agree on changes you can make between sessions.</p><p>You can work on your relationship at any stage, from dating to a long-term <a href="/marriage-counseling-chicago-il">marriage</a>.</p>''')
        for ix in (5,2):body.remove(rs[ix]);rs.pop(ix)
        rs[-1].xpath('.//h2')[0].text='What brings couples to therapy?'
    if page=='assessments':
        setrow(0,'What to expect during testing','''<p>Testing explores how you think, learn, feel, and respond to everyday situations. Results can inform a diagnosis, guide care, or support requests for school or work accommodations.</p>
        <ol><li><strong>Interview.</strong> A one-hour conversation helps us understand your concerns.</li>
        <li><strong>Evaluation.</strong> Testing takes place separately and can last several hours or span multiple days.</li>
        <li><strong>Feedback.</strong> Review strengths, challenges, and recommendations with your clinician. You can also discuss sharing results with your care team.</li></ol>''')
        setrow(2,'Planning your evaluation','''<p>We evaluate people of all ages. If you’ve had testing before, please share those results with us.</p><h3>Insurance and payment</h3><p>Our team can help you check benefits and discuss payment plans for services your insurer doesn’t cover.</p><p>Call <a href="tel:8473299210">(847) 329-9210</a> and select option 1 to ask about testing or schedule a visit.</p>''')
    if page=='therapy-for-depression-skokie-il':
        setrow(0,'How depression can feel',paragraphs('You might notice changes in sleep, appetite, energy, or concentration. Everyday tasks can feel overwhelming, and activities you once enjoyed may lose their appeal.|Some people feel isolated, guilty, or hopeless. Others notice fatigue, headaches, or body aches. You can talk about any of these experiences with your therapist.'))
        setrow(1,'Planning your care',paragraphs('Your therapist will ask about your experiences and goals. Together, you might explore cognitive behavioral therapy, mindfulness, or emotion-focused therapy.|You can also work on managing stress, responding to strong emotions, and making practical changes to daily routines.'))
    if page=='therapy-for-anxiety-in-skokie-il':
        setrow(0,'Talking through your worries',paragraphs('You might be managing daily worry, panic attacks, or anxiety in social situations. Your therapist will ask what triggers these feelings and how they affect you.|Together, you can practice techniques from cognitive behavioral therapy (CBT) and mindfulness.'))
        setrow(1,'How anxiety can feel','<p>Occasional anxiety is common. When it persists, it can interfere with work, relationships, or daily tasks. You may notice changes like these.</p>'+render(rs[1].xpath('.//ul')[0])+'<p>Work pressures, relationship changes, health concerns, and past traumatic experiences can all come up in therapy.</p>')
        setrow(2,'Changes in everyday life',paragraphs('You might want to sleep more soundly, stay focused at work, or feel calmer making decisions. Therapy, relaxation techniques, and changes in daily routines can help you work toward those goals.'))
    extras={('add-adhd-counseling',0):'Understanding ADHD in children',('add-adhd-counseling',2):'Support at home and at school',('anger-management',0):'When anger affects daily life',('adhd-testing-northfield-il',0):'What testing can clarify',('autism-testing-skokie-il',0):'Getting answers about development'}
    for i,r in enumerate(rs):
        if (page,i) in extras:
            r[0].insert(0,node('<h2>'+extras[page,i]+'</h2>'))
        heads=r.xpath('.//h2|.//h3')
        for j,h in enumerate(heads):
            h.tag='h2' if j==0 else 'h3'
        if i==0:r[-1].set('fetchpriority','high')

def heading(bar,ic,title,art,where,links=''):
    bar.clear()
    bar.set('class','titlebar topic-head')
    extra='<div class="jump">'+links+'</div>' if links else ''
    all_link='<a class="all-services" href="'+where+'">'+('All services' if where=='/services' else 'All locations')+'</a>' if where else ''
    bar.append(node(f'<div class="wrap">{art(ic)}<div class="topic-label"><h1>{escape(title)}</h1>{extra}</div>{all_link}</div>'))
    if len(title)>30:bar.xpath(".//h1")[0].set("class","long-title")

def build_service(page,root,art,assets):
    bar,body=root[0],root[1]
    cfg=PAGES.get(page) or EXISTING[page]
    ic,title=cfg[:2]
    parent='/locations' if bar.xpath('.//a[@href="/locations"]') else '/services'
    jumps=''.join(render(z) for z in bar.xpath('.//div[@class="jump"]/a') if z.get('href').strip('/')!=page)
    if page in ('services','therapy'):
        directory(body,assets,art)
        if page=='services':parent=''
        jumps=jumps.replace('href="/group-therapy"', 'href="#group"' if page=='therapy' else 'href="/group-therapy"')
        if page=='services':
            jumps=jumps.replace('href="/assessments"', 'href="#testing"').replace('href="/online-therapy"','href="#telehealth"')
        jumps+='<a href="#specialties">All specialties</a>'
        body.xpath('./section[@class="specialties"]')[0].set('id','specialties')
    elif page in PAGES:restructure(page,body,assets)
    elif page=='online-therapy':telehealth(body,assets)
    else:revise_rows(page,body,assets)
    heading(bar,ic,title,art,parent,jumps)
    body.set('class',body.get('class')+' service-detail')

def condense(content,page,art,assets):
    if page=="client-forms":content=content.replace(assets[60],assets[159])
    root=html.fragment_fromstring(content,create_parent='main')
    if page in PAGES or page in EXISTING:build_service(page,root,art,assets)
    if page in ['mental-health-links','physical-health-links']:
        box=root[1].xpath('.//div[@class="default-page-content"]')[0][0]
        assert box[0].tag=='p'
        box.remove(box[0])
        heading(root[0],14,'Mental health links' if page.startswith('mental') else 'Physical health links',art,'')
    if page in ('conditions-treated','faqs'):
        pro=root[1][0]
        if pro[0].get('class')=='default-page-content':pro.remove(pro[0])
        if page=='faqs':
            pro.append(node('<details class="qa"><summary>Which languages do you offer?</summary><div class="acc-item__body"><p>Our team provides care in English, Spanish, Italian, Hindi, and Bengali.</p></div></details>'))
            pro.append(node('<details class="qa"><summary>Who handles paperwork and billing?</summary><div class="acc-item__body"><p>Our administrative team coordinates your paperwork, communications, and billing.</p></div></details>'))
        heading(root[0],5 if page=='faqs' else 0,'Frequently asked questions' if page=='faqs' else 'Conditions treated',art,'')
    if page=='contact':
        for p in root[0].xpath('.//p'):p.drop_tree()
    if page=='postdoctoral-training':
        last=root[1].xpath('.//section[@class="split"]')[-1]
        p=last.xpath('.//p')[0]
        assert '2027' in text(p) and 'positions' in text(p)
        replace(p,'''<div class="application"><p><strong>Three positions for 2027–2028.</strong> The fellowship begins September 7, 2027, after Labor Day.</p>
            <h3>How to apply</h3><p>Send your cover letter and CV to Dr. Stacey Lipson at <a href="mailto:slipson@illinoisbhg.com">slipson@illinoisbhg.com</a>.</p>
            <h3>Interviews</h3><p>Selected applicants will hear by phone or email. Interviews take place in January and February 2027 by video or in person, with in-person meetings preferred when health and safety allow.</p>
            <p>Dr. Lipson conducts the initial screening. Other training team members meet with applicants individually.</p>
            <h3>Selection</h3><p>IBHG follows APPIC’s Postdoctoral Selection Common Hold Date guidelines. If positions remain, interviews and notifications continue with rolling applications and flexible start dates.</p></div>''')
    for f in root.xpath('./article[@class="reading"]//figure[contains(@class,"post-thumbnail")]'):
        article=root[0]
        banner=html.Element('div',{'class':'story-intro'})
        copy=html.Element('div')
        for e in article.xpath('./div[@class="kicker"]|./h1|./div[@class="byline"]'):copy.append(e)
        banner.append(copy)
        banner.append(f)
        article.insert(0,banner)
    short_paragraphs(root)
    organize(root,page)
    photo_backgrounds(root,assets)
    return ''.join(render(z) for z in root)

# Use existing consultation photos with room above the subjects' heads.
# Some of the original files were close-ups of clipboards and laps only.
FRAMED_PHOTOS={
    31:139, 152:68, 157:229, 190:178, 160:159, 236:159,
    112:132, 169:139, 88:184,
}

def photo_backgrounds(root,assets):
    """Use the existing local image for the background and preserve its accessible foreground."""
    for row in root.xpath('.//section[@class="split"] | .//div[@class="story-intro"] | .//article[a[@class="thumbnail-wrap"]] | .//div[contains(@class,"questions")]/aside'):
        photos=row.xpath('./img | ./figure/img | ./a[@class="thumbnail-wrap"]/img')
        if not photos:continue
        path=photos[0].get('src')
        assert path in assets and re.fullmatch(r'/assets/images/[a-zA-Z0-9_.-]+',path),path
        index=assets.index(path)
        if row.get('class')=='split' and index in FRAMED_PHOTOS:
            index=FRAMED_PHOTOS[index]
            path=assets[index]
            photos[0].set('src',path)
            photos[0].set('class',f'split-img photo-{index}')
        row.set('data-scene',str(index))
        row.set('style',f'--landscape:url({path})')

def more(label,items):
    return node('<details class="extras"><summary>'+escape(label)+'</summary><div>'+''.join(render(item) for item in items)+'</div></details>')

def organize(root,page):
    def rewrite(i,body):
        section=root.xpath('.//section[@class="split"]')[i]
        new=node('<div class="prose">'+body+'</div>')
        assert set(section[0].xpath('.//a/@href'))<=set(new.xpath('.//a/@href')),page
        section.replace(section[0],new)
    if page=='ptsd':
        rewrite(0,'<h2>Understanding PTSD</h2><p>Post-traumatic stress disorder (PTSD) can develop after experiencing or witnessing a traumatic event. Fear, distress, or a sense of disconnection may continue long after the event is over.</p>')
        rewrite(2,'''<h2>Treatment options</h2><p>Your therapist can talk through which approach fits your experience.</p><ul>
        <li><strong>Cognitive processing therapy</strong> explores beliefs and thoughts connected to the event.</li>
        <li><a href="/emdr">EMDR</a> uses alternating sounds or movements while you work through difficult memories.</li>
        <li><a href="/cognitive-behavioral-therapy">Cognitive behavioral therapy</a> explores the connections between your thoughts, feelings, and actions.</li></ul>''')
    if page=='child-adolescent-therapy':
        rewrite(0,'''<h2>How therapy can help your child</h2><p>Changes in mood, behavior, or routines can be hard to understand. A <a href="/therapist-for-children-skokie-il">child therapist</a> can help your child put feelings into words and find ways to cope with loss, stress, or challenges at home.</p><p>We may combine approaches based on your child’s age and needs.</p>''')
        rewrite(1,'''<h2>Approaches we use</h2><ul><li><strong>Cognitive behavioral therapy (CBT)</strong> helps children see how thoughts, feelings, and behavior are connected.</li><li><strong>Acceptance and commitment therapy (ACT)</strong> helps children notice difficult feelings and choose how to respond.</li><li><strong>Family therapy</strong> gives children, parents, and other family members a place to practice communicating and solving problems together.</li></ul>''')
    if page=='therapy-for-teens':
        rewrite(1,'''<h2>Challenges teens face</h2><ul><li><strong>Loss and change.</strong> A death, divorce, move, or new school can disrupt familiar routines.</li><li><strong>Pressure.</strong> Juggling school, work, and friendships can leave little room to rest.</li><li><strong>Bullying or violence.</strong> A teen may feel isolated or have trouble feeling safe at home or school.</li></ul>''')
    if page=='adhd-testing-oak-brook-il':
        rewrite(1,'''<h2>How testing works</h2><p>We begin with a diagnostic interview. Your clinician then designs an evaluation around your concerns, background, and goals. Testing takes place on a separate day.</p><h3>Reviewing the results</h3><p>At your feedback visit, you and your therapist discuss strengths, challenges, and recommendations. You and your family can ask questions and help decide the next steps.</p><p><a href="/contact">Contact us</a> to schedule ADHD testing in Oak Brook.</p>''')
    if page=='cognitive-behavioral-therapy':
        rewrite(1,'''<h2>Skills to practice between sessions</h2><p>You and your therapist set a goal for each session. You may practice noticing a thought, checking the assumptions behind it, and trying another response.</p><h3>Techniques you might use</h3><ul><li>Journaling and challenging beliefs</li><li>Relaxation, meditation, and mindfulness</li><li>Social, physical, and thinking exercises</li></ul>''')
    if page=='autism-evaluation-skokie':
        rewrite(4,'''<h2>Support for your family</h2><p>Our team can answer questions about the evaluation and discuss how to use the recommendations at home, at school, or at work.</p><p><a href="/contact">Contact our team</a> to ask about an evaluation in Skokie.</p>''')
    if page=='individual-therapist-chicago-il':
        rewrite(2,'''<h2>What you can work on</h2><p><a href="/about">Our clinicians</a> draw on cognitive behavioral therapy, mindfulness, and solution-focused strategies. You and your therapist can choose goals that reflect your strengths, concerns, and comfort level.</p><p><a href="/contact">Contact our team</a> to plan a visit in Chicago.</p>''')
    if page=='womens-issues':
        rewrite(2,'''<h2>Finding support</h2><p>Therapy can be a place to discuss what feels challenging and consider new ways of responding. Cognitive behavioral therapy is one option for practicing coping skills.</p><p>Talk with our team about the type of support you’re looking for.</p>''')
    if page=='autism':
        rewrite(2,'''<h2>Understanding your child’s needs</h2><p>An evaluation can help you understand challenges with friendships, communication, family routines, and repetitive behaviors.</p><p>A clinician can discuss therapy, medication options, and ways to help your child practice social skills and manage anxiety.</p>''')
    if page=='therapy-for-self-esteem':
        rewrite(1,'''<h2>Patterns you might notice</h2><p>Some people feel like impostors despite their accomplishments. Others blame themselves, withdraw, or respond to criticism with anger.</p><h3>Related concerns</h3><ul><li>Anxiety, depression, or loss of enjoyment</li><li>Anger, guilt, sadness, or self-doubt</li><li>Isolation, loneliness, or codependency</li><li>Difficulty recovering from setbacks</li><li>Eating concerns or self-harm</li></ul>''')
        rewrite(2,'''<h2>Building self-esteem</h2><p>You can work with a therapist to understand where self-criticism comes from and how it affects your choices. Together, you can practice recognizing strengths and responding to setbacks with more perspective.</p>''')
    if page=='conditions-treated':
        for p in root.xpath('.//p'):
            if text(p).startswith('Cluster A -'):
                parts=re.split(r'(?=Cluster [BC] -|If you or someone)',text(p))
                assert len(parts)==4
                replace(p,'<div><ul>'+''.join('<li>'+escape(part)+'</li>' for part in parts[:3])+'</ul><p>'+escape(parts[-1])+'</p></div>')
    if page=='faqs':
        for p in root.xpath('.//p'):
            if text(p).startswith('Illinois Behavioral Health Group is a generalist'):
                replace(p,'<p>We help with depression, anxiety, phobias, relationships, life changes, behavior, anger, grief, and trauma. See the <a href="/conditions-treated">conditions we treat</a>.</p>')
            if text(p).startswith('A simple description of what therapy services'):
                replace(p,'<p>Explain that therapy is a place to talk or play with someone who can help them feel better. Let your child know they will usually meet more than once.</p>')
    if page in ('doctoral-internship-in-clinical-psychology','postdoctoral-training'):
        blocks=root.xpath('.//section[@class="split"]//div[@class="default-page-content"]')
        def tuck(b,at,label,stop=None):
            items=list(b)[at:stop]
            box=more(label,items)
            for a in items:b.remove(a)
            b.insert(at,box)
        if page=='doctoral-internship-in-clinical-psychology':
            tuck(blocks[0],4,'Accreditation contact information',6)
            brochure=blocks[0].xpath('.//a[contains(@href,".pdf")]')[0]
            last=blocks[0][-1]
            replace(last,'<p><a href="'+brochure.get('href')+'">Doctoral internship brochure (PDF)</a></p><p><strong>Application deadline</strong> December 6, 2026 at 11:59 EST.</p>')
            for z in list(blocks[0])[:4]:blocks[0].remove(z)
            blocks[0].insert(0,node('<div><h2>2027–2028 internship</h2><p>This full-time, one-year program includes 2,000 hours of training at 40 hours per week. Interns develop general clinical skills and specialize in selected treatment approaches.</p><p>IBHG is a member of the Association of Psychology Postdoctoral and Internship Centers (APPIC), number 2558.</p><p><strong>Accredited, on Contingency</strong> by the American Psychological Association Commission on Accreditation, effective June 5, 2026.</p></div>'))
            tuck(blocks[3],2,'Nine training competencies')
            tuck(blocks[4],3,'Interview and selection details')
        else:
            blocks[0].insert(0,node('<h2>Training in private practice</h2>'))
            tuck(blocks[3],3,'Eligibility for former interns')
            tuck(blocks[5][1],6,'Selection guidelines')
        tuck(blocks[1],3,'Supervision and seminars')
        for i,b in enumerate(blocks[2].xpath('./ul/li')):
            label=text(b).split(' (')[0] if i==0 else text(b[0])
            if len(label)>64:label=text(b[0])
            if len(label)>64:label='Direct service'
            blocks[2].append(more(label,[b]))
        for item in blocks[2].xpath('./ul'):item.drop_tree()
        for d in blocks[2].xpath('./details'):
            item=d[1][0]
            if len(item) and item[0].tag in ('em','strong') and text(item[0])==text(d[0]):item.remove(item[0])
            item.tag='div'
            labels={'Case Management/Documentation/Authorizations':'Case management and documentation','Licensure/Professional Development':'Licensure and professional development','Dissertation':'Dissertation time','Training Opportunities':'Training opportunities','Direct Service':'Direct service'}
            if text(d[0])=='Dissertation' and len(item)>0 and text(item[0])=='Time':item.remove(item[0])
            d[0].text=labels.get(text(d[0]),text(d[0]))
        for row in root.xpath('.//section[@class="split"]'):
            if not row.xpath('.//a|.//p|.//li|.//summary'):raise AssertionError(page)
