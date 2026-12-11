# Engineering Standard: Architecture, Repository and Documentation

Version 1.0, 10 November 2026. Owner: Elliot Elikplim.
Works with `SECURITY_STANDARD.md`, `DESIGN_STANDARD.md` and `EXPERIENCE_STANDARD.md`.

---

## 1. Decide before building

No code is written until a short **work brief** exists in the repository (`docs/BRIEF.md` or the first decision record). It answers:

1. What the product does, for whom, and on which devices.
2. **Which architecture type** it is (section 2), and why.
3. The main data it holds and its classification (Security Standard section 1).
4. The design brief (Design Standard section 2).
5. What "done" means for the first release.

The brief is one or two pages. It is updated when a decision changes.

**Production pipeline.** Every build with an interface follows this order, and no step is skipped:

1. Work brief and architecture choice (this section and section 2).
2. **Full UI/UX design in a design tool** the AI agent can work in over MCP (for example Penpot, Figma or Pencil), covering every page at phone, tablet and desktop sizes, the flows, states and confirmations (`MANDATORY.md` section 3).
3. **Owner approval** of the design.
4. Code, on branches with pull requests (section 4.3), following the approved design.
5. Review against `CHECKLIST.md`, then merge and release.

When the design changes later, the design is updated first and the code follows. The design tool, project and file are recorded in `docs/DESIGN.md`.

---

## 2. Architecture: choose by need

| Type | Use when | Shape |
|---|---|---|
| **A. Static site** | Content that changes rarely: company site, portfolio, documentation, landing pages | Static generation (for example Astro, or Next.js static export). No backend. Forms go to one small server function or a vetted form service |
| **B. Full-stack web app** | One web client, modest data and logic, one team | One full-stack framework with server routes (for example Next.js, Remix, SvelteKit) and one managed database. One deploy |
| **C. System with one backend** | Several clients (web app, phone app, call centre, integrations, automation such as n8n), real business rules, background jobs, sensitive data | **One backend** (a modular monolith) with **one versioned API** and **one database**. Every client and integration talks to that API. Frontends live separately (same repository or not) |
| **D. Separate services** | Only with a proven reason: very different scaling, a separate team, security or compliance isolation, or a different runtime (telephony, machine learning) | Each extra service is justified in a decision record. Default is still type C |

Rules for every type:
- **One source of truth for data.** No client or service reads or writes another's database directly.
- **Business rules live on the server**, once. The frontend may repeat validation for convenience only.
- **The API contract is written down** (OpenAPI for REST, schema for GraphQL) and generated from code where possible, so it cannot drift.
- **Start with the simplest type that fits.** Moving from B to C later is normal; starting at D without a reason is not.

### 2.1 Technology choices
- Prefer mature, widely used, actively maintained tools with long-term support versions. No experimental libraries in production.
- Pin versions; commit lockfiles.
- Every choice that is hard to reverse (framework, database, hosting, authentication approach, architecture type) gets a **decision record**.

### 2.2 Decision records (ADR)
Stored in `docs/decisions/NNNN-short-title.md`, one per decision, never rewritten (a later record supersedes an earlier one). Template:

```markdown
# 0003. Use one backend for all clients

Date: 2026-11-10. Status: accepted.

## Context
What problem or constraint forced a decision.

## Decision
What we chose, in one or two sentences.

## Options considered
The realistic alternatives and why they lost.

## Consequences
What becomes easier, what becomes harder, what we must watch.
```

---

## 3. Industry practice, not invention

AI tools sometimes invent their own rules, patterns or "anti-AI" tricks. That is not allowed.

