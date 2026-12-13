# Preserve the existing public URLs

The included server serves the captured website at its original page addresses. Its URL map comes from `provenance/pages.json`, which records each source URL and the matching HTML file. It does not depend on the previous CMS or contact the old host to display a page.

For a public migration, use the **preserve** routing mode in the launch preparation script and run this server, or have the chosen host implement the same URL map. That combination retains addresses such as:

| Existing public URL | Local file served with HTTP 200 |
| --- | --- |
| `/about` | `about/index.html` |
| `/blog?page=2` | `blog/page/2/index.html` |
| `/blog?categories=depression` | `blog/category/depression/index.html` |
| `/blog?categories=uncategorized&page=2` | `blog/category/uncategorized/page/2/index.html` |
| `/blog?authors=stacey-lipson` | `blog/author/stacey-lipson/index.html` |

The server preserves the requested address in the browser. It does not add a trailing slash or redirect blog queries to different paths. It normalizes blog query parameters in the order `authors`, `categories`, `page` and treats `page=1` as the first page. Repeated parameters with conflicting values are rejected; tracking parameters do not change the selected page. Staff profiles, existing spelling quirks, trailing hyphens, and nested article paths come directly from the manifest.

## Run locally

From the project folder:

```sh
node scripts/serve.mjs
```

The defaults are the project's `dist` folder, `127.0.0.1`, and port `8000`. Open `http://127.0.0.1:8000` in a browser. The script uses only Node.js built-in modules; it needs no package installation.

For an independently prepared publication directory:

```sh
node scripts/serve.mjs --directory /srv/ibhg/published --manifest /srv/ibhg/provenance/pages.json --port 8000
```

Use the actual path produced by the launch preparation step. `--directory` accepts an absolute path or a path relative to the current working directory. If `--manifest` is omitted, the server looks for `provenance/pages.json` beside the selected publication folder: for `/srv/ibhg/published`, it reads `/srv/ibhg/provenance/pages.json`.

To listen on another address, add `--host`. Keep the default loopback address when an HTTPS reverse proxy runs on the same machine. A container platform that requires listening on all container interfaces can use `--host 0.0.0.0`.

## Example for an account you control

A Node-capable host or your own server can run this command as its managed application process:

```sh
node /srv/ibhg/scripts/serve.mjs --directory /srv/ibhg/published --manifest /srv/ibhg/provenance/pages.json --host 127.0.0.1 --port 8000
```

Configure the host's HTTPS reverse proxy to forward website requests to `http://127.0.0.1:8000`. Pass the original path **and query string** unchanged. Let that host provision and renew the site's TLS certificate. The Node server itself deliberately serves plain HTTP behind that proxy.

The launch package must include the selected publication folder, `scripts/serve.mjs`, and `provenance/pages.json`. The process manager should restart the application after a server restart and replace the publication files and manifest together when deploying an update. Restart the Node process after changing the manifest because the URL map is loaded at startup.

This is a deployment example, not a change to any hosting account, domain, DNS record, or existing website.

## Static preview versus the public launch

The simple static preview uses materialized archive paths, such as `/blog/page/2/`, because a basic static file host cannot choose different HTML files solely from a query string. Its compatibility script can send an old blog query link to the equivalent archive path. This is useful for reviewing the complete capture.

For the public launch, preserve mode restores the original internal archive links and removes that preview redirect. The server then returns the correct archived HTML directly for each original query URL. The HTML should retain the original canonical URLs, titles, descriptions, and other metadata prepared by the main launch workflow.

Keeping addresses and metadata is one part of retaining search visibility. Before cutover, verify the production publication's indexing settings and sitemap, review any truly changed URLs for explicit permanent redirects, and check representative old URLs against the new server. An unchanged URL should return its corresponding page with HTTP 200. A URL that never existed should return HTTP 404.

## What the server handles

- Original page routes and blog queries from the page manifest.
- Actual static assets and directory index files inside the selected publication folder.
- Correct content types for HTML, CSS, JavaScript, images, fonts, PDFs, and Excel documents.
- `GET` and `HEAD` requests; other HTTP methods receive `405 Method Not Allowed`.
- Real `404 Not Found` responses for missing files and unknown blog authors, categories, or page numbers. If `404.html` exists in the publication folder, it is displayed with HTTP 404; otherwise the server returns a short text response. There is no fallback that returns the homepage for an unknown URL.
- Rejection of invalid path encodings and traversal paths. Dotfiles and symlinks outside the publication root are not served.

The server provides no contact-form backend, email delivery, patient record storage, editing interface, or account system. External portal links retain their own destinations. The separate launch workflow covers the contact-form and third-party integrations that need decisions before the public cutover.
