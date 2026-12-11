# Design Standard

Version 1.5, 23 November 2026. Owner: Elliot Elikplim. The non-negotiable rules are in `MANDATORY.md` and apply at every step.
Performance, data loading, pagination and retention rules live in `EXPERIENCE_STANDARD.md`; designs must meet its budgets.

This standard applies to every interface, website, dashboard, document, presentation and piece of product copy. The goal is work that is **professional, polished, distinctive and clearly made by people who made decisions**, never the generic look and language that AI tools produce by default.

Creativity is required. "Not AI-looking" does not mean plain or unfinished. It means every choice was made on purpose for this product, these users and this context.

Scaffolds and prototypes may skip parts of this standard. **Real builds may not.**

When a client provides their own design system or brand guidelines, theirs govern the visual identity and components; this standard fills the gaps and its accessibility, responsive, performance and no-deceptive-pattern rules always apply (`ENGINEERING_STANDARD.md` section 8).

---

## 1. Why AI design looks the same

AI tools fill every decision nobody made with the most common choice in their training data: the same font, the same purple gradient, the same three cards, the same phrases. The result is average. The fix is to **make the decisions first**, write them down, and then build.

---

## 2. Process: decide before building

Before any screen is built, write a one-page **design brief**:

1. **Who uses it, where, on what device.** (Example: an MP on a phone between meetings; call agents on office PCs for 6 hours a day.)
2. **Personality in three words.** (Example: "calm, exact, trustworthy". Not "modern, sleek, innovative": those words describe nothing.)
3. **Three real references** that are not AI-generated: products, print, signage, local design. Note what to take from each.
4. **Sitemap and navigation model** (section 6): every page, its sub-pages, and how people move between them.
5. **Design tokens:** type pairing and scale, colour roles, spacing scale, radius set, shadow set, motion timings, breakpoints. Tokens come before components.
6. **One signature element:** a distinctive detail that makes the product recognisable (a typographic treatment, a colour, a data-visualisation style, an illustration style, a layout rhythm), drawn from the brand or local context.

If a choice cannot be explained ("why this font?"), it is a default, and defaults must be replaced.

7. **The full UI/UX design in a design tool** the AI agent can work in over MCP (for example Penpot, Figma or Pencil): every page and screen at phone, tablet and desktop sizes, the user flows, the important states and confirmations, and a component library built from the tokens. The owner approves it before any code is written, and later design changes are made in the design first. Full rule: `MANDATORY.md` section 3.

### 2.1 Standard patterns, not invented ones
Avoiding the AI look must never mean inventing strange interfaces. **Interaction patterns follow industry standards**: navigation, forms, tables, dialogs, menus, scrolling and gestures behave the way people already know from established products and from WAI-ARIA Authoring Practices, Apple Human Interface Guidelines, Material Design, IBM Carbon and the GOV.UK Design System. Character comes from the brand (type, colour, imagery, content, tone, signature element), not from unusual mechanics. Do not invent rules, patterns or "anti-AI" tricks that are not in these standards; where the standards are silent, follow the most accepted industry practice. Full rule: `ENGINEERING_STANDARD.md` section 3.

---

## 3. Banned visual defaults (AI tells)

Do not use these unless there is a written reason specific to the product:

