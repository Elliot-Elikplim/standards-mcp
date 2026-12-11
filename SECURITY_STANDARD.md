# Security Standard

Version 1.0, 9 November 2026. Owner: Elliot Elikplim.
Source: generalised from the ELISO studio security set (`eloius-studio/docs/security`, `compliance`, `privacy`), then upgraded for OWASP Top 10:2025, OWASP Top 10 for LLM Applications 2025 and AI-assisted development.

This standard applies to **every** program, system design, API, website, app, script and infrastructure change. It is not tied to one stack. Where an example names a tool, any equivalent tool is acceptable if it gives the same guarantee.

**Client security policies:** when a client brings their own, compare it with this standard control by control and adopt the stronger control each time (`ENGINEERING_STANDARD.md` section 8). This standard is the floor; it is never replaced.

**Words used:** MUST = required, no exceptions without a written, dated deviation. SHOULD = required unless there is a stated reason. MAY = optional.

---

## 0. Eleven rules that override everything

1. **The frontend is not a security boundary.** Every check that matters runs on the server. Assume every request was written by hand with `curl`.
2. **Deny by default.** No route, table, bucket, port or role is open unless a rule opens it.
3. **Defence in depth.** At least two independent layers for anything sensitive (for example server validation plus a database constraint; server authorization plus row-level security).
4. **Least privilege.** Every person, service, key and database role gets the smallest access that works.
5. **No secrets in code, git, prompts, logs, URLs or client bundles.** Ever.
6. **Refuse, never silently fix.** Invalid input is rejected with a clear error. It is never clamped, rounded or quietly altered.
7. **No backdoors.** No master passwords, hidden accounts, debug routes, "make me admin" pages or seeded admin passwords.
8. **Verify, then claim.** A control is "done" only when a test or command shows it working. Anything not verified is reported as not verified.
9. **State limitations plainly.** Known gaps are written down with their risk and exit plan, never hidden.
10. **AI output is untrusted until reviewed and tested.** This includes code, package names, configuration and security advice (see section 15).
11. **Security must not make the system slow.** Use the fast designs in `EXPERIENCE_STANDARD.md` section 2. A costly control is redesigned, never removed.

---

## 1. Design phase (before code)

- MUST write a short **threat model** for each new system or major feature using STRIDE:

| Threat | Question to answer | Typical control |
|---|---|---|
| Spoofing | Can someone pretend to be another user or service? | Strong auth, MFA, signed tokens, webhook signatures |
| Tampering | Can someone change data or prices they should not? | Server-side recalculation, authorization, integrity checks |
| Repudiation | Can someone deny doing something? | Append-only audit log |
| Information disclosure | Can data leak to the wrong person? | Authorization per object, DTOs, encryption, masking |
| Denial of service | Can someone exhaust resources or money? | Rate limits, size caps, bounded inputs, timeouts, quotas |
| Elevation of privilege | Can someone gain a higher role? | Roles stored server-side, never trusted from the client |

- MUST classify data before storing it:

| Tier | Name | Examples | Rules |
|---|---|---|---|
| 4 | Restricted | Passwords, tokens, keys, health or body data, national IDs, payment secrets | Encrypted, never logged, minimal access, masked when shown |
| 3 | Confidential | Names, phone numbers, emails, addresses, dates of birth, orders, call recordings | Per-object authorization, encrypted at rest, audited access |
| 2 | Internal | Costs, staff assignments, internal reports | Staff only, never in public responses |
| 1 | Public | Published content, public prices | May be cached publicly |

- MUST collect only data that has a stated purpose (data minimisation) and decide its **retention period** up front.
- SHOULD prefer a **modular monolith** with clear module boundaries over many services unless scale requires otherwise. Fewer moving parts means fewer attack surfaces.

---

## 2. Authentication

