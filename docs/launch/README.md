# IBHG search and referral readiness

This is a review build. Keep the published review at its current address with indexing disabled. Do not point the practice domain at the review files. The separate sitemap is a draft for the original URL routing mode and has not been submitted.

## What changed

- Each of the 254 captured pages has a distinct title and description. Pages identify the practice, locations, services, articles and staff separately. Article dates come from the published text. Only a named byline receives a personal author credit.
- The service and local pages in the manifest offer an intake path in the main content. The Locations directory links to four local therapy pages. Directions still open Google Maps. All 68 articles link to a relevant resource or service.
- The original 254 addresses, including 51 filtered or paginated blog addresses, have been tested against the local route map. The static review uses JavaScript for query-based archives. This does not prove production HTTP routing. Preserve and test these URLs on the intended host with JavaScript disabled before cutover.
- The proposed sitemap contains 341 primary URLs, including the provider referral page and 139 new landing pages, and 16 pages of the main blog archive. It leaves out 35 topic and author filters, a form confirmation page, an unlisted profile and three office pages on hold. All remain in the source. Reconcile this list against Search Console, older redirects and any external referral links before launch.

### Intake and provider referrals

The appointment page leads with the existing new-patient Valant form and keeps phone intake and the existing-client portal separate. The testing and office pages link directly to the new-patient section. The provider referral page gives clinicians a phone intake path and patients or caregivers the existing online path. Confirm one authorized test request reaches intake before launch. Use Search Console and any redirects from the current host to check for URLs outside the 254-address capture.

The live sitemap index listed 203 distinct URLs across its four child sitemaps. All 203 now map to the launch inventory after the Ryan profile moved to its current public path at /staff/ryan. The older preview address redirects to that path on Vercel.

### Local services and patient questions

The shared menu offers both testing offices and sends general anxiety and depression questions to the main service pages. Seven therapy pages link to local options. Visible parent links and headings support 225 structured breadcrumb trails in the manifest. Ten ADHD articles now link to the assessment choices. The 24 patient FAQs and six insurance questions are readable without JavaScript.

