# Experience Standard: Performance, Data Loading and Emotional Attractiveness

Version 1.0, 9 November 2026. Owner: Elliot Elikplim.
Works together with `SECURITY_STANDARD.md` and `DESIGN_STANDARD.md`. Applies to every website, web app, dashboard, API and system.

---

## 0. Priority order

When choices compete, decide in this order:

1. **Quality**: it is correct, reliable and does the job well.
2. **Security**: it protects people and data (`SECURITY_STANDARD.md`).
3. **Speed and efficiency, used responsibly**: fast for the user, light on their data plan and device, light on servers and cost.
4. **Interactiveness and delight**: motion, feedback and polish.

Two rules make this order work:

- **Security and design must not make the system slow.** A security control or design element that breaks the performance budget (section 1) is redesigned until it fits. It is never removed and never shipped slow. Almost every control has a fast way to do it (section 2).
- **Speed never removes a security control.** If a faster path skips authorization, validation or encryption, it is not a faster path; it is a bug.

---

## 1. Performance budget

Measure at the **75th percentile of real users**, on a **mid-range Android phone on a slow 4G or busy 3G connection**, as well as on desktop. For many users mobile data is expensive; every kilobyte counts.

### 1.1 User-facing targets

| Metric | Target ("good") | Notes |
|---|---|---|
| Largest Contentful Paint (LCP) | 2.5 s or less | Main content visible |
| Interaction to Next Paint (INP) | 200 ms or less | Every click, tap and keypress responds quickly |
| Cumulative Layout Shift (CLS) | 0.1 or less | Nothing jumps while loading |
| Time to First Byte (TTFB) | 0.8 s or less | Server and network |
| Feedback after any user action | 100 ms or less | Something visibly changes (pressed state, spinner, optimistic update) |

### 1.2 Weight budgets (starting points; measure your baseline, then tighten)

| Item | Budget |
|---|---|
| Initial JavaScript, content sites | 100 KB compressed or less |
| Initial JavaScript, web apps (first route) | 200 KB compressed or less; other routes split and loaded on demand |
| Main (LCP) image | 200 KB or less, modern format |
| Fonts | At most 2 families and 4 files, WOFF2, subset to needed characters |
| Third-party scripts | Each one justified in writing; none blocking first render |

### 1.3 Server and API targets

| Operation | Target at p95 |
|---|---|
| Read endpoints used while someone waits (lists, details) | 300 ms or less |
| Write endpoints | 1 s or less |
| Dashboard and report queries | 1 s or less (pre-compute or cache when heavier) |
| Anything that takes longer than about 2 s | Becomes a **background job** with progress and a notification when done (imports, exports, large reports, bulk SMS) |

### 1.4 Enforcement
- Budgets are checked automatically before release (for example Lighthouse CI, `size-limit`, bundle analyser, API load tests). A change that breaks a budget fails the check.
- Real-user monitoring (for example the `web-vitals` library, privacy-respecting and aggregated) reports field numbers. **Field data beats lab data.**

---

## 2. Fast security and fast design (how to keep both)

| Area | Do it this way |
|---|---|
| Password hashing | Argon2id with OWASP-recommended parameters, tuned so one hash takes roughly 0.2 to 0.5 s on the server. It runs only at sign-in and password change, never per request |
| Sessions and tokens | Verify signed tokens or look up sessions by indexed key; cache the user's role briefly. Never re-hash passwords per request |
| Authorization | Put the scope in the query (`WHERE owner_id = …`, row-level security) instead of loading everything and filtering in code |
| Field encryption | Encrypt only sensitive columns; search with an indexed keyed hash; decrypt only on reveal |
| Rate limiting | Constant-time counters in memory or Redis; bounded memory |
| Audit logging | A small insert in the same transaction (cheap and never lost); heavy analysis of logs happens elsewhere |
| TLS | TLS 1.3 with HTTP/2 or HTTP/3 and session resumption. Do not use 0-RTT for requests that change data (replay risk) |
| Security headers | Sent as HTTP headers (negligible cost). Content Security Policy uses nonces or hashes, not inline-script workarounds |
| Validation | Schema validation on the server is fast; validate once at the boundary, not repeatedly in every layer |
| Design and motion | CSS transitions on `transform` and `opacity` only; no layout-thrashing animations; no autoplaying heavy video; skeletons drawn with CSS, not images |
| Images | AVIF or WebP with a fallback, `srcset` and `sizes`, explicit `width` and `height`, `loading="lazy"` below the fold, `fetchpriority="high"` on the main image (never lazy-load it) |
| Fonts | Self-hosted, subset, `font-display: swap`, preload only the one or two fonts used above the fold |
| Code | Split by route, load heavy widgets (charts, maps, editors) only when needed; remove unused code and dependencies |

