# Preview privacy

The original-site review remains public at the owner's request. Public access
does not establish permission to reuse provider-owned or licensed materials.

The preview sends a `no-referrer` policy through an early HTML meta tag on every
page. The existing Brighter Vision credit remains visible and clickable, with
`rel="noreferrer"` and `referrerpolicy="no-referrer"`. Embedded frames have the
same explicit referrer policy. These changes limit future disclosure of the
preview URL through browser Referer headers; they do not change records already
held by the original host or prevent recognition of the public copy.

The prior capture scripts and their historical request identifiers are retained
unchanged. No new requests to the original website were needed for this change.
Use the saved content for further review instead of rerunning the capture.

After rebuilding from a local capture, run `python3 scripts/harden_preview_privacy.py`
before validation and publication. This script reads and writes local files only.
