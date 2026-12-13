# IBHG website migration handoff

Source site: <https://illinoisbhg.com/>  
Public-site inspection: December 10, 2026

## Purpose and current state

This project provides a portable copy of the publicly accessible IBHG website, with the existing page structure, content, navigation, and locally captured presentation assets. It is intended for visual review and preparation for hosting in an account controlled by IBHG.

The review deployment is private and marked `noindex`. Production analytics and chat integrations are disabled. Contact forms retain their appearance, with submission disabled and an explicit notice; the existing Valant appointment route remains available. No production domain or DNS records have been changed. Complete the launch steps below before treating the copy as a production replacement.

## What the copy contains

- Captured public pages and their original URL paths, including staff profiles and published content within the capture inventory.
- Local copies of captured images, styling, scripts, fonts, and downloadable documents.
- Existing external links, including Valant, social profiles, and Google Maps.
- Public page metadata and the information needed to preserve URLs, canonical references, and sitemap coverage.

Use the project's capture and validation reports to confirm exact coverage and any remaining exceptions. A public crawl can only capture material that is accessible and discovered; it cannot establish that every page in the original administrative system has been exported.

## What still needs an owner or administrator

The original CMS is not cloned. This project does not contain its editor, user accounts, database, unpublished material, historical form submissions, or private server settings. Public responses identify Brighter Vision assets and an Express-backed service; WordPress-style asset paths alone do not establish that a standard WordPress database export is available.

The domain registration, DNS, email service, Valant account, analytics accounts, and chat subscriptions remain separate services. Their credentials and administrative access must remain with IBHG. See [INTEGRATIONS.md](INTEGRATIONS.md) for the observed public configuration.

Choose how staff will make routine changes before launch. Options include maintaining the static files through a developer or adding an owner-controlled CMS and adapting the captured design to it. Obtain an original CMS/source export from the current provider if preserving its editing workflow or private content is required.

## Launch checklist

1. **Review the copy and choose the editing workflow.** Check the home page, clinician profiles, services, locations, careers, blog, privacy page, and mobile navigation. Confirm the process for adding clinicians, updating bios, and publishing posts.
2. **Confirm transferable assets.** Ask the current provider which theme, photographs, fonts, icons, and other supplied assets may be used on another host. Public availability does not reveal the applicable contract or license. Retain relevant license notices and replace any asset whose transfer rights cannot be confirmed.
3. **Choose a hosting account controlled by IBHG.** Record who owns billing, administrator access, backups, and deployment access. Follow the project's README for packaging and serving the site output.
4. **Finish the contact workflow.** Choose the existing Valant appointment route, a rebuilt form backend, or an approved replacement service. Update any Brighter Vision-specific form wording. Restore only the analytics and chat services IBHG intends to keep.
5. **Preserve search and navigation behavior.** Keep existing page paths, redirect any intentional changes, and retain canonicals for the final `illinoisbhg.com` domain. Validate the sitemap, downloadable documents, image references, internal links, and an appropriate 404 response.
6. **Preserve the current site and DNS configuration.** Save the existing site/export and DNS records as a rollback reference. Identify the website records separately from email records. Preserve email MX and TXT records, including SPF, DKIM, and DMARC, during the website move.
7. **Test the production configuration before switching traffic.** Check representative pages and all important downloads on desktop and mobile, plus Valant links, maps, HTTPS, and intended redirects. With explicit approval, submit a real test through the chosen form service and confirm receipt at the intended destination. A success screen alone is insufficient verification.
8. **Remove preview restrictions when the site is ready for public launch.** Remove `noindex` from page metadata and response headers, update `robots.txt` as needed, and verify the final canonical domain and sitemap URLs. Keep unfinished staging deployments private and unindexed.
9. **Switch website DNS and monitor.** Make the DNS change only after the reviewed deployment and integrations are ready. Confirm both the apex and `www` behavior, monitor errors and contact delivery, verify email still works, and retain a practical rollback path until the new deployment is stable.

## Completion criteria

The migration is complete when IBHG controls the hosting and editing process; required assets can be used there; page URLs, documents, and integrations work; real approved form delivery has been verified where applicable; indexing settings match the public launch; and the final domain serves the reviewed site without disrupting email.

## Static hosting configuration

After review, run the production preparation command in the README. Upload the contents of its new `publish/` folder to the document root of the chosen host. Do not upload the repository's `.git`, `.openai`, documentation, or capture scripts as publicly served files.

The included `.htaccess` supports Apache's extensionless page URLs when `mod_rewrite` and the required directory overrides are available. A comparable Nginx location is:

```nginx
root /var/www/illinoisbhg;
index index.html;

location / {
    try_files $uri/index.html $uri =404;
}
```

This is a routing example; the host still configures the final domain and TLS certificate. Static hosting platforms may serve `page/index.html` automatically, sometimes redirecting `/page` to `/page/`. Check that behavior and canonical URLs before launch. Existing `/blog?page=2` and category query links are supported by a local compatibility script that sends visitors to the equivalent captured archive.

The project contains no backend and no server secrets. It can be served from an ordinary static host, Apache, or Nginx. Choosing a CMS adds an editing system and requires its own setup; hosting these files alone does not create one.
