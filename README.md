# Illinois Behavioral Health Group website review

Current search metadata, local office and intake updates are in dist. Review [the launch notes and draft sitemap](docs/launch/README.md) before any domain change. The approval site remains excluded from indexing. Run scripts/check_search.py and node scripts/check_migration.mjs alongside the existing checks.

The latest redesign is in dist, with common navigation and presentation in dist/assets/ibhg. The review URL is public and excluded from indexing by request. Opening a page serves local assets. The homepage and locations directory use an illustrated regional map with selectable office markers. Directions opens Google Maps with the street address. Request an Appointment opens /appointment-request/ for a call or a new patient request through Valant. The existing client login remains separate. Both legacy form samples are retained only in the earlier source history. Insurance filtering runs only in the browser.

The original HTML is preserved in commit fad295810cab1176406c930d89def58ceae8e161. The one-time transformation is documented in scripts/refresh.py. Future content updates should edit the current dist pages directly. Do not regenerate from the original snapshot over newer edits. For a profile, use an existing /staff/ page as the template, update all metadata and displayed details, add the photo locally, and insert the new entry into the correct category in /about/ or /administrators/. Preserve the separate Chief Clinical Officer section. Run scripts/validate_site.py after changes.

The notes below describe the historical capture, including the earlier access state and legacy scripts. Some descriptions no longer apply to this public review. The capture scripts are unnecessary for edits. The original deployment guide and SEO comparisons predate the redesign and should be reviewed before use. No changes have been made to the primary domain.

# Illinois Behavioral Health Group — portable website replica

This project is a faithful capture of the public website at https://illinoisbhg.com, prepared for Jeffrey Gersten in December 2026. It preserves the existing design, page content, photographs, typography, navigation, clinician biographies, articles and document downloads. The files can be hosted independently.

## Start here

- `dist/` is the complete static website. It has no application server, database, package installation or build step.
- To review it locally, run `python -m http.server 8000 --directory dist` from this folder and open `http://localhost:8000`. Opening `index.html` by double-clicking is not supported because links are rooted at the web server.
- To edit content, edit the appropriate HTML file in `dist/`. For example, the homepage is `dist/index.html`; the clinicians page is `dist/about/index.html`.
- Images, CSS, JavaScript, fonts and downloadable documents are stored in `dist/assets/`.
- `provenance/pages.json` lists captured pages, and `provenance/asset-manifest.json` maps each original asset to its local file and records checksums.
- `docs/MIGRATION.md` explains what is needed to replace the existing public website. `docs/INTEGRATIONS.md` records the external services and intentional preview changes.

## Review status

The deployed review copy is private. The source files also contain `noindex` directives and a crawler-blocking `robots.txt` to prevent an unfinished duplicate from entering search results. **Do not simply upload the review folder as the replacement public site.** Follow the migration guide and use the production preparation command below after selecting the form approach.

The two copied contact/request forms display an explicit preview notice, with all inputs and submit buttons disabled. They do not store or send information. The existing Valant appointment request and client portal links remain external and functional as links. The original Google Analytics, advertising and chatbot scripts are documented but disabled in this copy.

## Preparing independent hosting

After review, the provided preparation script can create a separate launch folder using the existing secure Valant request as the contact method:

```bash
python scripts/prepare_launch.py --domain https://illinoisbhg.com --forms valant
```

This writes `publish/`, removes preview indexing restrictions, changes the two disabled forms into a clear appointment request/contact panel, and creates production sitemap/robots files. It does not publish, change DNS, submit forms, restore analytics, or purchase hosting. It will refuse to overwrite an existing output folder.

For the closest URL match, the default launch preparation keeps the original query-based blog URLs. Serve `publish/` using the included dependency-free Node server or equivalent host routing:

```bash
node scripts/serve.mjs --directory publish --port 8000
```

See `docs/ROUTING.md` for hosting setup. The production host supplies HTTPS and the domain connection. For an ordinary static-only host, add `--routing static` to the preparation command; this uses equivalent archive paths and browser redirects for old blog query links, and deserves a separate SEO review. Root-relative links assume the site is hosted at a domain's root, not under an extra subfolder. Review and test on the chosen host before changing DNS.

If you want to retain the original contact form fields instead of using Valant, a real form backend and appropriate terms must be configured first; the preparation script deliberately does not invent one.

## What this project does not include

It is a portable public frontend, not a copy of the provider's CMS. The old content editor, database, logins, message history, private patient data, vendor accounts, email hosting and domain registration are not included. A visual editing dashboard would be a separate CMS setup. Your existing patient portal remains with Valant.

The package preserves the original provider's footer credit and third-party license notices. Confirm the transferable rights to provider-supplied theme assets, stock photography and paid icon fonts before using this copy as the public replacement. The capture itself cannot establish those contractual rights.

## Reproducibility

The development capture scripts are included for reference. `scripts/capture_site.py` needs Python and `beautifulsoup4`, plus the source inventory/cache used during the capture; it is not needed to run or edit the delivered site. `scripts/validate_site.py` checks the delivered static files without fetching the live website.

The `.openai/` directory is private-preview deployment metadata. It is not needed by independent hosting and should not be uploaded as website content.