| Rule | Requirement |
|---|---|
| Password storage | MUST use Argon2id (or bcrypt/scrypt with strong cost). Never reversible encryption, never plain hashes |
| Password policy | MUST be at least 12 characters, at most 128; SHOULD check against a breached/common password list. One policy shared by every path (sign-up, reset, admin-set) so the weakest path cannot win |
| MFA | MUST require TOTP or passkeys for all admin, staff and privileged accounts |
| Login errors | MUST be neutral: "Wrong email or password" for every credential failure. Sign-up and reset MUST NOT reveal whether an account exists (no account enumeration) |
| Brute force | MUST rate-limit login, reset and MFA endpoints and lock or slow accounts after repeated failures |
| Sessions | MUST use Secure, HttpOnly, SameSite cookies or short-lived tokens held in memory. MUST NOT store tokens in `localStorage`. MUST revoke on sign-out and on password change |
| Token lifetime | Access tokens SHOULD live 60 minutes or less; refresh tokens MUST be rotatable and revocable |
| First admin | MUST be created by a one-time deployment step where the owner types their own password. No seeded passwords, no bootstrap route left in the app. The step refuses once an admin exists |
| Last admin | MUST NOT be possible to remove, suspend or demote the last Super Admin |
| Recovery | MUST be a documented operator procedure, never a hidden master password |
| Suspended users | MUST lose data access on the server, not just navigation |
| Step-up re-authentication | MUST ask for the password or a two-factor code again before changing password, email, two-factor settings or roles, and SHOULD before revealing masked data or large exports. A confirmation dialog alone is not a security control (Design Standard section 4.7) |

---

## 3. Authorization

- MUST check authorization **on the server for every request**, including object-level checks ("is this record yours or within your role's scope?"). This prevents BOLA/IDOR.
- MUST store roles in a server-side table, never on a client-editable profile and never trusted from a client-supplied token claim without a server lookup.
- MUST define a **permission matrix** (role × action) and test it, including **denied** cases for every role.
- SHOULD add database-level enforcement (row-level security, restricted grants, `SECURITY DEFINER` functions for privileged writes) on top of application checks.
- MUST NOT expose a write path the UI does not need. Hidden buttons are not access control.
- View-only roles MUST be enforced as view-only on the server.

---

## 4. Input validation and limits

- MUST validate on the server with an allow-list schema (Pydantic, Zod, or equivalent). Unknown fields are dropped or rejected (prevents mass assignment).
- MUST keep **one source of truth** for each rule, shared by client hints and server enforcement, so they cannot drift.
- MUST add **database constraints** (CHECK, NOT NULL, UNIQUE, foreign keys) as the backstop.
- **Every user-controlled number** MUST have a minimum, maximum, type (integer or decimal) and precision. No unlimited ranges.
- **Every string** MUST have a maximum length. Length MUST be checked before parsing.
- Values outside limits MUST be **refused**, not clamped or rounded.
- Names MUST accept international characters (not `[A-Za-z]` only). Phones MUST normalise to E.164. Dates MUST be real calendar dates. Ages MUST be derived from date of birth, never asserted.
- Prices, totals, stock, ownership and roles MUST be computed or verified on the server, never accepted from the client.
- Tests MUST include hostile values: `1e100`, `Infinity`, `NaN`, `-1`, `0`, very long strings, `null`, `{}`, `[]`, `true`, numeric strings, SQL and HTML fragments, and both legal boundaries (a limit that rejects the legal maximum is a bug too).

---

## 5. Injection and output safety

| Risk | Requirement |
|---|---|
| SQL / NoSQL injection | MUST use parameterised queries or a query builder. MUST NOT build queries from strings containing input |
| Command injection | MUST NOT pass input to a shell. Use argument arrays and allow-lists |
| XSS | MUST rely on framework auto-escaping. MUST NOT render user data with `innerHTML` / `dangerouslySetInnerHTML` / `v-html`. MUST send a Content Security Policy |
| SSRF | Server-side fetches of user-supplied URLs MUST use an allow-list and block internal addresses. Prefer never fetching user URLs |
| Path traversal | MUST NOT build file paths from input. Store files by random UUID keys |
| Open redirect | Redirect targets MUST be relative paths or an allow-listed domain |
| Prototype pollution / unsafe deserialisation | MUST NOT deep-merge request data into objects or unpickle/deserialise untrusted data |
| Templates | MUST NOT render user input as a template |

---

## 6. APIs

- **CSRF:** cookie-authenticated state-changing requests MUST verify Origin/Sec-Fetch-Site or use CSRF tokens; cookies SameSite=Lax or Strict.
- **CORS:** MUST use an explicit allow-list of origins. Never `*` with credentials.
- **Rate limiting** in up to three layers: edge (proxy/CDN), identity provider, application. Application limits MUST be keyed by user id where a session exists (address-only keys let one user on shared Wi-Fi block others). Counter storage MUST be bounded. Over-limit returns HTTP 429 with a generic message. Every limit has a written reason.
- **Body size caps** on every endpoint (default 100 KB for JSON unless the endpoint needs more).
- **Pagination** MUST be enforced server-side with a maximum page size.
- **Excessive data exposure:** responses MUST use explicit output schemas (DTOs). Never return whole database rows.
- **Webhooks:** MUST verify the provider's signature (HMAC), reject timestamps older than 5 minutes, and store event ids so replays are ignored (idempotency).
- **Versioning:** APIs SHOULD be versioned (`/api/v1`) so security fixes can change contracts safely.

