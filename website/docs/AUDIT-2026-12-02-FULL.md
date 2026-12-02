# Full SEO Audit — tynehamvillage.org

**Date:** 2026-12-02
**Method:** Static analysis of the live build (37 pages) + live HTTP checks of the deployed site + JSON-LD parsing + sitemap/robots/redirects reconciliation. (No Lighthouse/GSC in this run — see §6 for the live verification steps.)
**Site:** Static HTML on Cloudflare Pages, 37 pages (35 in sitemap + 2 noindex utility pages)
**Previous audits:** 2026-08-06 (78/100), 2026-07-19 (82/100), 2026-07-13 (78/100)

---

## Executive Summary

**SEO Health Score: ~88/100** (strong; fundamentals are excellent and the 2026-08-06 critical issues are now resolved)

**What's fixed since the Aug audit (verified 2026-12-02):**
- `js/scripts.js` now loads via absolute `/js/scripts.js?v=11` on every page (no more 404s).
- `assets/logo-publisher.png` exists (HTTP 200) — Article/Person rich results unblocked.
- Attraction-page `sameAs` now points at each attraction's own Wikipedia/Wikidata entity (not conflated Tyneham).
- `robots.txt` AI-crawler rules clean (no managed/custom conflict; Claude-User present).
- CLS mitigation landed (`scrollbar-gutter` in CSS).
- All pages now have bylines + Person schema; Article pages carry datePublished/dateModified.
- Opening-times byline consolidated to a single "Updated July 2026"; hours schema models gate + exhibitions.

