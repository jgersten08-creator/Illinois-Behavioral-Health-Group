/* Static-preview fallback for existing blog query URLs. Production routing preserves them. */
(() => {
  if (location.pathname.replace(/\/$/, '') !== '/blog' || !location.search) return;
  const incoming = new URLSearchParams(location.search);
  if (!['page', 'categories', 'authors'].some(key => incoming.has(key))) return;
  const normalized = new URLSearchParams();
  for (const key of ['authors', 'categories']) if (incoming.get(key)) normalized.set(key, incoming.get(key));
  const page = Number(incoming.get('page') || '1');
  if (!Number.isInteger(page) || page < 1) return;
  if (page > 1) normalized.set('page', String(page));
  const routes = {"":"/blog","page=2":"/blog/page/2","page=3":"/blog/page/3","page=4":"/blog/page/4","page=5":"/blog/page/5","page=6":"/blog/page/6","page=7":"/blog/page/7","page=8":"/blog/page/8","page=9":"/blog/page/9","page=10":"/blog/page/10","page=11":"/blog/page/11","page=12":"/blog/page/12","page=13":"/blog/page/13","page=14":"/blog/page/14","page=15":"/blog/page/15","page=16":"/blog/page/16","page=17":"/blog/page/17","categories=anxiety":"/blog/category/anxiety","categories=chronic-illness":"/blog/category/chronic-illness","categories=couples":"/blog/category/couples","categories=couples%2Fmarriage":"/blog/category/couples--marriage","categories=depression":"/blog/category/depression","categories=exercise":"/blog/category/exercise","categories=family-therapy":"/blog/category/family-therapy","categories=forgiveness":"/blog/category/forgiveness","categories=general":"/blog/category/general","categories=gratitude":"/blog/category/gratitude","categories=habits":"/blog/category/habits","categories=healthy-lifestyle":"/blog/category/healthy-lifestyle","categories=infidelity":"/blog/category/infidelity","categories=mental-health":"/blog/category/mental-health","categories=mindfulness":"/blog/category/mindfulness","categories=panic-attacks":"/blog/category/panic-attacks","categories=panic-disorder":"/blog/category/panic-disorder","categories=physical-health":"/blog/category/physical-health","categories=relationships":"/blog/category/relationships","categories=resilience":"/blog/category/resilience","categories=sexual-health":"/blog/category/sexual-health","categories=short-attention-span":"/blog/category/short-attention-span","categories=sleep-issues":"/blog/category/sleep-issues","categories=social-media":"/blog/category/social-media","categories=stress":"/blog/category/stress","categories=telehealth":"/blog/category/telehealth","categories=therapy-animals":"/blog/category/therapy-animals","categories=uncategorized":"/blog/category/uncategorized","categories=womens-issues":"/blog/category/womens-issues","categories=uncategorized&page=2":"/blog/category/uncategorized/page/2","categories=uncategorized&page=3":"/blog/category/uncategorized/page/3","categories=uncategorized&page=4":"/blog/category/uncategorized/page/4","categories=uncategorized&page=5":"/blog/category/uncategorized/page/5","categories=uncategorized&page=6":"/blog/category/uncategorized/page/6","authors=stacey-lipson":"/blog/author/stacey-lipson"};
  const target = routes[normalized.toString()];
  if (target) location.replace(target + '/' + location.hash);
})();
// Defense in depth: copied preview forms never transmit to production.
document.addEventListener('submit', function (event) {
  if (event.target.matches('[data-portable-form]')) event.preventDefault();
}, true);
