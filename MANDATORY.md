# Mandatory Rules

Version 1.1, 23 November 2026. Owner: Elliot Elikplim. Source of detail: `SECURITY_STANDARD.md`, `DESIGN_STANDARD.md`, `EXPERIENCE_STANDARD.md`, `ENGINEERING_STANDARD.md`, `CHECKLIST.md` (all in the same folder).

These rules are **not optional**. They apply to every person, AI assistant, IDE agent and tool that builds software, websites, systems, interfaces or documentation for this owner, **at every step**: when starting, when building each page or feature, and before finishing. "I did not read the standards" is never a valid reason for breaking them.

---

## 1. Install the rules in your tool (required before any work)

Every AI assistant or IDE agent must have these rules in its own instruction file, so they apply as a global rule and not only when someone remembers. Before starting work in a project, check that the project's instruction file contains the standards block (get it from the MCP tool `project_rules_block`), and add it if it is missing:

| Tool | File |
|---|---|
| Claude Code | `~/.claude/CLAUDE.md` (global) and `CLAUDE.md` in the project |
| OpenAI Codex, Jules, Amp and other agents that read it | `AGENTS.md` in the project |
| Cursor | `.cursor/rules/standards.mdc` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Windsurf | `.windsurfrules` |
| Gemini CLI | `GEMINI.md` |
| Any other tool | Its own instructions or rules file |

Adding the block is a documentation change: do it on a branch with a pull request like any other change (section 6).

---

## 2. Use the standards at every step

1. **Start:** call `task_requirements` (MCP) or read the relevant sections. For a new project, write the work brief, choose the architecture, then **design the UI/UX in a design tool (section 3) before any code**.
2. **Each page, screen or feature:** check it against the rules in section 4 before moving on, not only at the end.
3. **Finish:** report against `CHECKLIST.md`: met, not met, and not verified with the reason. Never claim a check passed without running it.
4. Where the standards are silent, follow established industry practice. Never invent rules, patterns or "anti-AI" tricks.

---

## 3. Design the UI/UX in a design tool before any code

The full UI/UX design is done in a **design tool** before coding starts. It is one of the most important steps of the production pipeline: brief, architecture, **UI/UX design, owner approval**, then code. No interface is coded from imagination.

**Use a design tool the AI agent can work in over MCP.**
- Any design tool with an MCP server the agent can read from and write to is fine: for example Penpot, Figma or Pencil. Use the one the owner or project already uses; record the choice in `docs/DESIGN.md`.
- Self-hosted Penpot in Docker is one option. If that is the project's tool and it is not running, start it (`docker compose -p penpot -f docker-compose.yaml up -d`, using Penpot's official compose file) rather than skipping the design step.
- Where the tool's MCP server is connected, AI assistants use it to read and create the designs; otherwise they prepare the design in the tool with the owner. If no tool can be reached, stop and tell the owner instead of coding from imagination.

**What the design must contain before coding starts**
- The sitemap and user flows, including sign-in, the main tasks and every confirmation from section 4.
- **Every page and screen** the build includes, each at **phone, tablet and desktop** sizes, with the navigation from section 4 (collapsible sidebar and hamburger drawer for apps; top navigation and hamburger for websites).
- The states that matter: empty, loading, error, success, long and short content, and each confirmation dialog.
- The design tokens (type scale, colours, spacing, radii) and reusable components, built as a library in the design tool and kept in step with the code.
- Real-looking content (names, numbers, local formats), never lorem ipsum.

**Approval and changes**
- The owner reviews and approves the design before coding. The code follows the approved design.
- **When the design changes, change the design first**, then the code, so the design always matches what is built. A change asked for during coding is drawn in the design tool as part of the same change.
- Record the design tool, project and file names (and links) in the project's `docs/DESIGN.md`.
- Small fixes that do not change how a screen looks or works (a typo, a broken link) do not need a new design.

---

## 4. Non-negotiable rules

These must be present in every real build. They are never skipped, simplified away or left for later.

**Navigation and layout**
- Every interface works on phone, tablet and desktop. No horizontal page scrolling at any width from 320 px.
- **Apps, dashboards and admin systems:** a **left sidebar on desktop that collapses to an icon rail** (choice remembered per user), and a **hamburger button that opens a drawer on phones**.
- **Websites:** top navigation on desktop and a **hamburger menu on phones**.
- Drawers and menus: accessible name, focus kept inside while open, close on Escape, overlay tap, link choice and page change.
- Every major function has its own page and URL; settings is its own section with sub-pages.

**Confirmations (people must be able to change their mind)**
- **Sign out asks for confirmation:** "Sign out?" with **Sign out** and **Cancel**.
- **Delete** of anything asks for confirmation ("Delete 3 contacts?" with **Delete contacts** and **Cancel**); permanent or bulk deletes say they cannot be undone; deleting an account, project or all data requires typing its name.
- **Sensitive changes** ask for confirmation: changing roles, permissions, important settings, prices or limits; sending messages or calls to many people; publishing; payments; resets.
- **Security changes** (password, email, two-factor, roles) require the password or a two-factor code again.
- Leaving a page with unsaved changes warns before leaving.
- Routine reversible actions use **Undo** instead of a dialog.
- Buttons in a confirmation name the action, never "OK" or "Yes". Focus starts on **Cancel**.

**Data and loading**
- Lists that can grow are paginated on the server; long lists are virtualised; nothing loads a whole table into the browser.
- Loading states match the wait; each page section has its own error state so one failure never breaks the page.

**Security**
- Authorization and validation on the server for every request; every input bounded; no secrets in code, prompts or browser bundles; fail closed; audit sensitive actions.

**Design and writing**
- Standard interaction patterns; no AI-generic look (no purple gradients, gradient text, centered hero plus three cards, emoji icons, untouched component defaults).
- No em dashes and no AI phrasing in any text the user or reader sees, including documentation.

**Engineering**
- No interface is coded before its UI/UX design is approved in the design tool (section 3).
- Never commit to `main`: branch, pull request, checks, owner review and merge.
- Clean repository; code and system documentation kept current.

---

## 5. Do not change what was not asked

- Once the design, layout, navigation, architecture, folder structure or naming is established, **do not change it unless the owner asks**. No silent redesigns, "improvements" or refactors of unrelated parts.
- When the owner asks for a change, make it. **Visual and UI preferences are the owner's call**: colours, fonts, layout, wording and style requests are followed.
- If a requested change would break a non-negotiable rule (section 4), security, accessibility or the law, say so plainly, explain the risk in one or two sentences, and offer a compliant way to get the same result. If the owner still wants it, record the decision (decision record or PR description) and follow the owner's choice unless it is unlawful or exposes people's data.
- Keep each change to what was asked. Report anything else noticed as a suggestion, not as a change already made.

---

## 6. Changing these rules

The rules change only through a pull request to the standards repository (`Elliot-Elikplim/standards-mcp`), reviewed and merged by the owner.
