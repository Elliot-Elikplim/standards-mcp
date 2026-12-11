# Pre-ship Checklist

Use before every release, pull request or design hand-off. Full rules: `SECURITY_STANDARD.md` and `DESIGN_STANDARD.md`.

## Engineering (before and after the work)

Full rules: `ENGINEERING_STANDARD.md`.

- [ ] Work brief written before code; architecture type (A static, B full-stack, C one backend, D separate services) chosen and recorded
- [ ] One source of truth for data; clients use the API, never another component's database
- [ ] Industry-standard patterns used; no invented rules, patterns or tricks; deviations written down
- [ ] Work done on a branch, never on `main`; merged through a pull request with passing checks and owner review; `main` protected (no direct or force pushes); releases tagged; bad changes undone with a revert PR
- [ ] Repository root clean; no temp files, logs, old copies, data dumps or secrets; formatter and linter pass
- [ ] Public code documented (what, inputs, outputs, errors); comments explain why; no commented-out code
- [ ] System docs present and current (README, architecture, setup, deployment, operations, data model, security, API, decisions, handover, changelog)
- [ ] Handover test: setup, tests and staging deploy possible within one working day from the docs alone
- [ ] Documentation concise and professional; no em dashes or AI phrasing (`check_copy` run)
- [ ] If the client supplied standards: their design and system documents adopted; security compared in `docs/SECURITY_COMPARISON.md` with the stronger control adopted each time; weaker client choices only with written risk acceptance

## Security

- [ ] Threat model (STRIDE) updated; data classified by tier
- [ ] Every endpoint checks authorization on the server, including object-level access
- [ ] Permission tests cover every role, including denied cases
- [ ] All inputs validated on the server; every number and string bounded; values refused, not clamped
- [ ] Database constraints back up the validation
- [ ] Parameterised queries only; no user data rendered as HTML
- [ ] No secrets in code, git, logs, prompts or client bundles; exposed secrets rotated
- [ ] Sensitive fields encrypted and masked; reveals audited
- [ ] Rate limits, body size caps and pagination limits on new endpoints
- [ ] Errors generic to users, detailed in server logs; the system fails closed; timeouts set
- [ ] Audit log entries for security-relevant actions
- [ ] New packages verified to exist and be the intended package; dependency audit clean
- [ ] AI-written code reviewed for insecure shortcuts
- [ ] Security headers set (web)
- [ ] Hostile-input tests and negative controls pass
- [ ] Unverified items and known limitations written down

## Design

- [ ] Design brief written: users, three-word personality, references, signature element
- [ ] Full UI/UX designed in a design tool the agent can use over MCP before coding: every page at phone, tablet and desktop, flows, states, confirmations, tokens and components; approved by the owner; recorded in `docs/DESIGN.md`; later design changes made in the design first
- [ ] Tokens defined first; no one-off colours, sizes or spacing
- [ ] No banned visual defaults (purple gradients, gradient text, glow, centered hero plus three cards, emoji icons, default component look, default fonts)
- [ ] Every font, colour and layout choice can be explained
- [ ] All component states designed: hover, focus, active, disabled, loading, empty, error, success
- [ ] Confirmations match the risk: Undo for routine actions, a specific dialog ("Delete 3 contacts?" with "Delete contacts" / "Cancel") for irreversible or high-impact ones, type-to-confirm for severe ones, re-authentication for security changes; sign out always confirmed ("Sign out?" with Sign out / Cancel)
- [ ] Sitemap drawn; every major function has its own page and URL; sections with parts have sub-pages; settings is its own section
- [ ] Each page is designed for its own job, not the same template with a new title
- [ ] Desktop: collapsible sidebar (icon rail) for apps; phone: hamburger drawer or bottom tab bar; drawers trap focus, close on Escape and route change
- [ ] Tested at 320, 390, 768, 1024 and 1440 px; no horizontal page scroll; nothing clipped; primary actions never hidden
- [ ] Hidden elements truly hidden (not focusable); visible elements fully visible (not under sticky bars or the keyboard)
- [ ] Touch targets 44 px on phones; hover actions also work by tap and keyboard; inputs 16 px text
- [ ] Data: tables align numbers and scroll inside their container or become cards on phones; KPIs show period and comparison; charts labelled, sourced, readable on phones
- [ ] WCAG 2.2 AA: contrast, keyboard, focus, labels, screen-reader names
- [ ] Core Web Vitals good: LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less
- [ ] Tested with real-looking data (long local names, big numbers)
- [ ] Copy: no em dashes, banned words or banned structures (run `check_copy`)
- [ ] No lorem ipsum, fake logos, fake testimonials, fake statistics
- [ ] Passes the "made by a person" test

## Experience (performance, data loading, retention)

Full rules: `EXPERIENCE_STANDARD.md`.

- [ ] p75 on a mid-range phone and slow network: LCP 2.5 s, INP 200 ms, CLS 0.1, TTFB 0.8 s; feedback within 100 ms
- [ ] JS, image and font budgets met; heavy parts loaded on demand; budgets checked automatically
- [ ] No security control or design element slows the system; costly ones redesigned, never removed
- [ ] CDN or long caching for hashed static assets; personal data never cached publicly; security headers kept
- [ ] Every growable list paginated on the server with a maximum page size; cursor pagination for large or changing data
- [ ] Long lists virtualised; charts get aggregated data; no "load everything and filter in the browser"
- [ ] Search debounced and previous request cancelled; requests deduplicated, cached, with timeouts
- [ ] Error boundaries per section; partial data renders; long work runs as background jobs with progress
- [ ] Loading states match the wait (none, subtle, skeleton, progress); no layout shift
- [ ] Value clear within 10 seconds; useful empty states; key success moment and endings designed
- [ ] State, filters and drafts remembered; undo and autosave where work can be lost
- [ ] No deceptive patterns (roach motel, confirmshaming, fake urgency, pre-ticked consent, nagging)
