# Tyneham Village — SEO Action Plan

**Source audit:** tynehamvillage.org — 02 December 2026 (~84/100). Verified against the live code on 2 December 2026.
**Supersedes:** all previous action plans (06 Aug 2026 onward). Completed items retained at the bottom for the record.

---

## CRITICAL — Done (02 December 2026)

### C1. Sitemap inconsistency + stale lastmod
- [x] Removed `privacy/` from `sitemap.xml` (was `noindex` but in the sitemap).
- [x] Refreshed every `<lastmod>` to the actual filesystem mtime (13 pages were at 2026-05-22; all now 2026-09-22/23 or the page's genuine date).
- [x] Verified `sitemap.xml` is valid XML (34 URLs; no noindexed page present).

### C2. Image perf: `sizes` + lazy-load + width/height
- [x] Added a responsive `sizes` attribute to all 203 `<img>` tags (the repo had 0 `sizes` on images — mobile was downloading full 3072px-wide webp regardless of layout). Hero images with `fetchpriority="high"` correctly kept that attribute (no `loading=lazy`).
- [x] Added `loading="lazy"` to every `<img>` that was missing it (~38 pages), except fetchpriority="high" heroes.
- [x] Added missing `width`/`height` (800×497, 800×577, 788×800, 500×342, 800×447) to the 5 ghost-village `<img>` tags that lacked them.
- [x] Note: no `<picture>` wrapping was needed — every image already serves `.webp` directly; the 5 webp-in-`<picture>` wrappers that exist are redundant (the img already points at webp) but harmless.

### C3. Decide `tyneham-farm/` visibility
- [x] Investigated: `tyneham-farm/` is a deliberately unlisted **draft** (commit "publish tyneham-farm draft"; not in nav/sidebar menus; noindex+nofollow by intent). Decision: **keep it noindexed.**
- [x] Fixed its overlong title (73 → 47 chars): "Tyneham Farm | The Great Barn & Village Theatre".
- [x] Note: if this is meant to become public, remove `noindex, nofollow` + add to sitemap + add to HISTORY nav menu + 301 redirect (see backlog).

---

## HIGH — Fix Within 2 Weeks

### H1. Schema completion
- Standalone `Organization` on homepage.
- `ContactPage` schema on /contact/ (currently BreadcrumbList only).
- `WebSite` + `SearchAction` on homepage (currently WebSite present, no SearchAction).
- Fix `TouristAttraction.url` trailing-slash forms to match canonical trailing-slash URLs (e.g. `/opening-times` → `/opening-times/`).
- `ImageObject` copyrights + credit lines on /tyneham-photos/ (ImageGallery present, no per-image credit verified).

### H2. Autoplay-video overhaul
Every page currently contains **two autoplaying 320×320 `<video>` loops** linking to /tyneham-remembered/ (the documentary promo). Replace with a single lazy-loaded, non-autoplaying, poster-only embed (`preload="none"`, `poster`, `muted playsinline`) to cut decode/network cost and reduce CLS/TBT. Keep AdSense as `window.load` async (already correct).

### H3. Expand thin pages
- map-of-tyneham: 466 → 600–800 words
- tyneham-house: 509 → 700 words
- tyneham-school: 575 → 700 words
- tyneham-remembered: 549 → 700 words
- the-rectory: 646 → 800 words
- the-post-office: 1887 → keep (already long — optional trim of thinnest H2 sections)

### H4. Add `Person sameAs` (LinkedIn/X/Facebook) for James Langton
Limits AI/entity resolution. Add JSON-LD `sameAs` array to the Person schema on /about/ and homepage author blocks.

---

## MEDIUM — Fix Within 1 Month

### M1. Re-measure (Lighthouse mobile) after C2/H2 land
Confirm CLS/TBT improvements; confirm revenue stable after scrollbar-gutter CLS fix (re-verify AdSense placement).

### M2. "Last reviewed" date on opening-times / visiting-tyneham
Google values freshness for visitable places. Add visible "Last reviewed" + bump byline.

### M3. Update `llms.txt` after any page-visibility changes
(C3: if tyneham-farm becomes indexable, add it; otherwise keep as-is.)

### M4. Fix the PNG-in-.jpg mismatch
`assets/TynehamHouseSouthEastView1943.jpg` is actually a PNG (565 KB). Rename or re-encode.

---

## LOW — Backlog

### L1. GPX/KML downloads + route-trace maps on walk pages
Embedded map is a postcode-area satellite view, not the route (still open).

### L2. Link building
National Trust / jurassiccoast.org / visit-dorset.com / lulworth.com / Dorset History Centre; Wikipedia citations (Worbarrow Bay, Lulworth Ranges, Flower's Barrow); reclaim swanage.co.uk / worldghosttowns.com / BBC Dorset; walking sites (iFootpath, AllTrails, Dorset Ramblers); local press.

### L3. Annual freshness (Jan 2027)
Refresh "2026" in opening-times title/meta/H1, lulworth-range-walks H1, kimmeridge-bay charges; bump opening-times `validThrough` to 2027; Christmas text currently references Dec 2026 (not expired — re-verify).

### L4. Image optimization (ongoing)
Remaining images >500 KB: `assets/wafs-tyneham-2.jpg` (509 KB) and `assets/worbarrow-bay-historical.jpg` (502 KB). Recompress or re-encode to WebP.

---

## Verified done (Dec 2026 — carried over from Aug 2026 audit)

- [x] C1: homepage ↔ ghost-village cannibalization resolved
- [x] C2: opening-times static fallback made date-neutral
- [x] H3: Flower's Barrow title → natural query
- [x] H4: homepage church-door-note text added
- [x] H5: llms.txt updated (privacy added, fresh date)
- [x] H7: alt-text polish
- [x] H2 (Aug): real publish dates in Article schema
- [x] H1 (Aug): map-of-tyneham expanded to ~466 words
- [x] C1 (Aug): `js/scripts.js` → absolute path sitewide
- [x] C2 (Aug): `assets/logo-publisher.png` now exists
- [x] C3 (Aug): attraction-page `sameAs` → own entities
- [x] C4 (Aug): tyneham-in-wartime + ghost-village date/publisher
- [x] C5 (Aug): robots.txt AI-crawler rules clean
- [x] H1 (Aug): opening-times byline consolidated
- [x] H2 (Aug): opening-hours schema models gate + exhibitions
- [x] H5 (Aug): church-door-note attribution unified
- [x] H6 (Aug): bylines + Person schema on all 9 missing pages
- [x] H7 (Aug): durdle-door FAQPage schema
- [x] H8 (Aug): scrollbar-gutter CLS mitigation in CSS (re-verify revenue)
- [x] M2 (Aug): no images >1MB remain
- [x] M3 (Aug): Bond tenure standardised to "nearly 260 years"
- [x] M4 (Aug): camp-at-tyneham, corfe-castle-walk, map-of-tyneham, wildlife-at-tyneham have 4 in-content links each
- [x] M7 (Aug): IndexNow key removed from robots.txt
- [x] M8 (Aug): HowTo schema removed from walk pages
- [x] M9 (Aug): contact page shows admin@tynehamvillage.org; privacy names operator + email
- [x] M10 (Aug): /about/ Person `sameAs` removed (was village Wikipedia)
- [x] L3 (Aug): curly-quote corruption fixed
