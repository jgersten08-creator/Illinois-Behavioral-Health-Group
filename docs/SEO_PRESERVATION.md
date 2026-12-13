# Preserving IBHG's existing SEO

Assessment prepared December 10, 2026. The production domain remains `illinoisbhg.com`; no DNS change has been made.

## Will moving away from Brighter Vision erase the SEO work?

**A hosting move can retain the site's existing SEO foundation.** Keeping the same domain, page addresses, content, internal links, and accurate metadata gives search engines continuity. Google specifically provides a process for changing hosts while keeping public URLs unchanged. Rankings are not guaranteed, and migration errors can affect visibility. [Google: changing hosting](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes)

Separate the work already embodied in the website from any ongoing service purchased from Brighter Vision. Existing pages, published articles, metadata, and working links can be preserved in the copy. Future content writing, optimization, reporting, listing management, and account administration continue only if IBHG arranges for them. We have not reviewed the current service agreement or private SEO accounts, so the exact service scope and asset transfer rights still need confirmation.

Existing external links to unchanged IBHG page URLs should continue reaching those pages after the hosting switch. Avoid combining this move with a domain change, large content rewrite, or new URL structure. Google recommends separating substantial site changes. [Google: site moves and URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

## What the current capture protects

The capture inventory reports **203 core pages**, including **57 specialty pages, 68 posts, and 48 profiles**. These are capture counts, not a claim that every URL is indexed or receives search traffic.

The project preserves original page content and public paths. The title, description, H1, and canonical comparison passed for all 254 captured pages. Results are in provenance/seo-comparison.json. Account-level and production routing checks remain necessary before launch.

Exact original blog query-string routing is planned through the bundled Node server; verify those URLs as well as ordinary page paths. Preserve the source archive canonical behavior, including `/blog`, without introducing unnecessary changes. See [ROUTING.md](ROUTING.md).

The owner-private preview is intentionally `noindex`. Its temporary address is for review. The final public website should continue using `illinoisbhg.com`. A host-only move does **not** require Google's Change of Address tool. [Google: when to use Change of Address](https://support.google.com/webmasters/answer/9370220)

## Prelaunch verification

1. **Obtain the baseline and access.** Export Search Console's leading pages and queries, clicks, impressions, and indexing information. Keep a dated baseline for comparison. Confirm IBHG has owner access to Search Console, Google Analytics, and each Google Business Profile if the vendor currently administers them. No private account data has been inspected for this project.
2. **Request the hidden migration details.** Obtain the current redirect list, Search Console verification files or tags, relevant DNS verification records, and any additional landing pages absent from the public crawl. Historical redirects cannot all be discovered by crawling today's navigation.
3. **Verify the captured SEO elements.** Run the comparison script; resolve missing pages, unexpected title/description/H1/canonical changes, broken links, and sitemap omissions. Check the top traffic pages from Search Console individually. Keep any intentionally changed URLs mapped to appropriate permanent redirects. [Google: preparing a URL migration](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
4. **Check images and documents.** Localized copies previously served from the provider's domain have new asset URLs. We cannot create redirects on `brightervisionclients.com` ourselves. Ask the provider about continuity or redirects where image/document search traffic or external links matter. Confirm transfer rights for supplied assets.
5. **Verify the launch configuration.** Preserve Search Console verification, final-domain canonicals, sitemap URLs, HTTPS, and expected response codes. Remove preview `noindex` and crawling restrictions only when the production version is ready. Confirm the host allows Googlebot access. [Google: hosting migration preparation](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes)
6. **Monitor after switching.** Check Search Console, analytics, server errors, indexing, important landing pages, and contact delivery against the baseline. Keep the previous deployment available for rollback and retire it after the switch is confirmed stable. [Google: monitoring a hosting move](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes)

The practical objective is to preserve the SEO work already present, document anything that depends on the vendor, and verify continuity before traffic moves. A visually accurate copy is one part of that process; account access, routing, indexing settings, and post-launch monitoring complete it.