**Colour and effects**
- Purple, violet or indigo to blue gradients; gradient text on headings
- Neon glows, glowing borders, "aurora" or blurred colour blobs in the background
- Glassmorphism (frosted panels) as the main style
- Pure black (#000) backgrounds with saturated neon accents
- Many accent colours with no system; colours used once and never again
- The "tasteful" AI defaults as well: cream plus terracotta, beige plus serif, monochrome plus one serif headline, when used because they are safe rather than chosen

**Type**
- Inter, Roboto, Arial, Geist or the system font chosen by default rather than on purpose
- Every heading the same weight; no real type scale
- Centered body text in long paragraphs

**Layout**
- Centered hero with a vague headline, a subline and two buttons, followed by **three feature cards in a row**
- Bento grids used because they are fashionable, not because the content fits
- Cards inside cards; everything in a card
- The same padding and the same border radius on every element
- Decorative sections that carry no information
- Every page built from the same template with only the title changed

**Components and imagery**
- Untouched component-library defaults (shadcn/ui, Material, Bootstrap) shipped as the final look
- Emoji used as icons; icons mixed from different sets; the "sparkles" icon to mean AI
- Stock photos of people pointing at laptops; AI-generated people or scenes presented as real
- Fake logos ("trusted by"), fake testimonials, fake statistics, lorem ipsum in shipped work
- Animations on everything; fade-up on every section; motion with no purpose

**Data**
- KPI cards showing a big number with no period, comparison or meaning
- Gauges, 3D charts, rainbow palettes, donut charts with many slices
- Charts added for decoration

---

## 4. Visual foundations

### 4.1 Typography
- Choose a pairing on purpose: one family for headings and one for text, or one versatile family used with real contrast in weight and size. Check licensing.
- Use a type scale (for example a ratio of 1.2 to 1.25) and stick to it. Use fluid sizes for large headings (`clamp()`) so they scale between phone and desktop.
- Body text 16 px or larger on the web; line length 60 to 75 characters; line height around 1.5 for text, tighter for headings.
- Use tabular (fixed-width) numerals in tables and dashboards so numbers line up.
- Sentence case for headings and buttons.

### 4.2 Colour
- Build a **token system with roles**: background, surface, text, muted text, border, primary, primary-hover, and semantic colours (success, warning, danger, info). Components use roles, never raw hex values.
- Lead with **one dominant brand colour** and well-chosen neutrals; use accents sparingly and with meaning.
- Meet **WCAG 2.2 AA contrast**: 4.5:1 for normal text, 3:1 for large text and for UI parts such as input borders and focus rings.
- Never use colour as the only signal (add text, icon or pattern).
- Design dark mode separately (adjusted surfaces and contrast), never by inverting the light theme.

### 4.3 Layout and spacing
- Use a spacing scale (4 or 8 px base) and a grid.
- Hierarchy first: the most important thing on each screen should be obvious within a few seconds.
- Match density to the task: dashboards and agent consoles can be dense and calm; marketing pages can breathe.
- Use asymmetry, scale and white space deliberately; break the grid only on purpose.
- Use **real content** while designing: real names (including long names from many cultures), real numbers, real lengths.

### 4.4 Components
- A small radius set (for example 2 sizes) and shadow set, used consistently.
- Every interactive component has all states designed: default, hover, focus-visible, active, disabled, loading, empty, error, success.
- Forms: visible labels (not placeholder-only), helpful hints, errors next to the field saying how to fix them, correct input types and autocomplete attributes.
- One icon set, one stroke weight, consistent sizes, aligned to text. Icon-only buttons have an accessible name and a tooltip on desktop.

### 4.5 Motion
- Motion explains change (where something came from, what changed). It is never decoration only.
- Short and quiet: about 150 to 250 ms, ease-out for entering, ease-in for leaving.
- Respect `prefers-reduced-motion`.

### 4.6 Imagery and illustration
- Prefer real photography of the real context (the place, the people, the product), with permission.
- A custom illustration style, or none. No generic stock vectors.
- AI-generated images only when clearly appropriate and never presented as real people or real events.

### 4.7 Confirmations and destructive actions
Ask for confirmation in proportion to what the action can break. Asking on every routine action trains people to click "Confirm" without reading, so the dialog stops protecting anything.

| Action | Pattern |
|---|---|
| Routine and reversible (archive, move, mark as done, edit a field) | No dialog. Do it, then show a short notice with **Undo** for about 5 to 10 seconds |
| Deleting a record that can be kept for recovery | Soft delete with **Undo**, recoverable from a Trash or Archive for a stated period |
| Irreversible or high-impact (any delete the person cannot undo, bulk delete, sending SMS or calls to many people, publishing, payments, cancelling a subscription, changing someone's role or permissions, changing important settings, prices or limits, resetting data) | **Confirmation dialog** |
| Severe and irreversible (deleting a whole project, account, campaign history or all data) | Confirmation dialog where the person **types the name** of the item to enable the button |
| Security-sensitive (changing password, email, two-factor settings, roles; revealing masked data; large exports) | **Re-authentication** (password or two-factor code) before the change (Security Standard section 2) |
| Sign out | **Confirmation dialog** ("Sign out?" with **Sign out** and **Cancel**). If unsaved work would be lost, say so and offer to save it first |
| Leaving a page with unsaved changes | Warn: "You have unsaved changes. Leave without saving?" |

**How a confirmation dialog is written:**
- The title is the specific question, naming the action and the object: "Delete 3 contacts?", "Send SMS to 1,240 people in Area 4?"
- The body states the consequence in one or two sentences: "This can't be undone. Their call history will also be removed."
- Buttons use verbs that repeat the action: **"Delete contacts"** and **"Cancel"**. Never "OK", "Yes" or "No".
- The destructive button uses the danger colour; keyboard focus starts on **Cancel**; Escape and the close button cancel.
- For bulk actions, show the count and the first few names.
- No double negatives, no guilt-trip wording (Experience Standard section 5.4).
- Accessible: `role="alertdialog"`, labelled title and description, focus trapped inside, focus returned to the trigger afterwards.

**Behind the dialog:** a confirmation is a courtesy, not a control. The server still authorizes and validates the action, the button is disabled while the request runs (no double submission), repeated requests are safe (idempotent), and destructive or sensitive actions are written to the audit log.

---

## 5. Responsive and adaptive design

Every real build is designed for **phone, tablet and desktop from the start**. Desktop-only design is not acceptable. Design the small screen first, then add space and columns as the screen grows.

### 5.1 Screens to design and test

| Range | Typical widths to test | Notes |
|---|---|---|
| Small phone | 320, 360 | The hardest case; everything must still work |
| Phone | 375, 390, 414 | Most common |
| Tablet | 768, 834 (portrait and landscape) | Often the forgotten middle |
| Laptop | 1024, 1280, 1366 | Sidebar layouts start here |
| Desktop | 1440, 1920 | Use the space well; cap line lengths |

Breakpoints are defined as tokens. Choose them where the **content** breaks, not only by device names. Test portrait and landscape, browser zoom at 200%, and a large system text size.

### 5.2 No horizontal page scrolling, ever
The page itself MUST NOT scroll sideways at any width from 320 px up. Prevent it at the source:
- No fixed widths on layout containers; use `max-width`, percentages, `min()`, `minmax()` and `clamp()`.
- Images, video, embeds and canvases: `max-width: 100%; height: auto`.
- Long words, emails, URLs and IDs wrap: `overflow-wrap: anywhere` where needed.
- Grids use `repeat(auto-fit, minmax(…, 1fr))` or collapse to one column.
- Do not hide overflow on `body` to cover up a layout bug; fix the element that overflows.
- The only things allowed to scroll sideways are **inside** their own container on purpose: a wide data table, a code block, a horizontal chip list or carousel with a visible scroll cue.

### 5.3 Show, hide and adapt on purpose
For each element, decide per screen size: **show**, **collapse** (behind a toggle, tab, accordion or "more" menu), **move** (to a drawer or bottom sheet), or **hide**.
- **Primary actions and required information are never hidden** on any screen. They may move, never disappear.
- Secondary detail can collapse on small screens (progressive disclosure).
- Hidden means truly hidden: `display: none` or the `hidden` attribute, so it cannot be tabbed to or read by screen readers. Do not "hide" with `opacity: 0` or by pushing it off screen.
- Visible means fully visible: never clipped, cut off, overlapped or covered by a sticky bar or the phone keyboard.
- No content that only exists for one screen size unless the task truly differs.

### 5.4 Touch and phone details
- Touch targets at least 44 by 44 px on phones, with spacing between them.
- Anything that works on hover (tooltips, menus, row actions) MUST also work by tap and keyboard.
- Form inputs use 16 px text or larger so phones do not zoom in.
- Use the right keyboard per field (`inputmode`, `type="tel"`, `type="email"`, `type="number"` only for true numbers).
- Respect notches and home bars: `env(safe-area-inset-*)`.
- Use `100dvh` (not `100vh`) for full-height layouts so mobile browser bars do not cut content off.
- Sticky headers and bottom bars stay small so content keeps most of the screen.
- Primary actions on long phone forms sit where the thumb can reach them (bottom, or a sticky action bar).

---

## 6. Application structure and navigation

### 6.1 Information architecture first
- Draw the **sitemap** before designing screens: every page, its sub-pages, and who can see each one.
- Every major function is **its own page with its own URL** (deep-linkable, works with the back button, can be bookmarked and shared). Examples: Dashboard, Contacts, Contact detail, Campaigns, Campaign detail, Reports, Settings.
- Sections with several parts get **sub-pages** through nested routes, shown with tabs or a secondary navigation. Example: `/campaigns/:id/overview`, `/campaigns/:id/calls`, `/campaigns/:id/results`.
- **Settings is its own section** with its own sub-pages (for example Profile, Security, Users and roles, Notifications, Integrations, System). On desktop it has its own left settings menu; on phones it is a list that opens each sub-page.
- Records open on a **detail page** (`/contacts/:id`), not in a crowded modal. Modals and drawers are for short, focused tasks (confirm, quick edit, small form).
- Filters, search, sort and tab choices that matter go in the URL so a view can be shared and survives a refresh.

### 6.2 Navigation patterns by screen size

**Applications, dashboards and admin systems:**

| Screen | Pattern |
|---|---|
| Desktop (about 1024 px and up) | **Left sidebar**, grouped by section, with clear active state. **Collapsible to an icon rail** (icons with tooltips and accessible names). The collapsed or expanded choice is remembered per user. User menu and account at the bottom or top right |
| Tablet | Icon rail by default, expanding as an overlay; or an off-canvas drawer |
| Phone | **Hamburger button opens an off-canvas drawer** with the full navigation; or a **bottom tab bar** for 3 to 5 main destinations plus a "More" item. Never squeeze the desktop sidebar onto a phone |

**Websites and marketing pages:** top navigation bar on desktop; on phones a hamburger that opens a drawer or full-screen menu. Keep the number of top-level items small (about 5 to 7).

**Rules for every drawer, menu and hamburger:**
- The toggle button has an accessible name ("Open menu" / "Close menu") and `aria-expanded`.
- When open: focus moves into the menu, focus is trapped inside, the page behind does not scroll, and a dimmed overlay covers the page.
- It closes on Escape, on tapping the overlay, on choosing a link, and on route change.
- Focus returns to the toggle button when it closes.
- The current page is marked (`aria-current="page"`).

### 6.3 Page structure
- One consistent **app shell** (sidebar, top bar), with each page's **content designed for its own job**. Pages share the frame, not the layout: a contact list, a call console, a report and a settings form should each look like what they are.
- Every page has a **page header**: title, short context line where useful, breadcrumb for deep pages, and the page's primary action on the right (moving to a sticky bottom bar or overflow menu on phones).
- Each page has one clear primary action. Secondary actions go in a menu.
- Breadcrumbs on pages two or more levels deep; a back link on phones.
- Long settings or forms are split into sections with headings, saved per section or with a clear save bar.

---

## 7. Data display

Pages that show data must be **easy to scan, exact and professional**. Choose the form by the question the user is asking.

| Question | Best form |
|---|---|
| "Find and compare records" | Table |
| "Browse varied items" or phone view of a list | Cards or list rows |
| "How did it change over time?" | Line or column chart |
| "How do these compare?" | Horizontal bar chart, sorted |
| "What share of the whole?" | Stacked bar, or a pie/donut with at most 4 to 5 slices |
| "Where?" | Map, with a table alternative |
| "How are we doing right now?" | A few KPI tiles with context |

### 7.1 Tables
- Numbers right-aligned with tabular numerals; text left-aligned; consistent decimals; units in the header.
- Sticky header on long tables; sticky first column when the table scrolls sideways.
- Sorting, filtering and search where the list is long; server-side pagination or virtual scrolling for large data.
- Row actions in a menu or on hover (with a tap and keyboard alternative); bulk actions when people work on many rows.
- Column priority: on smaller screens drop low-priority columns, let the table scroll **inside its container**, or switch to a card/list layout. The page never scrolls sideways.
- Comfortable row height by default; a compact density option for power users.
- Clear empty state ("No contacts in Area 4 yet. Import a file to add them."), loading skeletons that match the layout, and readable error states with a retry.

### 7.2 KPI tiles and dashboards
- At most about 5 to 7 KPIs on one view. Each shows the value, the **period**, and a **comparison** (change from last period, target or average) with direction and colour that also has a text or icon signal.
- Most important information top-left; detail below and on drill-down pages.
- Every number can be followed to the data behind it (click through to the list or report).
- Filters for the whole dashboard sit in one place and are reflected in the URL.

### 7.3 Charts
- Label directly instead of relying on a legend; sort bars by value; start bar charts at zero.
- Show units, the time period, the data source and the "last updated" time.
- Use a colour-blind-safe palette from the token system; highlight what matters and grey out the rest.
- Tooltips on hover and tap; a data table alternative for screen readers.
- Charts resize with their container. On phones they simplify (fewer ticks and labels, horizontal bars instead of vertical when labels are long), never shrink into unreadable miniatures.

### 7.4 Formatting
- Locale-aware formatting: thousands separators, currency (for example `GH₵ 1,250.00`), dates (`9 Nov 2026`), times with timezone where it matters.
- Relative time for recent events ("5 min ago") with the exact time on hover or tap.
- Masked sensitive values by default (see the Security Standard).
- Never show raw IDs, `null`, `undefined`, `NaN` or database codes to users.
- Groups too small to be shown safely (under 5 people) are hidden in reports.

---

## 8. Writing and copy rules (no AI-sounding text)

These apply to interface text, websites, documents, reports, emails, commit messages and presentations.

**Punctuation**
- **No em dashes** (the long dash). Use a comma, colon, full stop or parentheses. Avoid en dashes (the medium dash) in prose too; write "9 to 5" or use a hyphen in ranges.
- Exclamation marks: rarely, and never in error messages.
- No emoji in product interfaces or professional documents.

**Banned words and phrases** (replace with plain, specific words):
delve, tapestry, realm, testament, underscore, leverage (as a verb), utilize, robust, seamless, seamlessly, cutting-edge, state-of-the-art, game-changer, revolutionize, unlock, unleash, elevate, empower, supercharge, harness, navigate (the landscape), landscape (as a metaphor, e.g. "the digital landscape"; screen orientation is fine), ever-evolving, fast-paced world, in today's digital age, embark, journey (for non-travel), crucial, pivotal, vibrant, bustling, meticulous, intricate, comprehensive (when not literal), holistic, synergy, paradigm, "at the end of the day", "it's worth noting", "it's important to note", "let's dive in", "dive deep", "in conclusion", "in summary", "whether you're X or Y", "look no further", "take it to the next level".

**Banned structures**
- "It's not just X, it's Y" / "not only X but also Y" used for drama
- Rule-of-three lists used by habit ("fast, simple, and secure")
- Rhetorical questions as openers ("Ever wondered...?")
- Every sentence the same length and rhythm
- A summary paragraph that repeats what was just said
- Hedging stacks ("may potentially help to possibly")
- Vague claims with no fact behind them

**Do instead**
- Be specific: numbers, names, places, dates, real outcomes.
- Short sentences, active voice, plain words. Vary sentence length naturally.
- Headlines say what the thing does ("See which areas need you this week"), not slogans ("Empowering the future").
- Buttons say the action ("Save contact", "Start calling"), not "Submit" or "Get started" by default.
- Error messages say what happened and what to do ("That phone number has 9 digits. Local numbers have 10.").
- Empty states explain what will appear and how to start.
- Navigation labels are short nouns people already use ("Contacts", "Campaigns", "Settings").

---

## 9. Production quality bar

Every shipped interface MUST:

- Follow section 5: designed for phone, tablet and desktop; tested at the widths in 5.1; **no horizontal page scrolling** from 320 px up.
- Follow section 6: every major function on its own page with its own URL; settings as its own section; navigation that adapts (collapsible sidebar on desktop, drawer or bottom bar on phones).
- Meet **WCAG 2.2 AA**: keyboard access to everything, visible focus, labelled controls, alt text, correct heading order, screen-reader names, touch targets at least 24 by 24 px (44 by 44 on phones).
- Meet Core Web Vitals "good" thresholds: LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less.
- Handle every state: loading, empty, error, partial data, offline or slow network, very long text, very large numbers.
- Be tested with real-looking data, including long names, local names and languages, and large counts.
- Use consistent tokens everywhere (no one-off colours, sizes or spacings).
- Have no lorem ipsum, placeholder images, fake data or TODO text.
- Follow the Security Standard for anything that touches data (masking, no secrets in the client, safe rendering).

---

## 10. Review: the "made by a person" test

Before shipping, answer honestly:

- [ ] Could this page belong to any other product if the logo were swapped? If yes, it is not designed yet.
- [ ] Can every font, colour and layout choice be explained in one sentence?
- [ ] Is there a signature element that makes it recognisable?
- [ ] Squint at the screen: is the most important thing the most visible?
- [ ] Does each page look like what it is for, or are they all the same template?
- [ ] Checked at 320, 390, 768, 1024 and 1440 px: no sideways scrolling, nothing clipped, nothing important hidden?
- [ ] Does the navigation work by mouse, touch and keyboard on every size (sidebar collapse, drawer, back)?
- [ ] Are tables, charts and KPIs readable and exact on a phone?
- [ ] Are any banned visual defaults (section 3) present?
- [ ] Does any copy contain em dashes, banned words or banned structures (section 8)?
- [ ] Are all component states covered?
- [ ] Does it pass contrast, keyboard and screen-reader checks?
- [ ] Would a professional designer recognise it as a template? If yes, change it.

---

## 11. Change log

| Version | Change |
|---|---|
| 1.5 | Step 7 in section 2: the full UI/UX design is done and approved in the design tool before coding; design changes go to the design first |
| 1.4 | Sign out now always asks for confirmation; important setting changes added to the confirmation list. Non-negotiable rules collected in `MANDATORY.md` |
| 1.3 | Added section 4.7: confirmations and destructive actions (undo, confirm, type-to-confirm, re-authentication, dialog wording) |
| 1.2 | Added section 2.1: use standard interaction patterns; do not invent patterns or rules to avoid the AI look |
| 1.1 | Added section 5 (responsive and adaptive design: test widths, no horizontal scrolling, show/hide rules, touch details), section 6 (sitemap, pages and sub-pages with URLs, settings as its own section, collapsible sidebar, hamburger drawer and bottom bar rules, page structure) and section 7 (data display: tables, KPIs, charts, formatting). Added data-related banned defaults. Renumbered later sections |
| 1.0 | First version: process, banned visual defaults, foundations, writing rules, production bar, review test |

---

## 12. Sources consulted

Practitioner guidance (blogs, design schools and community tools, not formal research): 925 Studios (AI slop web design guide and design tells), The Fountain Institute (signs a UI was vibe coded), Kosta C. (UI designer's guide to AI defaults), prg.sh (why AI builds the same purple gradient site), Matthew Blode ("you don't have to make AI slop"), the open-source avoid-ai-design and Hallmark audit tools, Anthropic's frontend-design skill (via mirrors), and articles on AI writing tells (em dashes, "not just X, it's Y", overused vocabulary). Accessibility and performance thresholds follow WCAG 2.2 and Google's Core Web Vitals. Navigation, responsive and data-display rules follow established practice from WAI-ARIA Authoring Practices (dialog and disclosure patterns) and common data-visualisation guidance.