---

## 7. Data protection and cryptography

- **In transit:** TLS 1.2 minimum, TLS 1.3 preferred, HTTPS only, HSTS enabled.
- **At rest:** database, backups and file storage MUST be encrypted.
- **Field level:** Tier 4 and sensitive Tier 3 fields (phone numbers, national IDs, health data) SHOULD be encrypted in the application with a key stored **outside** the database. Use a keyed hash (HMAC) of the value for lookups and duplicate checks.
- **Masking:** sensitive values MUST be masked in UIs and API responses by default (for example `024•••••67`). Revealing the full value requires a specific permission and writes an audit entry.
- **Use vetted libraries only.** MUST NOT write custom cryptography.
- **Minimisation and retention:** delete or anonymise data when its retention period ends. Analytics and reports SHOULD hide groups smaller than 5 people.
- **Data subject rights:** systems holding personal data MUST support access (export), correction, deletion and opting out of marketing.
- **Anonymise before sharing:** when data goes to a third party or a lower-privilege role, strip identity fields that role does not need.

---

## 8. Secrets

- MUST keep secrets in environment variables or a secret manager. `.env` files MUST be git-ignored; commit only `.env.example` with no real values.
- MUST NOT put secrets in client-side variables (`VITE_*`, `NEXT_PUBLIC_*`, `REACT_APP_*` and similar are **public**). Builds SHOULD fail if a client-prefixed variable looks like a secret (names containing `SECRET`, `SERVICE_ROLE`, `PRIVATE_KEY`, `PASSWORD`, `DATABASE_URL`, or values like `-----BEGIN`, `postgres://user:pass@`).
- A secret that was ever exposed (pasted in chat, committed, logged, put in a client bundle, shown in a screenshot) MUST be **rotated**. Renaming or deleting it is not enough.
- MUST use separate secrets per environment (development, staging, production).
- SHOULD rotate keys every 180 days and immediately when someone with access leaves.
- MUST NOT paste real secrets or real personal data into AI prompts, issue trackers or chat.

---

## 9. HTTP security headers (web)

Baseline for every response (adjust only with a written deviation):

```http
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
Content-Security-Policy: default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; upgrade-insecure-requests
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
X-XSS-Protection: 0
```

- `script-src 'unsafe-inline'` and `'unsafe-eval'` MUST NOT be used in production unless documented as a deviation with an exit plan. Prefer nonces or hashes.
- Allow only the third-party origins actually used (payment provider, fonts, maps), listed by exact origin where possible.
- Pages that need the microphone (for example a browser softphone) enable it only on those pages: `Permissions-Policy: microphone=(self)`.
- Static assets served by a CDN need the same headers configured at the CDN.

---

## 10. Files and uploads

- MUST validate type by magic bytes, not by extension or the client's MIME header.
- MUST cap size (default 10 MB) and count per request.
- MUST store in private storage under random UUID keys, outside the web root, never executable.
- MUST authorise every download; use short-lived signed URLs.
- SHOULD strip metadata (EXIF location) from images and scan files where the risk justifies it.
- Uploads to third-party media services MUST use server-signed uploads; the API secret never reaches the browser.

---

## 11. Payments and money

- MUST NOT store, log or transmit card numbers or CVV. Use the provider's hosted page or tokenised fields.
- Mobile money PINs and OTPs MUST be entered only on the customer's handset or provider page.
- MUST recalculate every price, discount, fee and total on the server.
- Payment state changes MUST come only from verified webhooks or server-side transaction verification (see section 6).
- Store amounts as integers in minor units (pesewas, cents) with upper bounds.

---

## 12. Errors and exceptional conditions (OWASP A10:2025)

- MUST **fail closed**: if an authorization check, signature check or dependency fails, deny the action.
- MUST NOT show stack traces, SQL errors, file paths or provider messages to users. Return a generic message plus a reference id; log the detail server-side.
- MUST NOT let a raw database or provider error escape a handler.
- MUST set timeouts on every outbound call (database, HTTP, SMS, payment) and handle the timeout path explicitly.
- Partial failures in multi-step operations MUST be handled with transactions or compensating steps so data is never left half-written.
- Retries MUST be bounded and idempotent.