If a control still costs too much after these steps, measure it, write down the cost, and choose the faster secure design. Do not silently accept a slow page.

---

## 3. Delivery and CDN

- **Using a CDN is allowed and encouraged** for public sites and static assets. Free tiers (for example Cloudflare's free plan) are acceptable. Paid features are not required.
- Static assets (JS, CSS, fonts, images) use **content-hashed filenames** with `Cache-Control: public, max-age=31536000, immutable`.
- HTML and API responses use short caching or revalidation. **Personal or authenticated responses are never cached publicly**: send `Cache-Control: private, no-store` for sensitive data.
- The CDN must keep the **security headers** from `SECURITY_STANDARD.md` section 9 (configure them at the CDN for static files).
- Compression (Brotli or gzip) and HTTP/2 or HTTP/3 are on.
- Third-party libraries loaded from a public CDN use **exact versions and Subresource Integrity (SRI)**, or are self-hosted. Self-hosting fonts is preferred for speed and privacy.
- On-premises systems (for example an office server) serve static assets from the local server with long caching; a CDN or tunnel sits in front only for remote or public access.
- A CDN never replaces server-side security; it adds speed and absorbs floods.

---

## 4. Data loading and pagination

### 4.1 Never load everything
- **Any list that can grow is paginated on the server**, with a default page size (for example 25 or 50) and an enforced maximum (for example 100, or 500 for exports done as jobs).
- The browser never receives a whole table "to filter on the client". Search, filter and sort happen on the server.
- The page never renders an unbounded list. More than about **100 to 200 rows in view at once** means **virtualised rendering** (only visible rows are in the page), with keyboard access and screen-reader semantics preserved.
- Charts receive **aggregated or downsampled** data from the server, not every raw point.
- APIs return only the fields the screen needs.

### 4.2 Choosing the pagination method

| Data | Method | Why |
|---|---|---|
| Small or medium lists, admin tables that need page numbers and a total | **Offset** (`?page=3&size=50`) | Page numbers, jump to page, shareable URLs |
| Large tables (tens of thousands of rows or more) or data that changes while people browse | **Keyset / cursor** (`?after=<cursor>&size=50`) | Stays fast at any depth; no skipped or repeated rows when data changes |
| Large tables that still need page numbers for the first pages | **Hybrid**: offset for early pages, cursor after a threshold | Both benefits |

Rules for both:
- Always sort by indexed columns and end with a unique column (for example `created_at DESC, id DESC`) so order is stable.
- Avoid exact `COUNT(*)` on very large tables for every request: use cached counts, estimates, or "10,000+".
- Cursors are opaque (encoded) and validated; page size is bounded.

### 4.3 Choosing the interface pattern

| Situation | Pattern |
|---|---|
| Task work: finding, comparing, acting on records (tables, contacts, results) | **Numbered pagination** with page-size choice, total or estimate, and the page in the URL |
| Browsing a feed or gallery | **"Load more" button** (preferred) or infinite scroll |
| Infinite scroll, if used | Footer still reachable; scroll position restored on Back; new items announced to screen readers; never in task tools |
| Very long list on one screen | Virtualised list or table |

### 4.4 Fetching well
- Run independent requests **in parallel**; avoid waterfalls and N+1 queries.
- **Cache with stale-while-revalidate**: show cached data immediately, refresh in the background, and **deduplicate** identical requests.
- **Search inputs**: debounce about 300 ms and **cancel the previous request** (for example with `AbortController`) so a slow old result can never overwrite a newer one.
- **Prefetch** the next page or a likely next screen when the user hovers or when the browser is idle.
- **Timeouts** on every request; **retry with backoff** only for safe, repeatable reads.
- **Optimistic updates** only for actions that are safe and easy to roll back, with a visible rollback on failure.
- Large uploads and imports are **chunked**, resumable where possible, and processed as background jobs.

### 4.5 Never crash a page
- Each independent part of a page (a chart, a table, a side panel) has its own **error boundary**: if one part fails, the rest of the page keeps working and the failed part shows a clear message with "Try again".
- **Partial data renders**: show what loaded; mark what did not.
- Slow parts are **streamed or loaded after** the main content, never blocking it.
- Long operations run as **background jobs** with progress, so closing the tab does not lose the work.
- Clean up timers, subscriptions and listeners; cap client-side caches so long sessions do not run out of memory.
- Offline or failed network shows an honest message and keeps unsaved input.

### 4.6 Loading states that feel fast

Based on the classic response-time limits (about 0.1 s feels instant, about 1 s keeps the flow, about 10 s is the limit of attention):

| Expected wait | Show |
|---|---|
| Under about 300 ms | Nothing new (avoid flashing a spinner); keep the current content |
| About 0.3 to 1 s | A subtle in-place indicator (button spinner, thin top progress bar) |
| About 1 to 10 s | A **skeleton that matches the final layout** for content areas, or a spinner for small actions |
| Over about 10 s | A **progress bar with percent or steps**, an estimate if possible, and a way to cancel or leave it running in the background |

- Keep showing previous data while new data loads (dim it slightly if needed).
- Reserve space for content so nothing shifts when it arrives (CLS).
- Announce loading and completion to screen readers (`aria-busy`, `aria-live`).
- The best loading indicator is none: make the operation fast first.

---

## 5. Emotional attractiveness and retention

People stay and return when a product is **useful, fast, trustworthy and pleasant**, and when it treats them with respect. They leave quickly when it is slow, confusing or untrustworthy. This section turns that into rules. **Retention is earned with value, never taken with tricks.**

### 5.1 What the evidence says

- **The first 10 seconds decide.** Visitors leave fastest in the first seconds; a page must make its value clear within about 10 seconds (Nielsen Norman Group, based on Microsoft Research dwell-time data).
- **Speed is emotional.** In Google's research, the probability of a mobile visitor bouncing rose 32% as load time went from 1 to 3 seconds.
- **Looks drive trust.** In Stanford's web credibility research, about 46% of people's comments on a site's credibility were about its visual design. Attractive designs are also perceived as easier to use (the aesthetic-usability effect).
- **Emotion works on three levels** (Don Norman, *Emotional Design*): visceral (first impression), behavioral (how it feels to use), reflective (what it means to the person afterwards).
- **People remember peaks and endings** more than averages (the peak-end rule, Kahneman).

### 5.2 Design for the three levels

| Level | What to deliver |
|---|---|
| **Visceral** (first seconds) | Fast first load; polished, distinctive visuals (`DESIGN_STANDARD.md`); real, relevant imagery; clean typography; nothing broken or jumpy |
| **Behavioral** (while using) | Fast responses; predictable navigation; clear feedback for every action; forgiving: undo, autosave, drafts kept, no lost work; errors that explain how to fix them |
| **Reflective** (afterwards) | Pride and trust: the person feels capable, respected and safe; the product reflects their language, place and goals; results they can show others |

### 5.3 Practices that earn retention

1. **10-second clarity.** Every entry page answers: what is this, what can I do here, what should I do first.
2. **Fast time to value.** The first useful result arrives within minutes. Empty states give one clear next action ("Import your first contact list"). Advanced options are revealed progressively.
3. **Speed as a feature.** Meet section 1. Perceived speed matters as much as measured speed (section 4.6).
4. **Trust signals.** Real organisation details and contact information, honest numbers, visible security and privacy cues, consistent quality, no broken links or placeholder text.
5. **Design the peaks and the ending.** Make the key success moment clear and satisfying (for example "Campaign sent to 1,240 people in Area 4"), and end every task with a confirmation, a summary and the obvious next step. Celebrate meaningful achievements quietly; no confetti for trivial actions.
6. **Responsive micro-interactions.** Every press, toggle and save gives immediate, subtle feedback. Motion follows `DESIGN_STANDARD.md` section 4.5. Sound is off by default.
7. **Continuity.** Remember where people were: filters, sidebar state, last page, unfinished drafts. Let them resume.
8. **Personal and local relevance.** Use people's names where appropriate, local languages and formats (GH₵, dates, phone formats), and imagery that reflects the people using it.
9. **Respectful attention.** No pop-ups on arrival, no interrupting modals during tasks, notifications that are useful and controllable, and an easy way out of everything.
10. **Accessibility.** Everyone who can use it comfortably is someone who stays (WCAG 2.2 AA).
11. **Human voice.** Specific, warm and professional copy, following `DESIGN_STANDARD.md` section 8.

### 5.4 Banned: deceptive patterns

These manipulate instead of earning trust. Many are illegal or under enforcement (US FTC; EU Digital Services Act; EU data-protection guidance on dark patterns) and conflict with consent rules under data protection laws such as the GDPR. Never use:

- **Roach motel**: easy to join, hard to leave or cancel
- **Confirmshaming**: guilt-trip wording on the "No" option ("No, I don't care about my community")
- **Fake urgency or scarcity**: false timers, false "only 2 left"
- **Forced continuity**: silent conversion from free to paid
- **Hidden costs** revealed at the last step
- **Sneaking**: items or options added without clear consent
- **Pre-ticked consent boxes** and **trick questions**
- **Nagging**: repeated prompts after "No"
- **Disguised ads** and fake notifications or fake social proof
- **Obstructed privacy choices**: making the privacy-friendly option harder than the other
- **Engagement traps**: infinite scroll, streaks or notifications designed to keep people using a task tool longer than their task needs

### 5.5 Measure the right things
- Track **task success, time to first value, activation, return rate, satisfaction** (short in-product surveys) and **error rates**.
- Do not treat time on site as success by itself: long sessions can mean confusion.
- Analytics are privacy-respecting, aggregated, consented where required, and never include sensitive personal data.

---

## 6. Definition of done (experience)

- [ ] Performance budget met at p75 on a mid-range phone and slow network: LCP 2.5 s, INP 200 ms, CLS 0.1, TTFB 0.8 s
- [ ] JavaScript, image and font budgets met; heavy parts load on demand
- [ ] No security control or design element was removed or slowed the page; costly controls were redesigned (section 2)
- [ ] Static assets cached with hashed names (CDN where suitable); personal responses never cached publicly; security headers kept
- [ ] Every growable list is paginated on the server with a maximum page size; large or changing data uses cursor pagination
- [ ] Long lists are virtualised; charts get aggregated data
- [ ] Search debounced with the previous request cancelled; requests deduplicated, cached, with timeouts
- [ ] Each page section has an error boundary; partial data renders; long work runs as background jobs
- [ ] Loading states follow section 4.6; no layout shift; screen readers informed
- [ ] Value clear within 10 seconds on entry pages; empty states give one clear next action
- [ ] Key success moment and task endings designed; state and drafts remembered
- [ ] No deceptive patterns (section 5.4)
- [ ] Measured with task success and satisfaction, not time on site alone

---

## 7. Sources consulted

- Google: Core Web Vitals thresholds (LCP, INP, CLS at the 75th percentile); Think with Google mobile page-load study (bounce probability +32% from 1 s to 3 s); web.dev guidance on virtualising long lists, images and fonts.
- Nielsen Norman Group: response-time limits (0.1 s, 1 s, 10 s); "How Long Do Users Stay on Web Pages?" (based on Liu, White and Dumais, Microsoft Research).
- Stanford Web Credibility Project (B.J. Fogg): design look as the most cited credibility factor.
- Don Norman, *Emotional Design* (2004): visceral, behavioral, reflective levels; aesthetic-usability effect.
- Kahneman et al. (1993): peak-end rule.
- Pagination guidance from database and API practitioners (offset versus keyset/cursor, indexing, hybrid approaches).
- Carbon Design System and other design-system loading patterns (skeleton states).
- Practitioner writing on stale-while-revalidate, request deduplication, debounce with cancellation, and infinite scroll versus pagination.
- Deceptive-design regulation summaries: US FTC enforcement statements, EU Digital Services Act, EDPB Guidelines 03/2022.
- Onboarding and activation practitioner guidance (time to value, empty states, progressive disclosure). Specific percentages from vendor sources were treated as directional, not adopted as rules.