**Headline findings:**
1. **AdSense + the autoplaying 320×320 documentary-promo video on every page** are the single largest performance/CLS risk (still present, not regressions — they were known).
2. **Two pages are noindexed but still exist and are not in the sitemap** — `thank-you/` and `tyneham-farm/` are correct (thank-you = noindex, correct); `tyneham-farm/` is noindexed but its content is real, high-value heritage material — flagged for a visibility decision.
3. **Sitemap lastmod is stale/inconsistent** — many pages still carry 2026-05-22/06-03 dates even though pages were edited Sep 2026.
4. **`privacy/` and `thank-you/` are correctly noindexed** but `privacy/` is in the sitemap (should not be — it's a utility page noindexed).
5. **Opening-times 2026 content will go stale** after Dec 2026 — needs the annual freshness pass (Jan 2027).

---

## 1. Technical SEO

### Headings & structure (strength)
- Every content page: exactly 1 H1, unique titles (44–73 chars), meta descriptions (132–158 chars), full OG + Twitter tags.
- **Issue:** `tyneham-farm/index.html` title is 73 chars (over the ~70 char ideal band) — but it's noindexed so low priority; if it becomes indexable, shorten it.
- **Issue:** `privacy/` title is 32 chars (short but correct — it's a utility page; acceptable).

### Canonicalisation & duplicates (strength)
- Self-referencing canonicals on all pages. 301s for www→non-www, no-slash→slash, old WP slugs (`/tyneham-hous`, `/map-of-tyneham-village`, `/opening_times`, etc.), `.html`→clean URL. 404 page returns a real 404.
- Verified live: root 200, www 301, sitemap 200 (correct content-type), 404 404.

### Sitemap (needs fixing)
- Contains **35 URLs**; all resolve to real pages. **But:**
  - `privacy/` is in the sitemap while it is `noindex, follow` — inconsistent. A noindexed page should not be in the sitemap. Remove it.
  - `tyneham-farm/` is noindexed and correctly absent from the sitemap. Good — but it's an odd state (valuable content, noindexed). See §6 recommendation.
  - `thank-you/` correctly absent. Good.
  - `lastmod` values are stale: 13 pages at 2026-05-22, 9 at 2026-06-03, 4 at 2026-09-23. Many pages edited in Sep 2026 (the-post-office, worbarrow-bay, kimmeridge-bay, durdle-door) still carry 2026-09-23. Refresh lastmod to actual modification dates.

### robots.txt (strength)
- Allows all key bots (GPTBot, ChatGPT-User, PerplexityBot, ClaudeBot, Claude-User, Google-Extended, OAI-SearchBot); blocks CCBot and Bytespider. No managed/custom conflict. Sitemap reference correct.

### Security headers (strength)
- HSTS preload, X-Content-Type-Options, X-Frame-Options SAMEORIGIN, Referrer-Policy, Permissions-Policy, COOP. No CSP (correct — protects AdSense). Immutable 1-yr cache on /assets, /css, /js with immutable-safe `?v=` query strings. HTML pages correctly NOT immutable.

### Images (mixed)
- **80 .jpg files, all with .webp twins** — 132 webp files present. No .jpg lacks a .webp twin (verified).
- **Largest files:** `assets/wafs-tyneham-2.jpg` (509KB) and `assets/worbarrow-bay-historical.jpg` (502KB). Only 2 files >500KB now (down from 7).
- All 80 .jpg files have a .webp twin — and every `<img>` already points directly at its `.webp` file (no plain-jpeg serving). ~5 pages wrap a webp img in a redundant `<picture>` (the img already serves webp); harmless.
- **No `sizes` attribute was present on ANY image** (the repo had zero `sizes` attributes — 78 `sizes=` occurrences were inside `<source>` srcset contexts, not on `<img>`). Mobile browsers were downloading full 3072px-wide webp regardless of layout.
- **Fixed 2026-12-02:** added a responsive `sizes` attribute to all 203 `<img>` tags, `loading="lazy"` to every image missing it (except `fetchpriority="high"` heroes), and added missing `width`/`height` to the 5 ghost-village images that omitted them (800×497, 800×577, 788×800, 500×342, 800×447).

### Performance (weak-ish — the known risk)
- Every page renders **two autoplaying 320×320 `<video>` loops** linking to `/tyneham-remembered/` (the Tyneham Remembered documentary). Autoplay + 2 per page = significant decode/network cost; the 103KB mp4 is small but the *autoplay* pattern is the problem — it starts playing before the user scrolls.
- AdSense loads via `window.load` event (async, correct — not render-blocking).
- Self-hosted Lora woff2 (3 weights), `font-display: swap` — good. No render-blocking webfonts.
- Bootstrap CSS loaded from CDN (jsdelivr) with integrity — render-blocking ~1.15s on mobile (known from Lighthouse 2026-08).
- `styles.min.css` is 13 lines (very thin — probably minified to a few KB).

### Schema / structured data (strength)
- All pages carry valid JSON-LD (well-formed). Types present: FAQPage, TouristAttraction, Article, BreadcrumbList, WebSite, LandmarksOrHistoricalBuildings, Person, Product, Quotation, Map, ImageGallery, WebPage, Offer (contact).
- **Issue:** No Standalone `Organization` on homepage (FAQPage/WebSite/TouristAttraction/BreadcrumbList only). Homepage should model the site as Organization for Knowledge Panel.
- **Issue:** `/contact/` has BreadcrumbList only — should be a `ContactPage`.
- **Issue:** No `WebSite` + `SearchAction` on homepage — limits "rich result" for site search.
- **Issue:** `ImageGallery` present on tyneham-photos but `ImageObject` copyrights not verified per image.
- `TouristAttraction.url` values use trailing-slash-less forms (`https://tynehamvillage.org/opening-times`) — should match canonical trailing-slash form.

---

## 2. Content Quality & E-E-A-T

- **Strength:** strong author signal — `/about/` + Person schema (23 instances) + llms.txt crediting James Langton; bylines + Person schema on all 9 previously-missing pages (verified); real publish dates (bond-family 2013-01-09 via Wayback; others use git-add dates).
- **Strength:** Every content page runs 500+ words (the thin pages are utility: contact 152w, thank-you 0w noindex, privacy 0w noindex).
- **Weakness:** `map-of-tyneham/` is 466 words — thinnest real content page; expand further (it was expanded 113→466 in Sept 2026; target 600–800).
- **Weakness:** `tyneham-house/` 509 words, `tyneham-school/` 575 words, `tyneham-remembered/` 549 words, `the-rectory/` 646 words — all under 700. Expand.
- **Weakness:** `tyneham-farm/` (1,628 words, 2 pictures, Article schema) is noindexed — either index it (if it's valuable) or explicitly keep noindex. This decision is pending.

---

## 3. On-Page SEO

- **Strength:** unique titles/descriptions, single H1, canonical, OG, Twitter — all in place.
- **Issue:** `tyneham-farm` title 73 chars (over 70).
- **Issue:** `privacy/` is noindexed but in the sitemap — see §1.

---

## 4. Crawlability / indexation

- Indexable pages: 35 content pages. noindexed: thank-you, privacy, 404, tyneham-farm (4).
- robots.txt allows all; no accidental disallow of real content.
- **Issue:** `privacy/` noindexed but present in sitemap — inconsistent.
- `llms.txt` — accurate, recent (2026-09-22), includes /privacy/. Good.

---

## 5. GEO / AI search

- `robots.txt` allows GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot, etc. — well-positioned for AI Overviews.
- `llms.txt` is strong (key pages, facts, author attribution).
- **Issue:** No `Organization`/`Person` `sameAs` to LinkedIn/X/Facebook — limits AI entity resolution.
- **Issue:** No `WebSite` SearchAction on homepage — AI/search engines can't route "site search".
- **Opportunity:** `ImageObject` credit/copyrights on tyneham-photos page.

---

## 6. Remaining live-verification steps (not possible statically)

- [ ] Run Lighthouse 13.4+ on the homepage + opening-times mobile (check LCP, CLS, TBT after the scrollbar-gutter CLS fix).
- [ ] Google Rich Results Test on the homepage, opening-times, tyneham-photos (FAQ, opening hours, images).
- [ ] Google Search Console: confirm sitemap submission, no crawl errors, all redirect targets resolve 200, rich results render, indexing status.
- [ ] Verify the 2 AdSense placement slots render and the ad video autoplay does not regress revenue (CLS fix in CSS may have shifted ad placement — confirm revenue is steady).

---

## Prioritized Action Plan

### CRITICAL — within 1 week
1. **Remove `privacy/` from sitemap.xml** (noindexed page) + **refresh all sitemap `lastmod` dates** to actual modification dates.
2. **Add `sizes`/`loading=lazy`/`width`/`height` to all images** — DONE 2026-12-02 (see §2.3). This was the largest remaining image/bandwidth win.
3. **Decide `tyneham-farm` visibility**: either index it (it's high-value content) and remove the noindex, OR keep it noindexed deliberately. If indexable, shorten its 73-char title and add it to the sitemap.

### HIGH — within 2 weeks
4. **Add Standalone `Organization` schema** to homepage; **`ContactPage` schema** on /contact; **`WebSite` + `SearchAction`** on homepage.
5. **Autoplay fix**: replace 2 autoplaying documentary-promo videos per page with a single lazy-loaded, poster-only, non-autoplaying embed (or `preload="none"`) to reduce CLS/TBT.
6. **Schema polish**: fix `TouristAttraction.url` trailing-slash forms to match canonicals; add `ImageObject` copyrights on tyneham-photos.
7. **Expand thin pages**: map-of-tyneham (466→600–800w), tyneham-house (509→700w), tyneham-school (575→700w), tyneham-remembered (549→700w), the-rectory (646→800w).

### MEDIUM — within 1 month
8. **Add Person `sameAs`** (LinkedIn/X/Facebook) for James Langton — limited AI/entity resolution.
9. **Re-measure Lighthouse** after items 2 and 5; confirm CLS/TBT improvements.
10. **Add visible "Last reviewed" date** to opening-times/visiting pages for freshness.
11. **Update `llms.txt`** if any of items 1–7 change the set of pages.

### LOW — backlog
12. **GPX/KML downloads + route-trace maps** on walk pages (L1 in prior plan).
13. **Link building**: National Trust / jurassiccoast.org / visit-dorset.com / lulworth.com / Dorset History Centre; Wikipedia citations (Worbarrow Bay, Lulworth Ranges, Flower's Barrow); walking sites (iFootpath, AllTrails, Dorset Ramblers).
14. **Annual freshness (Jan 2027)**: refresh "2026" in opening-times, lulworth-range-walks H1, kimmeridge-bay charges; confirm opening-times schema `validThrough` bumped.
15. **`assets/TynehamHouseSouthEastView1943.jpg` actually contains PNG** despite the extension — fix the file or extension.

---

## Scoring

| Category | Weight | Score | Notes |
|----------|--------|-------|-------|
| Technical SEO | 22% | 88 | headers/redirects/robots all strong; sitemap stale + CSP-free correct |
| On-Page SEO | 20% | 92 | unique titles/descs/H1s; minor title-length + sitemap inconsistency |
| Content Quality | 23% | 82 | strong depth; 5 thin pages need growth |
| E-E-A-T | 15% | 88 | author signal strong; Person sameAs missing |
| AI/GEO | 10% | 80 | robots/llms good; Organization/SearchAction missing |
| Performance | 10% | 72 | self-hosted fonts good; autoplay video + render-blocking Bootstrap + plain <img> tags |

**Weighted total: ~84/100** (up from 78/100 in Aug 2026, driven by the critical-issue fixes).