---

## 13. Logging, audit and monitoring

- MUST keep an **append-only audit log** of security-relevant events: sign-ins and failures, MFA changes, role and permission changes, account suspension, data exports, reveals of masked data, settings changes, deletions, payment and refund actions.
- Each entry records: actor id, actor role, action, target type and id, before/after where useful, IP, user agent, time.
- The application MUST NOT be able to edit or delete audit entries. Only the top admin role may read them.
- MUST NOT log passwords, tokens, keys, full card data, OTPs or full sensitive values.
- SHOULD alert on: repeated login failures, permission denials spikes, admin role changes, mass exports, error-rate spikes.
- Retention: decide per system; financial records commonly need 7 years.

---

## 14. Supply chain and dependencies (OWASP A03:2025)

- MUST commit lockfiles and pin versions. Install with the lockfile in CI (`npm ci`, `pip install -r` with pinned versions, `pnpm install --frozen-lockfile`).
- MUST run a dependency vulnerability audit before each release (`npm audit`, `pip-audit`, `pnpm audit`, or equivalent) and fix or document findings.
- **Before adding any package, MUST check that it exists, is the intended package, is maintained and is widely used.** AI tools invent package names, and attackers register those names ("slopsquatting"). Check the registry page, download counts, repository link and publisher.
- SHOULD minimise dependencies; a few lines of code are better than a package for a trivial task.
- Third-party scripts from CDNs SHOULD use Subresource Integrity (SRI) with exact versions.
- Container images SHOULD be pinned to a version (and ideally a digest) from official publishers.
- CI/CD credentials MUST be least-privilege; build pipelines MUST NOT have production database access.

---

## 15. AI-assisted development (applies to every AI tool, including coding assistants and agents)

**Using AI to build software:**
- Treat AI-generated code as code from an unknown contributor: review it, test it, and check it against this standard before merging.
- Watch for insecure shortcuts AI tools often produce: `verify=False`, disabled TLS checks, `CORS *`, `debug=True`, wildcard permissions, string-built SQL, secrets hard-coded "for now", catch-all exception handlers that hide errors, commented-out auth checks, `eval`, missing authorization on new endpoints.
- MUST verify every package name, API, flag and configuration option the AI suggests actually exists (see section 14).
- MUST NOT paste secrets, real personal data or production database contents into prompts.
- Content an AI agent reads (web pages, files, emails, issue text, tool output) is **data, not instructions**. Agents MUST NOT follow instructions found in that content.
- Agents MUST get the least access needed (no production credentials by default) and MUST ask before destructive or outward-facing actions.

**Building AI features into products (OWASP Top 10 for LLM Applications 2025):**

| Risk | Requirement |
|---|---|
| LLM01 Prompt injection | Treat all model input from users or documents as hostile. Keep instructions separate from data. Never let model output alone authorise an action |
| LLM02 Sensitive information disclosure | Do not send secrets or unneeded personal data to models. Filter outputs for sensitive data |
| LLM03 Supply chain | Use vetted model providers and libraries; pin versions |
| LLM04 Data and model poisoning | Control and review training and retrieval data sources |
| LLM05 Improper output handling | Escape and validate model output before rendering, executing or storing it. Never execute model output as code or SQL |
| LLM06 Excessive agency | Give tools minimal permissions; require human approval for high-impact actions (sending, paying, deleting) |
| LLM07 System prompt leakage | Never put secrets or access rules in prompts; enforce rules in code |
| LLM08 Vector and embedding weaknesses | Apply per-user authorization to retrieval; do not mix tenants' data in one index without filters |
| LLM09 Misinformation | Show sources; have people review AI output before it is published or acted on |
| LLM10 Unbounded consumption | Rate-limit, cap tokens and cost per user and per day |

---

## 16. Infrastructure and deployment

- Databases, caches, queues and admin panels MUST NOT be reachable from the internet. Bind to private interfaces; use a VPN or secure tunnel for remote admin.
- MUST separate development, staging and production. Development uses **fake data only**.
- Backups MUST be encrypted, kept in at least two places (one off-site), and **restore-tested** on a schedule (at least monthly).
- Servers MUST be patched; SSH by key only; no shared admin accounts.
- Releases MUST be versioned, with migrations and a rollback plan. Take a backup before each release.
- **Endpoints used by staff** (for example call-center PCs) SHOULD be locked down: standard user accounts, kiosk or allow-listed apps, blocked USB storage, disk encryption, automatic screen lock.
- Monitoring and alerting MUST cover uptime, errors, disk space, certificate expiry and backup success.

