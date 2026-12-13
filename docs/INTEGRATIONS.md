# IBHG integration inventory

Observed in the public source of <https://illinoisbhg.com/> on December 10, 2026. Public identifiers below describe the current configuration; they do not establish administrative ownership or continuing subscription access. No account credentials are included.

## Contact and appointment routes

| Function | Existing destination or configuration | Preview and migration treatment |
| --- | --- | --- |
| Client Portal | `https://www.valant.io/myio/IllinoisBehavioralHealth/login` | Preserve the external link. Valant remains a separate service. |
| Request an Appointment | `https://www.valant.io/prospectivepatient/IllinoisBehavioralHealth` | Preserve the external link as the existing appointment route. |
| Telephone | `847-329-9210` | Preserve click-to-call behavior. |
| Email | `support@illinoisbhg.com` | Preserve the address and its existing mail service. |
| Current contact form | `https://forms.brightervisionappsprod.com/forms` | Submission disabled in the preview, with an honest notice. Replace or explicitly reconnect before enabling. |
| Current form ID | `bdebd4b5-889e-5114-988c-39450445bd41` | Reference only; copying this ID does not provide an independent form backend. |
| Current success route | `/thank-you` | Preserve the route. Show submission success only after the selected backend confirms acceptance. |

The current form has Name, Email, Phone, Preferred Date & Time, Comment or Message, and a required terms checkbox. The Brighter Vision form script posts the field data together with a form ID, Google reCAPTCHA token, and the current hostname. This dependency must be resolved before launch; its vendor endpoint should not be assumed to work on another host or domain.

The preview retains the form layout but prevents submission and points visitors to the available contact/Valant route. It does not collect a message and pretend to deliver it. For production, choose Valant or a rebuilt/approved form service, configure delivery and spam protection, and test actual receipt. The original form's terms include Brighter Vision-specific language that needs review when the workflow changes.

## Analytics, chat, and reviews

These production scripts are disabled in the private preview. Retain the following configuration as a handoff reference, then restore only the services IBHG intends to use and controls.

| Integration | Public identifier or endpoint | Launch action |
| --- | --- | --- |
| Google Analytics 4 | `G-GF3DBG01F6` | Confirm property access and install on the final site if retained. Verify production events without including preview traffic. |
| Google Ads | `AW-17041496268` | Confirm account access and intended tracking configuration before restoring. |
| DearDoc chat | `chat.getdeardoc.com`; widget `d805bdc7-7763-4c57-a1da-7dfdc2469450` | Confirm the subscription and allowed domain. Obtain the current embed from the account owner if retained. |
| Floating review widget | `https://widgets.revue.us/2.0/rw-widget-floating.js`; widget `47788` | Currently loaded through the DearDoc bundle. Confirm whether IBHG wants to retain it. |
| Separate Botsrv chat | `https://botsrv.com/qb/widget/vkaL4b2AK3E32AYx/lD1XMmd7dZbPVZKN` | Review separately from DearDoc. Confirm the intended chat provider and domain settings. |

The source includes two different chat loaders. Their coexistence is an observation, not a recommendation to retain both.

## Maps and public profiles

| Service | Existing URL |
| --- | --- |
| Google My Maps embed | `https://www.google.com/maps/d/embed?mid=1_xSfWU9WOh_IOOXpO8NeJ_v5pXt51jA&hl=en&ehbc=2E312F` |
| Google business/map link | `https://goo.gl/maps/ekqeW8ouHMfM2j9g6` |
| Facebook | `https://m.facebook.com/IllinoisBHG/` |
| LinkedIn | `https://www.linkedin.com/company/illinoisbhg/` |
| Psychology Today | `https://www.psychologytoday.com/us/therapists/stacey-lipson-oak-brook-il/1170349` |

These remain external links or embeds. Verify the map and destinations during launch review. The public embed does not identify who administers the underlying map.

## Presentation assets and documents

The source uses Brighter Vision's Paris theme assets from `brightervisionthemeassetsprod.com` and media from `brightervisionclients.com`. Captured presentation assets and documents are localized for portability. Check the capture report for any unresolved dependencies.

The public source references Google Fonts families Ubuntu, Roboto, Raleway, and Cormorant Garamond, plus Font Awesome Pro 5.15.2. Confirm the applicable transfer rights for provider-supplied themes, photography, and licensed icons before public migration; the public HTML does not establish the terms. Preserve required license notices.

The Client Forms page links to three documents that need to remain accessible from the new host:

- English — Illinois Behavioral Health Group Intake Form
- General Release of Information Form
- Notice of Privacy Practices

The privacy page's existing path is `/notice-of-privacy-practices`.

## Search metadata

Preserve the existing paths, page titles, descriptions, Open Graph metadata, useful image alt text, and valid structured data. Keep the preview private and `noindex`; remove those restrictions only as part of the reviewed public launch.

The inspected source contains a valid `Service` JSON-LD object and a separate `ProfessionalService` object with literal placeholders such as `[business]`, `[city]`, and `[url]`. Omit the placeholder object from the migrated output and retain accurate structured data.

The current sitemap index is `https://illinoisbhg.com/sitemap.xml`, with page, post, specialty, and staff sitemaps. Preserve coverage in the final site's sitemap and use the final public domain in canonical and sitemap URLs.
