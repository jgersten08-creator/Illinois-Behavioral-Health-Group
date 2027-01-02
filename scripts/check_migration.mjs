// Verify the old route map without starting a server or contacting any site.
import {readFileSync,existsSync} from 'node:fs';
import {strict as assert} from 'node:assert';
import {createRouteMap,resolveTarget} from './serve.mjs';
import {runInNewContext} from 'node:vm';
const root=new URL('../',import.meta.url);
const read=p=>readFileSync(new URL(p,root),'utf8');
const records=JSON.parse(read('provenance/pages.json'));
const routes=createRouteMap(records);
const fallback=read('dist/assets/portable.js');
let archives=0;
assert.equal(routes.size,records.length);
const landingPages = [
  'pediatric-autism-referral-oak-brook-il',
  'anxiety-before-surgery-northfield-il',
  'caregiver-counseling-spouse-memory-loss-chicago-il',
  'adult-sibling-care-planning-northfield-il',
  'youth-sports-anxiety-oak-brook-il',
  'parent-coaching-school-drill-anxiety-northfield-il',
  'therapy-while-waiting-for-cobra-chicago-il',
  'caregiver-counseling-before-rehab-discharge-northfield-il',
  'grief-counseling-after-coworker-dies-chicago-il',
  'couples-counseling-chronic-pain-oak-brook-il',
  'adhd-testing-college-break-skokie-il',
  'counseling-adjusting-to-hearing-loss-northfield-il',
  'counseling-after-cta-harassment-chicago-il',
  'autism-testing-before-kindergarten-oak-brook-il',
  'adult-autism-testing-after-sibling-diagnosis-skokie-il',
  'counseling-after-spouse-moves-to-memory-care-northfield-il',
  'couples-counseling-before-baby-chicago-il',
  'adhd-counseling-bill-reminders-oak-brook-il',
  'child-fear-of-blood-draws-skokie-il',
  'transplant-waiting-list-counseling-northfield-il',
  'therapy-after-leaving-a-high-control-group-chicago-il',
  'fear-of-flying-therapy-oak-brook-il',
  'after-memory-screening-skokie-il',
  'counseling-after-parkinsons-diagnosis-northfield-il',
  'perimenopause-work-counseling-chicago-il',
  'couples-counseling-retirement-oak-brook-il',
  'grief-before-pet-loss-northfield-il',
  'changing-insurance-during-adhd-testing-skokie-il',
  'crime-victim-compensation-counseling-chicago-il',
  'autism-paratransit-oak-brook-il',
  'parent-declines-help-northfield-il',
  'apprenticeship-test-adhd-skokie-il',
  'counseling-after-neighborhood-shooting-chicago-il',
  'autism-high-school-transition-oak-brook-il',
  'work-and-parent-care-northfield-il',
  'homeschool-learning-evaluation-skokie-il',
  'counseling-after-home-fire-chicago-il',
  'puns-autism-evaluation-oak-brook-il',
  'parent-counseling-child-medical-visits-northfield-il',
  'school-records-from-abroad-skokie-il',
  'adhd-support-apprentices-skokie-il',
  'mealtime-conflict-parent-coaching-northfield-il',
  'school-morning-stomachaches-oak-brook-il',
  'autism-testing-two-languages-skokie-il',
  'grief-and-practical-help-northfield-il',
  'turning-18-during-adhd-testing-skokie-il',
  'parent-coaching-repeated-questions-skokie-il',
  'therapy-after-breakup-chicago-il',
  'adhd-questionnaires-pediatrician-skokie-il',
  'family-visits-after-moving-northfield-il',
  'adhd-testing-plan-year-oak-brook-il',
  'keeping-your-therapist-new-insurance-chicago-il',
  'school-pickup-child-therapy-skokie-il',
  'couples-counseling-downsizing-northfield-il',
  'grief-after-a-friend-dies-chicago-il',
  'oakton-placement-adhd-skokie-il',
  'request-autism-testing-without-calling-oak-brook-il',
  'returning-to-school-after-absence-northfield-il',
  'music-audition-anxiety-chicago-il',
  'couples-counseling-job-loss-oak-brook-il',
  'nclex-adhd-accommodations-skokie-il',
  'anxiety-after-a-scam-northfield-il',
  'counseling-after-nicu-oak-brook-il',
  'anxiety-after-eviction-notice-chicago-il',
  'anxiety-speaking-english-skokie-il',
  'out-of-state-insurance-therapy-chicago-il',
  'school-and-pediatrician-testing-questions-skokie-il',
  'counseling-during-dialysis-northfield-il',
  'sibling-support-autism-evaluation-oak-brook-il',
  'helping-a-child-after-pet-loss-chicago-il',
  'counseling-for-spouses-during-hospice-northfield-il',
  'early-intervention-transition-autism-skokie-il',
  'adhd-testing-authorization-denied-oak-brook-il',
  'parent-support-after-coming-out-chicago-il',
  'overnight-camp-anxiety-northfield-il',
  'writing-difficulties-skokie-il',
  'autism-evaluation-recreation-oak-brook-il',
  'fear-of-falling-northfield-il',
  'autism-records-college-of-dupage-oak-brook-il',
  'grandparents-raising-grandchildren-chicago-il',
  'autism-testing-job-search-oak-brook-il',
  'illinois-bar-exam-adhd-testing-skokie-il',
  'therapy-after-friendship-ends-chicago-il',
  'therapist-insurance-directory-northfield-il',
  'autism-evaluation-aac-oak-brook-il',
  'ged-accommodations-skokie-il',
  'adhd-testing-two-insurance-plans-oak-brook-il',
  'parent-moving-to-assisted-living-northfield-il',
  'pet-loss-support-skokie-il',
  'therapy-night-shift-workers-chicago-il',
  'after-child-adhd-diagnosis-oak-brook-il',
  'counseling-after-giving-up-driving-northfield-il',
  'college-anxiety-counseling-skokie-il',
  'school-routines-two-homes-chicago-il',
  'explaining-testing-results-to-children-oak-brook-il',
  'adult-child-moving-home-northfield-il',
  'adult-reading-help-skokie-il',
  'child-grief-counseling-chicago-il',
  'returning-to-work-after-cancer-oak-brook-il',
  'school-avoidance-after-bullying-northfield-il',
  'after-an-online-adhd-screening-skokie-il',
  'therapy-after-iop-chicago',
  'after-preschool-screening-oak-brook-il',
  'therapy-on-a-parents-insurance-northfield-il',
  'therapy-after-eap-chicago',
  'couples-counseling-fertility-decisions-oak-brook-il',
  'hearing-access-therapy-northfield-il',
  'math-anxiety-skokie-il',
  'therapy-for-new-dads-chicago-il',
  'therapy-after-job-loss-northfield-il',
  'driving-anxiety-after-a-crash-oak-brook-il',
  'autism-testing-work-accommodations-skokie-il',
  'out-of-network-therapy-costs-chicago',
  'act-accommodations-adhd-testing-oak-brook-il',
  'empty-nest-counseling-northfield-il',
  'spanish-english-couples-counseling-skokie-il',
  'asking-about-erp-for-ocd-chicago-il',
  'pregnancy-loss-counseling-oak-brook-il',
  'parent-coaching-northfield-il',
  'therapy-after-autism-diagnosis-skokie-il',
  'support-for-families-affected-by-drinking-chicago-il',
  'changing-testing-offices-oak-brook-il',
  'switching-to-medicare-northfield-il',
  'reading-help-skokie-il',
  'grief-counseling-chicago-il',
  'therapy-for-college-students-oak-brook-il',
  'therapy-after-retirement-northfield-il',
  'adult-adhd-counseling-skokie-il',
  'parent-coaching-chicago-il',
  'couples-counseling-oak-brook-il',
  'caregiver-counseling-northfield-il',
  'grief-counseling-skokie-il',
  'family-therapy-chicago-il',
  'therapy-for-anxiety-oak-brook-il',
  'learning-disability-testing',
  'couples-counseling-northfield-il',
  'therapy-for-depression-oak-brook-il',
  'trauma-counseling-skokie-il',
  'postpartum-counseling-chicago-il',
];
for (const slug of landingPages) {
  const page = records.find(entry => entry.source_url === 'https://illinoisbhg.com/' + slug);
  assert.equal(page?.added_in_redesign, true, slug);
  assert.equal(page.output, slug + '/index.html');
  assert.equal(resolveTarget('/' + slug, routes).relativePath, page.output);
  assert.equal(resolveTarget('/' + slug + '/', routes).relativePath, page.output);
}
// Existing review pages must keep their routes without entering the launch sitemap.
const sitemap = read('docs/launch/sitemap.xml');
for (const slug of landingPages) {
  assert.ok(sitemap.includes('<loc>https://illinoisbhg.com/' + slug + '</loc>'), slug);
}
// Keep each draft article out of the launch sitemap until editorial review.
for (const slug of ['how-to-request-a-first-therapy-appointment', 'how-to-schedule-couples-counseling', 'questions-to-ask-when-school-suggests-testing', 'what-to-text-a-grieving-friend-weeks-later', 'why-do-i-replay-conversations', 'online-therapy-without-privacy-at-home', 'how-to-write-a-testing-referral-question', 'what-to-bring-to-a-first-in-person-therapy-visit']) {
  const page = records.find(entry => entry.output === slug + '/index.html');
  assert.equal(page?.added_in_redesign, true);
  assert.equal(page.launch_hold, true);
  assert.equal(page.source_url, 'https://illinoisbhg.com/' + slug);
  assert.equal(resolveTarget('/' + slug + '/', routes).relativePath, page.output);
  assert.ok(!sitemap.includes(page.source_url));
  assert.ok(read('dist/blog/index.html').includes('href="/' + slug + '"'));
}
for (const office of ['chicago', 'northfield', 'oak-brook']) {
  const slug = 'child-and-adolescent-therapy-' + office + '-il';
  const page = records.find(entry => entry.source_url === 'https://illinoisbhg.com/' + slug);
  assert.equal(page?.added_in_redesign, true, slug);
  assert.equal(page.launch_hold, true, slug);
  assert.equal(page.output, slug + '/index.html');
  assert.equal(resolveTarget('/' + slug + '/', routes).relativePath, page.output);
  assert.ok(!sitemap.includes(page.source_url), slug);
}
for(const entry of records){
  const u=new URL(entry.source_url);
  assert.equal(u.origin,'https://illinoisbhg.com');
  assert(existsSync(new URL('dist/'+entry.output,root)));
  for(const suffix of ['',(u.search?'&':'?')+'utm_source=link-test']){
    const hit=resolveTarget(u.pathname+u.search+suffix,routes);
    assert.equal(hit.status,200);
    assert.equal(hit.relativePath,entry.output);
  }
  if(u.search){
    ++archives;
    const expected='/'+entry.output.replace(/index\.html$/,'');
    assert.equal(resolveTarget(expected,routes).status,200);
    for(const search of [u.search,'?utm_source=check&'+u.search.slice(1).split('&').reverse().join('&')]){
      let replaced;
      runInNewContext(fallback,{URLSearchParams,document:{addEventListener(){}},location:{pathname:u.pathname,search,hash:'#article',replace(path){replaced=path}}});
      assert.equal(replaced,expected+'#article');
    }
  }
}
assert.equal(archives,51);
for(const unknown of ['/blog?categories=not-a-category','/blog?page=987654','/blog?page=2&page=3']){
  assert.equal(resolveTarget(unknown,routes).status,404);
}
const originalCount=records.filter(entry=>!entry.added_in_redesign).length;
console.log('URL map passed for',originalCount,'original addresses and',records.length-originalCount,
  'new addresses, including',archives,'archive views. Browser fallback also passed for the archive views.');