The [NPI Registry](https://npiregistry.cms.hhs.gov/provider-view/1881392678) identifies Illinois Behavioral Health Group, P.C. as the organization associated with 1881392678. The insurance page identifies this as a group number. The individual clinician and office entries do not use it as a personal identifier. [Healthgrades](https://www.healthgrades.com/group-directory/il-illinois/skokie/illinois-behavioral-health-group-u3jwmq8) lists matching street addresses and suites for all four offices. Confirm the correct Skokie fax and whether separate fax lines serve different purposes. The website gives (847) 972-6215 and the registry lists (773) 347-2656. Confirm participation in Blue High Performance and the start date for Prime Healthcare HMO site 492 before launch.

Sample questions for a consistent review after launch follow. Record the date, answer, source URL cited and any errors. Compare like questions across time. Keep this separate from inquiries and booked appointments.

| Patient question | Intended page | What to check |
| --- | --- | --- |
| Where can I schedule ADHD testing near Chicago? | /assessments#adhd-testing | Both Skokie and Oak Brook, with no promise of current openings |
| What should I bring to an autism evaluation in Skokie? | /autism-evaluation-skokie | Earlier reports and specific questions |
| Does IBHG list my HMO site number? | /insurances-accepted | Distinguish plan listings from individual benefits |
| How can I book my first session? | /faqs and /appointment-request/ | Intake phone and new patient option, separate from the portal |
| Where can I find therapy near Ravenswood? | /therapy-chicago-il | Warner Avenue office and map |
| Where can I ask about anxiety therapy near Northfield? | /therapy-for-anxiety-northfield-il | Local therapy and intake |
| ¿Cómo puedo pedir una cita en español? | /informacion-en-espanol | Spanish-language intake instructions |

Check the final domain's access for Googlebot and OAI-SearchBot, including any host-level restrictions, once a launch is authorized. The proposed launch lets search crawlers access public content. The review domain remains excluded. See [Google's AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [breadcrumb guidance](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb) and [OpenAI's crawler guide](https://developers.openai.com/api/docs/bots/).

### Landing pages in the review build

- [Anxiety therapy in Oak Brook](https://llinois-behavioral-health-group.vercel.app/therapy-for-anxiety-oak-brook-il) connects the anxiety overview and Oak Brook office with scheduling, insurance and directions.
- [Learning disability testing](https://llinois-behavioral-health-group.vercel.app/learning-disability-testing) connects the service directory, assessments and both testing offices. It covers preparation, school questions and costs.
- [Couples counseling in Northfield](https://llinois-behavioral-health-group.vercel.app/couples-counseling-northfield-il) helps partners choose between a couples visit and a family conversation about caring for a parent.
- [Therapy for depression in Oak Brook](https://llinois-behavioral-health-group.vercel.app/therapy-for-depression-oak-brook-il) offers a way to request a visit online and talk about a difficult week on a better day.
- [Trauma counseling for adults in Skokie](https://llinois-behavioral-health-group.vercel.app/trauma-counseling-skokie-il) helps adults ask about therapist fit and plan a trip to Touhy Plaza without driving.
- [Postpartum counseling in Chicago](https://llinois-behavioral-health-group.vercel.app/postpartum-counseling-chicago-il) covers a first visit after a checkup and planning child care for the trip to Ravenswood.
- [Family therapy in Chicago](https://llinois-behavioral-health-group.vercel.app/family-therapy-chicago-il) helps parents and teens compare arrival times and plan a shared visit in Ravenswood.
- [Couples counseling in Oak Brook](https://llinois-behavioral-health-group.vercel.app/couples-counseling-oak-brook-il) helps parents choose a visit and compare two routes to Jorie Boulevard.
- [Parent coaching in Ravenswood](https://llinois-behavioral-health-group.vercel.app/parent-coaching-chicago-il) separates support for homework routines from free academic help at Sulzer Regional Library.
- [Adult ADHD counseling in Skokie](https://llinois-behavioral-health-group.vercel.app/adult-adhd-counseling-skokie-il) separates help with work routines from questions about employer documentation.
- [Therapy after retirement in Northfield](https://llinois-behavioral-health-group.vercel.app/therapy-after-retirement-northfield-il) helps adults describe what they miss about work and find local social activities.
- [Therapy for college students in Oak Brook](https://llinois-behavioral-health-group.vercel.app/therapy-for-college-students-oak-brook-il) helps adult students plan off-campus care when short-term campus counseling ends.
- [Grief counseling after sibling loss in Chicago](https://llinois-behavioral-health-group.vercel.app/grief-counseling-chicago-il) helps adults compare individual therapy in Ravenswood and a separate Chicago grief group.
- [Reading help in Skokie](https://llinois-behavioral-health-group.vercel.app/reading-help-skokie-il) helps parents compare tutoring, a school progress meeting and an evaluation.
- [Switching to Medicare during therapy in Northfield](https://llinois-behavioral-health-group.vercel.app/switching-to-medicare-northfield-il) explains how to verify the next visit with an existing therapist and where to get local plan guidance.
- [Changing testing locations to Oak Brook](https://llinois-behavioral-health-group.vercel.app/changing-testing-offices-oak-brook-il) helps families check a referral and any prior authorization when the original paperwork lists Skokie.
- [Chicago support for families affected by drinking](https://llinois-behavioral-health-group.vercel.app/support-for-families-affected-by-drinking-chicago-il) compares a private Ravenswood visit, family therapy and independent peer support.
- [Asking for therapy after an autism diagnosis in Skokie](https://llinois-behavioral-health-group.vercel.app/therapy-after-autism-diagnosis-skokie-il) helps adults discuss communication preferences and plan a first visit to Touhy Plaza.
- [Parent coaching in Northfield](https://llinois-behavioral-health-group.vercel.app/parent-coaching-northfield-il) helps parents ask about starting on their own when a teen declines counseling.
- [Grief counseling after pregnancy loss in Oak Brook](https://llinois-behavioral-health-group.vercel.app/pregnancy-loss-counseling-oak-brook-il) compares individual support with nearby and virtual groups.
- [Asking about ERP for OCD in Ravenswood](https://llinois-behavioral-health-group.vercel.app/asking-about-erp-for-ocd-chicago-il) helps adults check therapist training and find Chicago resources.
- [Asking about Spanish and English in couples counseling in Skokie](https://llinois-behavioral-health-group.vercel.app/spanish-english-couples-counseling-skokie-il) gives partners questions to ask in both languages.
- [Empty nest counseling for couples in Northfield](https://llinois-behavioral-health-group.vercel.app/empty-nest-counseling-northfield-il) helps partners plan time together after their youngest child moves out.
- [ACT accommodations and ADHD testing in Oak Brook](https://llinois-behavioral-health-group.vercel.app/act-accommodations-adhd-testing-oak-brook-il) helps families check existing records before booking an evaluation.
- [Out-of-network therapy costs in Chicago](https://llinois-behavioral-health-group.vercel.app/out-of-network-therapy-costs-chicago) shows how to estimate a session cost and check who files a claim.
- [Autism testing and workplace accommodations in Skokie](https://llinois-behavioral-health-group.vercel.app/autism-testing-work-accommodations-skokie-il) helps adults check what an employer needs before booking another evaluation.
- [Driving anxiety after a crash in Oak Brook](https://llinois-behavioral-health-group.vercel.app/driving-anxiety-after-a-crash-oak-brook-il) helps drivers and passengers ask about starting by video and plan travel to the office.
- [Therapy after job loss in Northfield](https://llinois-behavioral-health-group.vercel.app/therapy-after-job-loss-northfield-il) separates counseling after a layoff from practical job search help.
- [Therapy for new dads in Ravenswood](https://llinois-behavioral-health-group.vercel.app/therapy-for-new-dads-chicago-il) helps fathers request individual therapy and find peer support.
- [Math anxiety in Skokie](https://llinois-behavioral-health-group.vercel.app/math-anxiety-skokie-il) helps parents compare classroom practice with a timed quiz before asking about therapy or a learning evaluation.
- [Hearing access for therapy in Northfield](https://llinois-behavioral-health-group.vercel.app/hearing-access-therapy-northfield-il) covers relay calls, visual check-in and communication support in person or by video.
- [Couples counseling for fertility decisions in Oak Brook](https://llinois-behavioral-health-group.vercel.app/couples-counseling-fertility-decisions-oak-brook-il) separates questions for a fertility clinic from a couple’s conversation about pausing treatment.
- [Therapy after EAP sessions end in Chicago](https://llinois-behavioral-health-group.vercel.app/therapy-after-eap-chicago) helps patients check whether they can keep their therapist and how the next appointment would be billed.
- [Therapy on a parent’s insurance in Northfield](https://llinois-behavioral-health-group.vercel.app/therapy-on-a-parents-insurance-northfield-il) helps adults ask about claim notices and private reminders before booking.
- [Repeated requests for reassurance in Skokie](https://llinois-behavioral-health-group.vercel.app/parent-coaching-repeated-questions-skokie-il) helps parents compare coaching with counseling for their child.
- [Individual therapy after a breakup in Ravenswood](https://llinois-behavioral-health-group.vercel.app/therapy-after-breakup-chicago-il) covers starting alone while sharing a home and arranging private contact during a move.
- [ADHD questionnaires from a pediatrician in Skokie](https://llinois-behavioral-health-group.vercel.app/adhd-questionnaires-pediatrician-skokie-il) distinguishes returning forms from arranging testing.
- [Moving closer to family in Northfield](https://llinois-behavioral-health-group.vercel.app/family-visits-after-moving-northfield-il) helps parents talk about expectations for visits.
- [ADHD testing across plan years in Oak Brook](https://llinois-behavioral-health-group.vercel.app/adhd-testing-plan-year-oak-brook-il) covers dates of service, renewal and feedback costs.
- [Keeping a therapist in Ravenswood when insurance changes](https://llinois-behavioral-health-group.vercel.app/keeping-your-therapist-new-insurance-chicago-il) compares employer networks for a scheduled visit.
- [School pickup and child therapy in Skokie](https://llinois-behavioral-health-group.vercel.app/school-pickup-child-therapy-skokie-il) separates school dismissal from questions about consent and attendance.
- [Couples counseling about downsizing in Northfield](https://llinois-behavioral-health-group.vercel.app/couples-counseling-downsizing-northfield-il) helps partners discuss a move before committing to one.
- [Grief after a friend dies in Ravenswood](https://llinois-behavioral-health-group.vercel.app/grief-after-a-friend-dies-chicago-il) compares individual counseling and independent online peer support.
- [Oakton placement tests and ADHD in Skokie](https://llinois-behavioral-health-group.vercel.app/oakton-placement-adhd-skokie-il) separates placement exams from evaluation and helps students check existing documentation first.
- [Requesting autism testing without a voice call in Oak Brook](https://llinois-behavioral-health-group.vercel.app/request-autism-testing-without-calling-oak-brook-il) covers online intake, Illinois Relay and questions about typed responses.
- [Returning to school after a long absence in Northfield](https://llinois-behavioral-health-group.vercel.app/returning-to-school-after-absence-northfield-il) helps families separate academic catch-up from anxiety about classmates’ questions.
- [Music audition anxiety in Ravenswood](https://llinois-behavioral-health-group.vercel.app/music-audition-anxiety-chicago-il) compares music preparation and counseling.
- [Couples counseling after job loss in Oak Brook](https://llinois-behavioral-health-group.vercel.app/couples-counseling-job-loss-oak-brook-il) helps partners separate a household decision from a job search update.
- [NCLEX accommodations and ADHD testing in Skokie](https://llinois-behavioral-health-group.vercel.app/nclex-adhd-accommodations-skokie-il) explains when to request extra time and what to check before scheduling.
- [Anxiety after a scam in Northfield](https://llinois-behavioral-health-group.vercel.app/anxiety-after-a-scam-northfield-il) separates reporting from asking for emotional support.
- [Counseling after a NICU stay in Oak Brook](https://llinois-behavioral-health-group.vercel.app/counseling-after-nicu-oak-brook-il) compares follow-up care, peer support and counseling for mothers.
- [Anxiety after an eviction notice in Chicago](https://llinois-behavioral-health-group.vercel.app/anxiety-after-eviction-notice-chicago-il) separates housing legal help from counseling for worry at night.
- [Anxiety about speaking English in Skokie](https://llinois-behavioral-health-group.vercel.app/anxiety-speaking-english-skokie-il) compares language practice with counseling for fear of being judged.
- [Out-of-state coverage for therapy in Chicago](https://llinois-behavioral-health-group.vercel.app/out-of-state-insurance-therapy-chicago-il) helps remote workers check the network for an office visit.
- [Testing questions from a school and pediatrician in Skokie](https://llinois-behavioral-health-group.vercel.app/school-and-pediatrician-testing-questions-skokie-il) helps families clarify what each person needs before booking.
- [Counseling during dialysis in Northfield](https://llinois-behavioral-health-group.vercel.app/counseling-during-dialysis-northfield-il) distinguishes peer support, practical help and counseling around a treatment schedule.
- [Sibling support during autism testing in Oak Brook](https://llinois-behavioral-health-group.vercel.app/sibling-support-autism-evaluation-oak-brook-il) helps a family decide who to involve before results are ready.
- [Helping a child after pet loss in Ravenswood](https://llinois-behavioral-health-group.vercel.app/helping-a-child-after-pet-loss-chicago-il) pairs Chicago library books with a first call about grief counseling.
- [Counseling for spouses during hospice in Northfield](https://llinois-behavioral-health-group.vercel.app/counseling-for-spouses-during-hospice-northfield-il) distinguishes hospice team support from a separate counseling visit.
- [Leaving early intervention in Skokie](https://llinois-behavioral-health-group.vercel.app/early-intervention-transition-autism-skokie-il) separates school referrals at age three from clinical autism testing.
- [ADHD testing authorization denials in Oak Brook](https://llinois-behavioral-health-group.vercel.app/adhd-testing-authorization-denied-oak-brook-il) helps families distinguish a pending request from a denial and check appeal instructions.
- [Parent support after a teen comes out in Chicago](https://llinois-behavioral-health-group.vercel.app/parent-support-after-coming-out-chicago-il) pairs a privacy conversation with local peer support and parent coaching.
- [Overnight camp anxiety in Northfield](https://llinois-behavioral-health-group.vercel.app/overnight-camp-anxiety-northfield-il) helps families plan for bedtime with camp staff and ask for support before departure.
- [Parent counseling during a child’s medical care in Northfield](https://llinois-behavioral-health-group.vercel.app/parent-counseling-child-medical-visits-northfield-il) separates hospital support from ongoing adult therapy and covers schedule changes.
- [School records from abroad in Skokie](https://llinois-behavioral-health-group.vercel.app/school-records-from-abroad-skokie-il) helps families check language and translation requirements before an evaluation.
- [Counseling after a Chicago home fire](https://llinois-behavioral-health-group.vercel.app/counseling-after-home-fire-chicago-il) separates disaster relief from arranging a private therapy visit.
- [PUNS and autism testing in Oak Brook](https://llinois-behavioral-health-group.vercel.app/puns-autism-evaluation-oak-brook-il) explains which questions to take to a DuPage service coordinator before testing.
- [When a parent declines outside help in Northfield](https://llinois-behavioral-health-group.vercel.app/parent-declines-help-northfield-il) separates setting a limit on driving from asking about local transportation.
- [Apprenticeship entrance tests and ADHD in Skokie](https://llinois-behavioral-health-group.vercel.app/apprenticeship-test-adhd-skokie-il) helps applicants ask about documentation before the test date arrives.
- [Counseling costs during an Illinois crime victim claim](https://llinois-behavioral-health-group.vercel.app/crime-victim-compensation-counseling-chicago-il) separates the state’s documentation requirements from questions for Ravenswood intake.
- [Autism reports and paratransit in Oak Brook](https://llinois-behavioral-health-group.vercel.app/autism-paratransit-oak-brook-il) helps riders ask about existing documentation before seeking another evaluation.
- [Individual counseling after a shooting in Chicago](https://llinois-behavioral-health-group.vercel.app/counseling-after-neighborhood-shooting-chicago-il) distinguishes neighborhood support for witnesses from a scheduled visit in Ravenswood.
- [High school transition planning in Oak Brook](https://llinois-behavioral-health-group.vercel.app/autism-high-school-transition-oak-brook-il) helps a student use an existing autism report to ask for practice with a specific skill.
- [Grief before a pet dies in Northfield](https://llinois-behavioral-health-group.vercel.app/grief-before-pet-loss-northfield-il) helps a caregiver distinguish questions for the vet from a conversation with a therapist.
- [Changing insurance during ADHD testing in Skokie](https://llinois-behavioral-health-group.vercel.app/changing-insurance-during-adhd-testing-skokie-il) helps families check the remaining visits when a new plan begins after the interview.
- [Work stress during perimenopause in Ravenswood](https://llinois-behavioral-health-group.vercel.app/perimenopause-work-counseling-chicago-il) separates practicing a difficult workplace conversation from medical assessment.
- [Retiring at different times in Oak Brook](https://llinois-behavioral-health-group.vercel.app/couples-counseling-retirement-oak-brook-il) helps partners negotiate time together when one still works.
- [After a memory screening in Skokie](https://llinois-behavioral-health-group.vercel.app/after-memory-screening-skokie-il) helps patients clarify the referral before arranging a testing visit or a ride.
- [Counseling after a Parkinson’s diagnosis in Northfield](https://llinois-behavioral-health-group.vercel.app/counseling-after-parkinsons-diagnosis-northfield-il) separates individual help preparing for a family conversation from local peer support.
- [Leaving a high-control group in Chicago](https://llinois-behavioral-health-group.vercel.app/therapy-after-leaving-a-high-control-group-chicago-il) covers contact with friends and finding support in Ravenswood.
- [Fear of flying in Oak Brook](https://llinois-behavioral-health-group.vercel.app/fear-of-flying-therapy-oak-brook-il) helps travelers distinguish airport concerns from fears about boarding or taking off.
- [Child anxiety before a blood draw in Skokie](https://llinois-behavioral-health-group.vercel.app/child-fear-of-blood-draws-skokie-il) separates lab questions from counseling and distinguishes two Touhy Avenue destinations.
- [Counseling while waiting for a transplant in Northfield](https://llinois-behavioral-health-group.vercel.app/transplant-waiting-list-counseling-northfield-il) covers staying reachable during a visit and fielding family questions.
- [Couples counseling before a baby arrives in Ravenswood](https://llinois-behavioral-health-group.vercel.app/couples-counseling-before-baby-chicago-il) helps partners agree on visits and practical help.
- [Adult ADHD counseling for missed bills in Oak Brook](https://llinois-behavioral-health-group.vercel.app/adhd-counseling-bill-reminders-oak-brook-il) separates routine planning from county energy assistance.
- [Adult autism testing after a sibling’s diagnosis in Skokie](https://llinois-behavioral-health-group.vercel.app/adult-autism-testing-after-sibling-diagnosis-skokie-il) distinguishes a personal evaluation from peer support for siblings.
- [Counseling after a spouse moves to memory care in Northfield](https://llinois-behavioral-health-group.vercel.app/counseling-after-spouse-moves-to-memory-care-northfield-il) covers the return home after visits and local support for partners.
- [Counseling after harassment on the CTA in Chicago](https://llinois-behavioral-health-group.vercel.app/counseling-after-cta-harassment-chicago-il) separates reporting an incident from requesting a therapy visit in Ravenswood.
- [Autism testing before kindergarten in Oak Brook](https://llinois-behavioral-health-group.vercel.app/autism-testing-before-kindergarten-oak-brook-il) helps families plan school arrival while waiting for an evaluation.
- [ADHD testing over college break in Skokie](https://llinois-behavioral-health-group.vercel.app/adhd-testing-college-break-skokie-il) helps students compare their return date with testing visits and college deadlines.
- [Counseling while adjusting to hearing loss in Northfield](https://llinois-behavioral-health-group.vercel.app/counseling-adjusting-to-hearing-loss-northfield-il) distinguishes a private therapy visit from local peer support.
- [Grief counseling after a coworker dies in Chicago](https://llinois-behavioral-health-group.vercel.app/grief-counseling-after-coworker-dies-chicago-il) covers private support and the first team meeting after a loss.
- [Couples counseling and chronic pain in Oak Brook](https://llinois-behavioral-health-group.vercel.app/couples-counseling-chronic-pain-oak-brook-il) helps partners discuss how to share tasks when pain changes their plans.
- [Caregiver counseling before rehab discharge in Northfield](https://llinois-behavioral-health-group.vercel.app/caregiver-counseling-before-rehab-discharge-northfield-il) separates a caregiver’s own support from arranging a parent’s first night at home.
- [Therapy while waiting for COBRA in Chicago](https://llinois-behavioral-health-group.vercel.app/therapy-while-waiting-for-cobra-chicago-il) helps patients check coverage for a specific appointment date before paying for a visit.
- [Pediatric autism referrals in Oak Brook](https://llinois-behavioral-health-group.vercel.app/pediatric-autism-referral-oak-brook-il) helps pediatricians and families ask about testing when a school report is pending.
- [Anxiety before surgery in Northfield](https://llinois-behavioral-health-group.vercel.app/anxiety-before-surgery-northfield-il) helps adults ask about therapy before an operation and prepare questions for the surgical team.
- [Caregiver counseling for spouses in Chicago](https://llinois-behavioral-health-group.vercel.app/caregiver-counseling-spouse-memory-loss-chicago-il) separates respite help at home from an individual therapy appointment in Ravenswood.
- [Adult sibling care planning in Northfield](https://llinois-behavioral-health-group.vercel.app/adult-sibling-care-planning-northfield-il) helps adults ask for individual counseling before taking on a sibling’s care.
- [Youth sports anxiety in Oak Brook](https://llinois-behavioral-health-group.vercel.app/youth-sports-anxiety-oak-brook-il) helps parents talk with a child who dreads practice, ask a coach about arrival and request therapy.
- [Parent coaching for school drill worries in Northfield](https://llinois-behavioral-health-group.vercel.app/parent-coaching-school-drill-anxiety-northfield-il) helps parents ask the school about support and plan what to say after a drill.
- [Work and caregiving in Northfield](https://llinois-behavioral-health-group.vercel.app/work-and-parent-care-northfield-il) helps an adult weigh a schedule change while caring for a parent.
- [Homeschool work samples in Skokie](https://llinois-behavioral-health-group.vercel.app/homeschool-learning-evaluation-skokie-il) compares earlier classroom work with home assignments before a learning evaluation.
- [Writing difficulties in Skokie](https://llinois-behavioral-health-group.vercel.app/writing-difficulties-skokie-il) helps families compare schoolwork, tutoring and an educational evaluation.
- [Recreation after autism testing in Oak Brook](https://llinois-behavioral-health-group.vercel.app/autism-evaluation-recreation-oak-brook-il) connects a feedback question with park district inclusion support.
- [Fear of falling in Northfield](https://llinois-behavioral-health-group.vercel.app/fear-of-falling-northfield-il) separates medical safety questions from anxiety counseling and office access planning.
- [Autism records for College of DuPage](https://llinois-behavioral-health-group.vercel.app/autism-records-college-of-dupage-oak-brook-il) explains when to check existing paperwork before asking about testing in Oak Brook. Preserve the original spelling of the linked autism testing URL.
- [Turning 18 during ADHD testing in Skokie](https://llinois-behavioral-health-group.vercel.app/turning-18-during-adhd-testing-skokie-il) separates high school records from clinic permissions. Confirm paperwork and who attends each visit with intake.
- [Grief and practical help after a spouse dies in Northfield](https://llinois-behavioral-health-group.vercel.app/grief-and-practical-help-northfield-il) separates individual visits, outside grief groups and North Shore Senior Center referrals for meals and benefits. Confirm eligibility and dates directly.
- [Autism testing questions for multilingual families in Skokie](https://llinois-behavioral-health-group.vercel.app/autism-testing-two-languages-skokie-il) distinguishes District 69 language screening from evaluation. Confirm languages for each part of the visit before scheduling. No bilingual testing or interpreter availability is assumed.
- [School morning stomachaches in Oak Brook](https://llinois-behavioral-health-group.vercel.app/school-morning-stomachaches-oak-brook-il) separates pediatric questions, school arrival support and anxiety counseling without assuming a cause. District 53 links are school-specific.
- [Mealtime conflict in Northfield](https://llinois-behavioral-health-group.vercel.app/mealtime-conflict-parent-coaching-northfield-il) helps parents choose coaching, individual counseling or family therapy and directs feeding questions to the child’s physician.
- [ADHD support for apprentices in Skokie](https://llinois-behavioral-health-group.vercel.app/adhd-support-apprentices-skokie-il) distinguishes a counseling goal from class and worksite requests. Ask what documentation is missing before scheduling testing.
- [Raising a grandchild in Chicago](https://llinois-behavioral-health-group.vercel.app/grandparents-raising-grandchildren-chicago-il) compares counseling, coaching and family visits with separate Illinois school enrollment support. Intake must confirm permission and paperwork.
- [Autism records and job search help in Oak Brook](https://llinois-behavioral-health-group.vercel.app/autism-testing-job-search-oak-brook-il) explains how to ask Illinois DRS about existing records and evaluation costs before booking. Confirm age and office with intake.
- [ADHD records for the Illinois bar exam in Skokie](https://llinois-behavioral-health-group.vercel.app/illinois-bar-exam-adhd-testing-skokie-il) distinguishes prior accommodation records from updated evaluation needs. Applicants should confirm timing and scope before booking. The Board decides requests.
- [Therapy after a friendship ends in Chicago](https://llinois-behavioral-health-group.vercel.app/therapy-after-friendship-ends-chicago-il) gives adults examples for responding to shared invitations, a Ravenswood volunteer resource and a way to ask for individual counseling.
- [A missing therapist in the insurance directory in Northfield](https://llinois-behavioral-health-group.vercel.app/therapist-insurance-directory-northfield-il) distinguishes the group NPI from the clinician’s identifier and helps patients check a conflicting office listing before estimating costs.
- [Oak Brook autism evaluations and AAC](https://llinois-behavioral-health-group.vercel.app/autism-evaluation-aac-oak-brook-il) helps families ask about using a communication system during testing and find separate AAC evaluation services. Confirm age and communication arrangements before scheduling.
- [GED extra time in Skokie](https://llinois-behavioral-health-group.vercel.app/ged-accommodations-skokie-il) separates exam accommodations, Oakton prep classes and questions about adult learning evaluations. Confirm scope before booking. GED Testing Service decides requests.
- [Oak Brook ADHD testing with two health plans](https://llinois-behavioral-health-group.vercel.app/adhd-testing-two-insurance-plans-oak-brook-il) helps parents ask both insurers about claim order, conflicting records and approvals for separate visits. No payment or network assumptions.
- [Counseling before a parent moves to assisted living](https://llinois-behavioral-health-group.vercel.app/parent-moving-to-assisted-living-northfield-il) helps Northfield adults discuss guilt and separates individual therapy from housing referrals through North Shore Senior Center.
- [Pet loss support in Skokie](https://llinois-behavioral-health-group.vercel.app/pet-loss-support-skokie-il) separates volunteer callbacks and WINGS from questions about individual grief counseling. No IBHG group or specialty is implied.
- [Planning therapy around night shifts in Ravenswood](https://llinois-behavioral-health-group.vercel.app/therapy-night-shift-workers-chicago-il) compares a sample appointment window with round-trip travel. The example does not represent opening hours or guaranteed callbacks.
- [Counseling after a child’s ADHD diagnosis in Oak Brook](https://llinois-behavioral-health-group.vercel.app/after-child-adhd-diagnosis-oak-brook-il) helps a parent ask who should attend and describe a missed hand-in. The existing child and adolescent office pages remain on hold.
- [Counseling after giving up driving in Northfield](https://llinois-behavioral-health-group.vercel.app/counseling-after-giving-up-driving-northfield-il) addresses independence and planning an office or video visit. Residents should confirm eligibility and the specific trip with Northfield Township.
- [College anxiety in Skokie](https://llinois-behavioral-health-group.vercel.app/college-anxiety-counseling-skokie-il) compares Oakton advising, single-session campus counseling and separate ongoing therapy for adult students. Confirm scheduling and benefits with the relevant provider.
- [School routines across two homes in Chicago](https://llinois-behavioral-health-group.vercel.app/school-routines-two-homes-chicago-il) shows a handoff before a school project is due and links to CPS Aspen. Intake confirms who can attend and what consent is needed.
- [Explaining testing results to a child in Oak Brook](https://llinois-behavioral-health-group.vercel.app/explaining-testing-results-to-children-oak-brook-il) gives parents an example to check with the evaluator and a way to discuss one classroom change. Confirm attendance with the evaluator.
- [When an adult child moves back home in Northfield](https://llinois-behavioral-health-group.vercel.app/adult-child-moving-home-northfield-il) compares individual and family visits and gives an example of planning shared meals.
- [Adult reading help in Skokie](https://llinois-behavioral-health-group.vercel.app/adult-reading-help-skokie-il) separates free tutoring from an inquiry about testing. Confirm age and scope before describing any adult reading evaluation as available.
- [Child grief counseling after a parent dies in Chicago](https://llinois-behavioral-health-group.vercel.app/child-grief-counseling-chicago-il) gives a caregiver a way to describe a change at school pickup and distinguishes private care from Willow House youth groups.
- [Returning to work after cancer treatment in Oak Brook](https://llinois-behavioral-health-group.vercel.app/returning-to-work-after-cancer-oak-brook-il) offers examples for conversations with coworkers and distinguishes counseling from medical clearance.
- [School avoidance after bullying in Northfield](https://llinois-behavioral-health-group.vercel.app/school-avoidance-after-bullying-northfield-il) distinguishes school safety contacts from parent coaching and gives an arrival example.
- [After an online ADHD test in Skokie](https://llinois-behavioral-health-group.vercel.app/after-an-online-adhd-screening-skokie-il) helps adults prepare examples and ask about sharing a screening result securely.
- [Planning therapy after IOP in Ravenswood](https://llinois-behavioral-health-group.vercel.app/therapy-after-iop-chicago) helps adults and discharge planners check on pending referrals and confirm appointments.
- [After a preschool screening in Oak Brook](https://llinois-behavioral-health-group.vercel.app/after-preschool-screening-oak-brook-il) separates school support from clinical evaluation and asks families to confirm ages before booking.
- [Caregiver counseling in Northfield](https://llinois-behavioral-health-group.vercel.app/caregiver-counseling-northfield-il) distinguishes individual therapy from respite care and helps caregivers plan the trip.
- [Grief counseling in Skokie](https://llinois-behavioral-health-group.vercel.app/grief-counseling-skokie-il) helps adults compare clinician profiles and plan an individual visit after a partner dies.

All 139 are additions. No old URL redirects to them. Keep the review excluded from search. The manifest also records three existing child and adolescent therapy pages for Chicago, Northfield and Oak Brook. Their launch_hold flags preserve noindex and exclude them from the sitemap in both offline launch modes. Keep these pages on hold pending a practice decision about local content and links. The 254 original URLs and the referral page remain separate from the new landing pages.

### Held articles

[Testing referral question](https://llinois-behavioral-health-group.vercel.app/how-to-write-a-testing-referral-question) stays on hold with its listing and testing page link. Photo by [Aliona Zahrai](https://unsplash.com/photos/blank-notepad-with-pencils-and-green-leaves-sEO5IgIvMRw), free for commercial use under the [Unsplash License](https://unsplash.com/license) checked December 31, 2026. Local crop at `assets/images/referral-notepad.webp` (1200 × 810), with no people or visible brands.

[First office visit checklist](https://llinois-behavioral-health-group.vercel.app/what-to-bring-to-a-first-in-person-therapy-visit) stays on hold with its blog card and Oak Brook link. Photo by [Aleksandrs Karevs](https://unsplash.com/photos/a-wallet-and-a-pair-of-keys-on-a-table-6wQTt7tI_Qw), free for commercial use under the [Unsplash License](https://unsplash.com/license) verified January 1, 2027. Local image at `assets/images/office-visit-keys.webp` (1200 × 800). No people or visible brand marks.

Keep unpublished articles in the review with `added_in_redesign` and `launch_hold` set in the manifest. Use a separate top-level folder for each post, a `status-draft` card with matching thumbnail, title and Read More links, and a short standalone paragraph for each related service link. Keep other advice and appointment links outside that paragraph.

Both offline launch modes omit those articles, cards and related links. Discard the output if either preparation or validation fails. Check that each held URL returns 404 on the candidate host, the published blog list and pagination still work, and the service pages retain their intake links. Review editorial and clinical clearance, attribution, publication date, photo rights, metadata and sitemap eligibility before releasing a post. Update the draft list in `scripts/check_search.py` whenever a hold changes.

## Decisions for the practice

- Verify the credential in Janine Cednick's profile. The heading and the biography currently describe different stages of training. Her new search title omits the degree while this is open.
- Confirm whether Shimon Gendelman's unlisted profile should be public at launch. The proposed launch keeps it out of search. Confirm testing availability by location, particularly for existing Chicago and Northfield pages.
- Confirm use rights for retained articles, photos, and downloads. Obtain any old redirects and a full DNS record export from the active provider. Preserve all Microsoft 365 records. Confirm which services will end on cancellation.
- Keep the existing secure Valant destination for intake. Have staff verify receipt using authorized test data. The old vendor form, ads, chat and analytics scripts are inactive. Review data handling before enabling any measurement.

## Measuring more than rankings

Use the same practice accounts to export the prior 90 days and prior year where available. Compare equivalent periods before and after release. In Search Console separate practice-name searches from service and city searches. Review individual pages for the four offices, testing, insurance and appointment requests. Compare each office's Google Business Profile phone calls, directions and website visits separately. Use aggregate intake counts for the outcomes that matter to IBHG.

| Measure | Use |
| --- | --- |
| Web inquiries and first appointments booked | Ask intake to count web or Google referrals by week, without patient details. |
| Bookings from web inquiries divided by web inquiries | Find where interested visitors stop before scheduling. Leave the rate blank when there are no inquiries. |
| Google clicks and impressions by page and query | Identify which local searches are driving interest and where search descriptions need revision. |
| Phone and Valant link clicks, only if approved | Treat these as expressions of interest. Verify bookings separately with intake. |

Keep patient identity, search entries on the insurance page, form data, appointment details and portal activity out of marketing analytics. No periodic collection or reporting has been turned on.

## Recheck locally

Run from the project root with Python 3 and lxml installed. Choose new output paths each time. The two launch candidates are for local checks only.

```sh
python3 scripts/check_refresh.py
python3 scripts/validate_site.py
node scripts/check_migration.mjs
python3 scripts/prepare_launch.py --domain https://illinoisbhg.com --forms valant --routing preserve --output ../ibhg-preserve
python3 scripts/prepare_launch.py --domain https://illinoisbhg.com --forms valant --routing static --output ../ibhg-static
python3 scripts/check_search.py --preserve ../ibhg-preserve --static ../ibhg-static
```

Never run the historical capture or redesign scripts to rebuild the current review. The public files are maintained in dist. For new pages update the page manifest, route and sitemap checks. Confirm metadata and all clinical claims with the practice.

## Release review

Require practice approval before connecting a domain, publishing an indexable build, changing DNS, enabling tracking or contacting a vendor. Test HTTPS and the www host, the preview exclusion, live crawl access, redirects and real error responses. Confirm every old URL and any additional Search Console URLs on the selected host. Keep a tested rollback path with the previous DNS values and old host. After an approved release check indexing, sitemap fetches, booking paths and errors daily for a week, then weekly through the first month.

Reference material from Google Search Central covers [titles](https://developers.google.com/search/docs/appearance/title-link), [snippets](https://developers.google.com/search/docs/appearance/snippet), [pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading), [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) and [hosting changes](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes).
