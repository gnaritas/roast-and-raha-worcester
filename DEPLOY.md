# DEPLOY — roast-and-raha-worcester

Shop: Roast & Raha — Turkish coffee brewed in hot sand, fresh nuts, Turkish delights.
9 Stafford St, Worcester, MA 01603. Opened 2026-12-04 (grand opening). Owner: Jimmy Hanna.
Origin card: t_e782e6eb (websites board). Build: 2026-12-05/06.

## Topology (live 2026-12-06)
- Host: Railway, ws "Ramon Leon's Projects", project `onsmalltalk-fleet-4` = feec1b5b-1971-4b1d-8103-4629b9fc300b (co-host; HOBBY cap 50 svc/proj — fill emptiest fleet).
- Service: roast-and-raha-worcester = 44a9826e-5fe3-415b-a2a8-327b86d83058 (created via backboard GraphQL serviceCreate — CLI 5.71 cannot create).
- Demo URL: https://roast-and-raha-worcester-demo.up.railway.app (domain id 4aa5a560-1c73-4331-957e-bad8b51eebbf; renamed from -production).
- Git: https://github.com/gnaritas/roast-and-raha-worcester (public). Mirror = this dir.
- BREVO_API_KEY set on service (line 2 of ~/.hermes/secrets/brevo_smtp_key.txt, from "xkeysib" onward).
- Deploys: 3bdafc63 (base) → 8b826296 (photos inject) → 74c0eb19 (verify fixes) → e0c87861 (utility headers) → ad3ab2db (contrast/grid fixes) → b6208ed4 (gallery padding, FINAL). All SUCCESS.

## Build
- Template v2, 10 pages: index/coffee/menu/treats/story/visit/contact/privacy/thanks/404. Hand-rolled HTML/CSS, zero third-party JS, system fonts. Clone source: glucias-eatery server.js lineage (mill-city funnel lines).
- railpack.json node pin (staticfile trap guard). x-robots-tag noindex,nofollow header + per-page meta robots.
- server.js: healthz, /open pixel (43B gif), utm CLICK lines, POST /contact Brevo v3 relay (htmlContent/textContent keys). Canonical OPEN/CLICK/CONTACT bare-prefix JSON lines.
- Gallery: 4 shop's-own GBP photos (photo-1 storefront sign, photo-4 interior bilingual sign, photo-3 delights case, photo-6 nut bar), all vision-verified identity, ≤150KB each, 2×2 grid aligned to .wrap axis. Receipt: photos/photos_receipt.json (harvest 6/10, fid 0x89e40597d69bbeb1:0x9e56d0aa9f1624d3).
- Facts-only copy from card press set (hoodline/masslive/yahoo/wisevoter/patch): sand brew, nuts, delights, License Commission hours "as filed with the city". No phone (none published). No invented prices.

## Gates passed (final container b6208ed4)
- _verify.py PASS (0 fails, maxw 445.9KB, 10 pages).
- render_sweep 20/20 shots PASS (1280+390, all pages + /nonexistent-xyz + /thanks; overflow 0 everywhere; header on utility pages per irie convention).
- Vision adjudication: btn-solid #9c5222 (5.38:1 computed), btn-line copper-deep on cream (5.88:1) + dark overrides; gallery 2×2 @1020+padding. Battery NO-VERDICT texts adjudicated: © 2026 correct year; nav 2-line = compact flex-wrap convention; .story 700px = editorial column convention; footer distribution cosmetic.
- Live walk: 9 pages 200 + custom 404; x-robots-tag; healthz ok; /open 200 image/gif 43B; utm 200; funnel log lines OPEN+CLICK canonical JSON on final container.
- Bookkeeping: sites_agency_state.py set deploy + set service, export, verify 5× IDENTICAL rc=0.

## Handoff
- t1 send seat: t_18054682 "Site send: Roast & Raha — t1 v7 send (wake 2026-12-06 07:30 ET)" — scheduled, SCHEDULED_UNTIL=2026-12-06T07:30:00-05:00, recipient info@roastandraha.com (FB Page contact block), v7 subject, founder bundle pay link.
- shop_tz seeded: America/New_York (tz_gate.py).

## Teardown (GARBAGE RULE)
GraphQL serviceDelete / `railway service delete -s 44a9826e-5fe3-415b-a2a8-327b86d83058 -y --json` ONLY — NEVER project delete (fleet-4 hosts 20+ sibling services). gh repo delete gnaritas/roast-and-raha-worcester --yes; sites_agency_state.py delete deploy/service + export.