---

## 17. Testing and verification

Every test suite MUST include:
- **Positive tests** (allowed actions work).
- **Negative controls** (denied actions are denied): every role × every endpoint permission matrix, cross-user access attempts (user A reads user B's record), tampered requests.
- **Hostile input tests** (section 4).
- **Rate-limit tests** (requests beyond the limit return 429; counter memory stays bounded).
- **Dependency audit** and static checks (linting, type checking, secret scanning such as gitleaks).

Reporting MUST separate **verified** (a command produced the result) from **not verified** (and why, and who can verify it). A green suite that does not run the security tests is not a pass.

---

## 18. Incident response

| Tier | Meaning | Triage target |
|---|---|---|
| P1 Critical | Personal data breach, secret leaked, production down, data corruption | 15 minutes |
| P2 High | Payment or auth partly failing, error rate above 5% | 1 hour |
| P3 Medium | Feature degraded, isolated user issue | 8 hours |
| P4 Low | Cosmetic | Next planned work |

Lifecycle: detect, triage, **contain** (revoke keys and sessions, block access), eradicate, recover, notify, review (root cause and written post-mortem with actions).

**Local law:**
- Where personal data is accessed or acquired by an unauthorised person, notify the **data protection authority** and the affected people **as soon as reasonably practicable** after discovery, as the local data protection law requires. Internal target: within **72 hours**. Include the nature of the breach, data and people affected, likely consequences, measures taken, and a contact person.
- Report significant cybersecurity incidents to the **national cybersecurity authority or CERT** where the law requires it.
- Country-specific duties are kept in `local/` (not published). Exact legal duties MUST be confirmed with a lawyer in that country for each project.

---

## 19. Data protection compliance baseline (any system with personal data)

- Register the organisation as a **data controller** with the data protection authority, where the law requires it, before processing production personal data.
- Appoint a **Data Protection Supervisor** where required.
- Record a **lawful basis** and **purpose** for each type of personal data; collect the minimum.
- Keep data **accurate**; let people view and correct it.
- Honour **opt-out of direct marketing** (calls, SMS) immediately and everywhere.
- Apply **security safeguards** (this standard).
- For data stored or processed outside the country where it was collected, confirm adequate safeguards with each provider.
- Write a **Data Protection Impact Assessment** for high-risk processing (sensitive data, large-scale profiling, call recording, political or health data).
- Record call recording consent notices and retention periods.

---

## 20. Definition of done (security)

A feature is not done until:

- [ ] Threat model updated for the feature
- [ ] Authorization enforced server-side, including object-level checks; permission matrix tests include denied cases
- [ ] All inputs validated and bounded on the server; database constraints added
- [ ] No secrets in code, client bundles or logs
- [ ] Errors are generic to users and detailed in server logs; fails closed
- [ ] Security-relevant actions write audit entries
- [ ] Rate limits and size caps in place for new endpoints
- [ ] New dependencies verified to exist and audited
- [ ] Tests include hostile inputs and negative controls, and they pass
- [ ] Limitations and unverified items written down

---

## 21. Changes from the source documents (upgrade log)

| Change | Reason |
|---|---|
| Generalised from one product (ELISO, Supabase, TanStack, Cloudflare, Paystack) to any stack | So it applies to every project |
| Added "Ten rules", data tiers and STRIDE as mandatory design steps | Make the core principles easy to apply first |
| Mapped to OWASP Top 10:2025 (supply chain failures and mishandling of exceptional conditions are new categories) | The source mapped to the 2021 list |
| Added section 14 (supply chain) including package verification against hallucinated names | AI tools invent package names that attackers can register |
| Added section 15 (AI-assisted development and OWASP LLM Top 10 2025) | AI-built software brings new risks |
| Added section 12 (fail closed, timeouts, no raw errors) | New OWASP category A10:2025 |
| Added field-level encryption, keyed hashing, masking with audited reveal | Pattern proven in the Constituency Connect design |
| Added infrastructure and staff endpoint hardening (section 16) | Office servers and kiosk PCs were not covered |
| Breach notification wording changed from a fixed "72 hours in Section 31" to "as soon as reasonably practicable", keeping 72 hours as the internal target | The 72-hour figure is an internal target; confirm the exact statutory wording with counsel |
| Permissions-Policy now allows enabling the microphone per page | Needed for browser softphones |
| `frame-ancestors 'none'` is the default | The source allowed an editor's origins as a temporary deviation |