- Follow **established industry practice** first: platform conventions, WAI-ARIA Authoring Practices, OWASP, the framework's official guidance, and mature design systems (for example Apple Human Interface Guidelines, Material Design, IBM Carbon, GOV.UK Design System) as references.
- **People expect your product to work like the ones they already use** (Jakob's law). Navigation, forms, tables, dialogs, scrolling and gestures behave in the standard way.
- **Distinctiveness comes from the brand**, not from unusual mechanics: typography, colour, imagery, content, tone and one signature element (Design Standard section 2).
- Do not invent: new navigation models, hijacked scrolling, custom scrollbars that break native behaviour, replacements for native form controls without full accessibility, invented gestures, non-standard file layouts, home-made security or cryptography, or rules that appear in none of these standards.
- When these standards say nothing on a topic, use the most widely accepted industry practice and name the source in the code comment, document or decision record.
- Any deliberate deviation from a standard is written down with its reason (decision record or pull request description).

---

## 4. Repository

### 4.1 A clean root
The root holds only what a newcomer needs first:

```
project/
├── README.md            what it is, quick start, links to docs
├── CHANGELOG.md         notable changes per release
├── LICENSE              when applicable
├── .gitignore  .editorconfig  .env.example
├── package.json / pyproject.toml / docker-compose.yml / Makefile   (as the stack needs)
├── docs/                system documentation (section 6)
├── src/  or  backend/ + frontend/  or  apps/ + packages/
├── tests/               (or tests beside the code, one convention per repo)
├── scripts/             developer and maintenance scripts, each with a one-line header
└── deploy/ or infra/    deployment configuration
```

Not allowed in the repository: temporary scripts, logs, screenshots, exported data or real personal data, zip files, old copies (`final_v2`, `backup`, `old`), editor or OS files, build output, secrets. Generated files are not committed (lockfiles are the exception).

### 4.2 Code hygiene
- One naming convention per language, followed everywhere (for example `snake_case` in Python, `camelCase` in TypeScript, `kebab-case` file names in web projects).
- Formatter and linter configured in the repository and run automatically (for example Prettier and ESLint, Ruff), ideally on commit and always in CI.
- No commented-out code and no dead code. Version control keeps history.
- No unused dependencies.
- `TODO` comments include a reason and an issue or owner; they are not left without context.
- Commit messages are short and in the imperative ("Add cursor paging to contacts"), with a body explaining why when it is not obvious.

### 4.3 Branches, pull requests and a protected `main`

`main` is the source of truth. It always works, it can always be deployed, and nobody changes it directly. Every change, however small, reaches `main` through a branch and a pull request. This keeps a clean history, makes every change reviewable, and makes any mistake easy to find and undo.

**Branches**
- Create a branch from an up-to-date `main` for each piece of work, named by type: `feat/contact-import`, `fix/sms-retry`, `docs/handover`, `chore/upgrade-fastapi`, `hotfix/login-lockout`.
- Keep branches short-lived (days, not weeks) and focused on one change. Update them from `main` often to avoid large conflicts.
- Never commit unrelated changes on the same branch.

**Pull requests**
- Open a pull request (PR) from the branch into `main`. The description states what changed, why, how it was tested, and any risk, migration or follow-up.
- The PR must pass all automated checks (tests, lint, type checks, security and dependency scans) before merging.
- Review before merging. On a team, at least one other person approves. Working alone, the owner reviews the diff on GitHub against `CHECKLIST.md` before merging; an AI assistant never approves or merges its own PR without the owner's go-ahead.
- Merge with **squash merge** by default, so `main` gets one clear commit per change; delete the branch after merging.

**Protecting `main` (GitHub branch protection or rulesets)**
- Require a pull request before merging; block direct pushes.
- Require status checks to pass and the branch to be up to date.
- Block force pushes and deletion of `main`.
- Require conversation resolution before merging.
- Teams: require at least one approval; solo projects: require the PR and checks, with zero required approvals.

**Releases and recovery**
- Tag each release on `main` (`v1.4.0`) and record it in `CHANGELOG.md`, so any released version can be rebuilt.
- To undo a bad change, open a PR that **reverts** it (`git revert`). Never rewrite the history of `main`.
- Urgent production fixes use a `hotfix/` branch and a PR like any other change, just reviewed faster.
- Deploy from `main` (or from release tags), never from a feature branch to production.

**AI assistants** create a branch before changing anything, push the branch, open a PR, and stop for the owner to review and merge. They never commit or push to `main`, never force-push, and never merge without approval.

---

## 5. Code documentation

- Every module, public function, class and API endpoint has a short docstring or comment saying **what it does, its inputs and outputs, and the errors it can raise**, when the name alone does not make that clear.
- Comments explain **why**, not what. Explain business rules, security decisions, limits and non-obvious trade-offs right where they are enforced.
- Configuration is documented in `.env.example`, one comment per variable: what it is, an example value (never a real secret), and whether it is required.
- API reference is generated from code (OpenAPI) and kept in sync automatically.
- Documentation changes ship **in the same change** as the code they describe.

---

## 6. System documentation and handover

Someone new must be able to take over the system from the documents alone. Minimum set for type C and D systems (types A and B may combine files):

| File | Contents |
|---|---|
| `README.md` | What it is, who it is for, quick start in five commands or fewer, links to the rest |
| `docs/DESIGN.md` | The design tool, project and files (names and links), the design tokens, and when the design was last approved |
| `docs/ARCHITECTURE.md` | Components and how they connect (one context diagram and one container diagram, C4 style), data flow, technology and why |
| `docs/SETUP.md` | Local development: requirements, install, seed fake data, run, test |
| `docs/DEPLOYMENT.md` | Environments, how to deploy, how to roll back, migrations |
| `docs/OPERATIONS.md` | Runbook: monitoring, backups and restore, rotating secrets, common problems and fixes |
| `docs/DATA_MODEL.md` | Main entities, relationships, sensitive fields, retention |
| `docs/SECURITY.md` | Roles and permissions, data classification, threat model summary, where secrets live (names only), known accepted risks |
| `docs/API.md` | Link to the generated API reference, authentication, versioning, rate limits |
| `docs/decisions/` | Decision records |
| `docs/HANDOVER.md` | Services and accounts the system uses (names, owners, no secrets), who to contact, known issues, next planned work |
| `CHANGELOG.md` | Notable changes per release |

**The handover test:** a competent developer, given only the repository and access, can set up the project, run the tests and deploy to staging within one working day. If not, the documentation is incomplete.

Keep the four kinds of documentation separate (the Diátaxis approach): **tutorials** (learning), **how-to guides** (tasks), **reference** (facts, generated where possible) and **explanation** (why things are the way they are).

---

## 7. Writing documentation

Documentation is written by and for professionals: serious, plain and concise.

- Lead with what the reader needs to do or know. No introductions about the importance of the topic and no closing summaries.
- Write in short paragraphs. Use a list only for real lists: steps in order, options, or settings.
- **Do not turn one feature into a long bullet list.** Describe it in a sentence or a short paragraph: what it does, why it exists, and its important constraints (limits, security, performance). Add detail only where a reader would otherwise get stuck.
- Use exact names, commands, paths, numbers and versions. Commands and code examples are tested.
- Date documents that can go stale.
- Follow the writing rules in Design Standard section 8: **no em dashes**, none of the banned words or structures, no emoji, no marketing tone.
- Run `check_copy` on new documentation before finishing.

---

## 8. Working with a client's own standards

Clients may bring their own design system, brand guidelines, system documentation, coding conventions or security policy. We adopt them and keep our own as the floor.

**Design, brand and system documentation.** The client's documents govern their visual identity, components, tone of voice, architecture and conventions. Our standards fill every gap theirs leave. Our non-negotiables still apply even when the client's documents are silent or weaker: accessibility (WCAG 2.2 AA), responsive layouts with no horizontal page scroll, the performance budget, no deceptive patterns, and documentation that a new developer can take over from. If a client rule conflicts with one of these, raise it with the client in writing and record the outcome in a decision record.

**Security: the stronger control wins.** We never replace our security with the client's. We compare the two control by control and adopt the stronger one in each case, plus anything either side has that the other lacks. The result is recorded in `docs/SECURITY_COMPARISON.md`:

| Control | Ours | Client's | Stronger | Adopted | Notes |
|---|---|---|---|---|---|
| Password minimum length | 12 | 14 | Client | 14 | |
| MFA for admins | Required (TOTP) | Not specified | Ours | TOTP required | Client informed |
| Audit log retention | Per system | 10 years | Client | 10 years | Regulatory |

Rules for the comparison:
- "Stronger" means more protective for people and data, judged against OWASP and the applicable law, not merely longer or stricter-sounding.
- Client legal and regulatory requirements (their jurisdiction, sector rules, contracts) are added in full.
- Where the client wants a weaker control than ours, we keep ours unless the client accepts the risk in writing; the acceptance is stored with the comparison and listed as an accepted risk in `docs/SECURITY.md`.
- The comparison is shared with the client and reviewed whenever either policy changes.

**Order of precedence:** law and regulation, then the stronger security control, then the client's design and system documents, then these standards for everything else.

---

## 9. Compliance (for people and AI assistants)

1. **At the start of a task:** read the relevant sections of the standards; for new projects, write the work brief and state the architecture type (section 2).
2. **During the work:** follow the standards and established industry practice (section 3). Do not invent rules or patterns.
3. **At the end:** report against `CHECKLIST.md`: what was met, what was not, and what was not verified and why. Do not claim a check passed unless it was run.
4. **Deviations** are allowed only with a written reason in a decision record or pull request.
