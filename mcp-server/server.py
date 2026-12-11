"""Standards MCP server.

Serves the Security Standard, Design Standard and Checklist in this folder to any
MCP-capable AI tool, and checks copy for AI-writing tells.

Run (stdio):  <venv python> server.py
The documents are read from disk on every call, so edits apply immediately.
"""
from __future__ import annotations

import re
from pathlib import Path

from mcp.server.fastmcp import FastMCP

ROOT = Path(__file__).resolve().parent.parent
DOCS = {
    "mandatory": ("MANDATORY.md", "Non-negotiable rules that apply at every step: install in your tool, navigation, confirmations, no unrequested changes"),
    "security": ("SECURITY_STANDARD.md", "Security rules for any program, API, system design or infrastructure"),
    "design": ("DESIGN_STANDARD.md", "Visual design and writing rules: professional, distinctive, no AI-generic look or language"),
    "experience": ("EXPERIENCE_STANDARD.md", "Performance budgets, CDN, pagination and data loading, loading states, emotional attractiveness and ethical retention"),
    "engineering": ("ENGINEERING_STANDARD.md", "Architecture choice before building, industry practice over invention, clean repository, code and system documentation, handover"),
    "checklist": ("CHECKLIST.md", "Short pre-ship checklist covering security, design, experience and engineering"),
}

BANNED_WORDS = [
    "delve", "tapestry", "realm", "testament", "underscore", "underscores", "leverage", "leveraging",
    "utilize", "utilise", "robust", "seamless", "seamlessly", "cutting-edge", "state-of-the-art",
    "game-changer", "game changer", "revolutionize", "revolutionise", "unlock", "unleash", "elevate",
    "empower", "empowering", "supercharge", "harness", "ever-evolving", "embark",
    "crucial", "pivotal", "vibrant", "bustling", "meticulous", "meticulously", "intricate",
    "holistic", "synergy", "paradigm",
]
BANNED_PHRASES = [
    "fast-paced world", "in today's digital age", "at the end of the day", "it's worth noting",
    "it is worth noting", "it's important to note", "it is important to note", "let's dive in",
    "dive deep", "deep dive", "in conclusion", "in summary", "look no further",
    "take it to the next level", "navigate the", "whether you're",
    # 'landscape' only as a metaphor; 'portrait and landscape' (orientation) is fine.
    "the landscape", "landscape of", "digital landscape", "business landscape", "evolving landscape",
]
STRUCTURES = [
    (r"\b(it'?s|this is|that'?s)\s+not\s+(just|only|merely)\b[^.]{0,80}?\b(it'?s|but)\b", "'not just X, it's Y' construction"),
    (r"\bnot only\b[^.]{0,80}\bbut also\b", "'not only X but also Y' construction"),
    (r"^(ever wondered|have you ever|what if)\b", "rhetorical question opener"),
]

mcp = FastMCP(
    "standards",
    instructions=(
        "Elliot's global Security, Design, Experience and Engineering standards. THESE RULES ARE "
        "MANDATORY. First call mandatory_rules and follow it at every step. Make sure the project's "
        "instruction file (CLAUDE.md, AGENTS.md, .cursor/rules, copilot-instructions, .windsurfrules, "
        "GEMINI.md) contains the block from project_rules_block; add it if missing. Do not change "
        "established design, structure or architecture unless the owner asks. Design the full UI/UX "
        "in a design tool you can use over MCP (Penpot, Figma, Pencil or another) and get the owner's "
        "approval before any interface code. At the start of any "
        "programming, system design, UI, documentation or copywriting task, call task_requirements "
        "with the task type and follow every step it returns; read the relevant sections with "
        "get_standard. Follow established industry practice; never invent rules or patterns that are "
        "not in the standards. Priority: quality, security, speed and efficiency, then interactiveness; "
        "security and design must not slow the system. Run check_copy on user-facing text and "
        "documentation, and finish with a report against the checklist."
    ),
)


def _read(name: str) -> str:
    if name not in DOCS:
        raise ValueError(f"Unknown standard '{name}'. Use one of: {', '.join(DOCS)}")
    return (ROOT / DOCS[name][0]).read_text(encoding="utf-8")


def _sections(text: str) -> list[tuple[str, str]]:
    """Split markdown into (heading, body) by '## ' headings."""
    parts = re.split(r"(?m)^(## .+)$", text)
    out = [("intro", parts[0])]
    for i in range(1, len(parts), 2):
        out.append((parts[i][3:].strip(), parts[i] + parts[i + 1]))
    return out


@mcp.tool()
def list_standards() -> dict[str, str]:
    """List the available standards and what each covers."""
    return {k: desc for k, (_, desc) in DOCS.items()}


@mcp.tool()
def get_standard(name: str, section: str | None = None) -> str:
    """Return a full standard ('security', 'design' or 'checklist'), or only the section whose
    heading contains `section` (for example section='Authentication' or section='5.')."""
    text = _read(name)
    if not section:
        return text
    hits = [body for head, body in _sections(text) if section.lower() in head.lower()]
    if not hits:
        heads = [h for h, _ in _sections(text) if h != "intro"]
        return f"No section matching '{section}'. Sections:\n- " + "\n- ".join(heads)
    return "\n\n".join(hits)


@mcp.tool()
def search_standards(query: str, max_results: int = 20) -> list[dict[str, str]]:
    """Find lines in all standards that mention `query` (case-insensitive), with their section."""
    q = query.lower().strip()
    if not q:
        return []
    results: list[dict[str, str]] = []
    for name in DOCS:
        for head, body in _sections(_read(name)):
            for line in body.splitlines():
                if q in line.lower() and line.strip():
                    results.append({"standard": name, "section": head, "line": line.strip()})
                    if len(results) >= max(1, min(max_results, 100)):
                        return results
    return results


@mcp.tool()
def check_copy(text: str) -> dict:
    """Check user-facing text for AI-writing tells: em/en dashes, banned words and phrases,
    and banned sentence structures. Returns findings; an empty list means it passed."""
    findings: list[dict[str, str]] = []
    for ch, label in (("\u2014", "em dash"), ("\u2013", "en dash")):
        n = text.count(ch)
        if n:
            findings.append({"type": "punctuation", "issue": f"{n} {label}(es)", "fix": "Use a comma, colon, full stop, parentheses or 'to'."})
    low = text.lower()
    for w in BANNED_WORDS:
        if re.search(rf"\b{re.escape(w)}\b", low):
            findings.append({"type": "word", "issue": w, "fix": "Use a plain, specific word."})
    for p in BANNED_PHRASES:
        if p in low:
            findings.append({"type": "phrase", "issue": p, "fix": "Remove or say the specific thing."})
    for pattern, label in STRUCTURES:
        if re.search(pattern, low, flags=re.MULTILINE):
            findings.append({"type": "structure", "issue": label, "fix": "State the point directly."})
    emoji = re.findall(r"[\U0001F300-\U0001FAFF☀-➿]", text)
    if emoji:
        findings.append({"type": "emoji", "issue": f"{len(emoji)} emoji", "fix": "No emoji in product UI or professional documents."})
    return {"passed": not findings, "findings": findings}


_COMMON_START = [
    "Follow MANDATORY.md at every step (call mandatory_rules). Check the project's instruction file has the standards block (project_rules_block) and add it if missing.",
    "Do not change established design, layout, navigation, architecture, structure or naming unless the owner asks; follow the owner's UI preferences.",
    "Read the relevant sections with get_standard before starting.",
    "Work on a branch from an up-to-date main (feat/, fix/, docs/, chore/, hotfix/); never commit or push to main; finish with a pull request and wait for the owner to review and merge (engineering 4.3).",
    "Follow established industry practice; do not invent rules, patterns or 'anti-AI' tricks (engineering section 3).",
]
_COMMON_END = [
    "Run check_copy on all user-facing text and documentation you wrote.",
    "Report against CHECKLIST.md: met, not met, and not verified (with the reason). Never claim an unrun check passed.",
]
TASKS: dict[str, dict[str, list[str]]] = {
    "new_project": {
        "sections": ["engineering 1", "engineering 2", "engineering 4", "engineering 6", "security 1", "design 2", "experience 0"],
        "steps": [
            "Write the work brief (engineering section 1) before any code.",
            "Choose the architecture type A, B, C or D (engineering section 2) and record it in docs/decisions/0001-*.md.",
            "Write the threat model and data classification (security section 1).",
            "Write the design brief and tokens (design section 2) if there is any interface.",
            "Design the full UI/UX in a design tool you can use over MCP (Penpot, Figma, Pencil or another the project uses) and get the owner's approval BEFORE writing any interface code (MANDATORY 3). Record the tool and file in docs/DESIGN.md.",
            "Set up a clean repository layout, formatter, linter and .env.example (engineering section 4).",
            "Protect main on GitHub: require pull requests and passing checks, block force pushes and deletion (engineering 4.3).",
            "Set the performance budgets (experience section 1).",
        ],
    },
    "feature": {
        "sections": ["security 20", "experience 6", "engineering 5"],
        "steps": [
            "Update the threat model for the feature; enforce authorization and validation on the server.",
            "Paginate any growable list on the server; meet the performance budget.",
            "Document public functions and endpoints; update system docs in the same change.",
            "Add tests, including negative controls and hostile inputs.",
        ],
    },
    "ui": {
        "sections": ["design 2", "design 3", "design 5", "design 6", "design 7", "experience 4", "experience 5"],
        "steps": [
            "Before coding: the screen is designed in the project's design tool (phone, tablet, desktop, states) and approved by the owner. If it is not, design it first. If the request changes the design, update the design first, then the code (MANDATORY 3).",
            "Confirm the design brief and tokens exist; use standard interaction patterns (design 2.1).",
            "Design phone, tablet and desktop; no horizontal page scroll from 320 px (design 5).",
            "Give each major function its own page and URL; collapsible sidebar on desktop, drawer on phones (design 6).",
            "Use loading states that match the wait and error boundaries per section (experience 4).",
            "Confirmations (mandatory): sign out, every delete, role/permission/important setting changes, bulk sends, publishing and payments ask first; type-to-confirm for severe deletes; re-authentication for security changes; Undo for routine reversible actions (design 4.7, MANDATORY 3).",
            "Navigation (mandatory): collapsible sidebar on desktop and hamburger drawer on phones for apps; top nav plus hamburger on phones for websites (MANDATORY 3).",
            "Check every banned visual default (design 3).",
        ],
    },
    "api_backend": {
        "sections": ["security 2", "security 3", "security 4", "security 6", "security 12", "experience 1", "experience 4", "engineering 2", "engineering 5"],
        "steps": [
            "Keep one source of truth: clients use the API, never the database directly (engineering 2).",
            "Authorize every request including object-level checks; bound every input; fail closed.",
            "Paginate lists with a maximum page size; cursor pagination for large data (experience 4.2).",
            "Meet API latency targets (experience 1.3); long work becomes a background job.",
            "Keep the API contract generated (OpenAPI) and documented.",
        ],
    },
    "documentation": {
        "sections": ["engineering 6", "engineering 7", "design 8"],
        "steps": [
            "Use the required documentation set for the architecture type (engineering 6).",
            "Write concisely: short paragraphs, lists only for real lists, no long bullet lists for one feature (engineering 7).",
            "No em dashes, banned words, banned structures or emoji (design 8).",
            "Check the handover test: setup, tests and deploy within one working day from the docs alone.",
        ],
    },
    "ui_design": {
        "sections": ["mandatory 3", "design 2", "design 3", "design 4", "design 5", "design 6", "design 7", "experience 5"],
        "steps": [
            "Use a design tool you can read and write over MCP: the one the project already uses (Penpot, Figma, Pencil or another). If it is self-hosted Penpot and not running, start it with Penpot's official compose file. Never skip to code.",
            "Use the tool's MCP server if it is connected; otherwise prepare the design in the tool with the owner. If no tool can be reached, stop and tell the owner.",
            "Build the token set (type scale, colours, spacing, radii) and a component library in the design tool first.",
            "Draw the sitemap and user flows, including sign-in, the main tasks and every required confirmation.",
            "Design every page and screen at phone, tablet and desktop sizes with the required navigation (apps: collapsible sidebar and hamburger drawer; websites: top nav and hamburger).",
            "Design the states: empty, loading, error, success, long and short content, and each confirmation dialog. Use real-looking content.",
            "Check the design against the banned AI defaults (design 3) and the copy rules (design 8).",
            "Get the owner's approval on the design, then record the tool, project and file in docs/DESIGN.md. Coding starts only after approval.",
        ],
    },
    "client_standards": {
        "sections": ["engineering 8", "security 0", "design 2"],
        "steps": [
            "Read the client's design, system and security documents in full before building.",
            "Adopt the client's design system, brand, architecture and conventions; fill gaps with our standards.",
            "Keep our non-negotiables: WCAG 2.2 AA, responsive with no horizontal scroll, performance budget, no deceptive patterns, handover-ready docs.",
            "Compare security control by control in docs/SECURITY_COMPARISON.md; adopt the stronger control each time plus anything only one side has.",
            "Add the client's legal and regulatory requirements in full.",
            "If the client wants a weaker control, keep ours unless they accept the risk in writing; record it in docs/SECURITY.md.",
            "Share the comparison with the client and record conflicts in decision records.",
        ],
    },
    "repository_cleanup": {
        "sections": ["engineering 4"],
        "steps": [
            "Keep only the allowed files in the root; move or delete stray files (temp scripts, logs, old copies, data dumps).",
            "Remove dead and commented-out code and unused dependencies.",
            "Make sure formatter and linter are configured and pass.",
        ],
    },
}


@mcp.tool()
def task_requirements(task_type: str) -> dict:
    """Mandatory steps and standard sections for a task. Call this at the start of every task.
    task_type: new_project, ui_design, feature, ui, api_backend, documentation, repository_cleanup, client_standards."""
    key = task_type.strip().lower().replace(" ", "_").replace("-", "_")
    if key not in TASKS:
        return {"error": f"Unknown task type '{task_type}'", "valid_types": sorted(TASKS)}
    t = TASKS[key]
    return {
        "task_type": key,
        "read_sections": t["sections"],
        "steps": _COMMON_START + t["steps"] + _COMMON_END,
    }


@mcp.tool()
def mandatory_rules() -> str:
    """The non-negotiable rules. Read these first in every session and apply them at every step."""
    return _read("mandatory")


_TOOL_FILES = {
    "claude": "CLAUDE.md",
    "codex": "AGENTS.md",
    "agents": "AGENTS.md",
    "cursor": ".cursor/rules/standards.mdc",
    "copilot": ".github/copilot-instructions.md",
    "windsurf": ".windsurfrules",
    "gemini": "GEMINI.md",
}


@mcp.tool()
def project_rules_block(tool: str = "claude") -> dict:
    """The standards block to put in a project's AI instruction file, and which file it goes in.
    tool: claude, codex/agents, cursor, copilot, windsurf, gemini. Add it if the file lacks it."""
    key = tool.strip().lower()
    path = _TOOL_FILES.get(key)
    if path is None:
        return {"error": f"Unknown tool '{tool}'", "valid_tools": sorted(_TOOL_FILES)}
    body = (
        "## Mandatory standards\n\n"
        "This project follows Elliot's standards (repository `Elliot-Elikplim/standards-mcp`, "
        "served by the `standards` MCP server). They are mandatory at every step.\n\n"
        "- Read `MANDATORY.md` first (`mandatory_rules`), then call `task_requirements` for each task "
        "and report against `CHECKLIST.md` at the end.\n"
        "- Design the full UI/UX in a design tool the agent can use over MCP (Penpot, Figma, Pencil or "
        "another) and get the owner's approval before writing any interface code; design changes go to "
        "the design first, then the code.\n"
        "- Apps: collapsible sidebar on desktop, hamburger drawer on phones. Websites: top nav on "
        "desktop, hamburger on phones. No horizontal scroll from 320 px.\n"
        "- Confirm sign out, every delete, role, permission and important setting changes, bulk "
        "sends, publishing and payments; re-authenticate for security changes; Undo for routine actions.\n"
        "- Server-side authorization and validation, bounded inputs, no secrets in code or bundles, "
        "server pagination, error state per section.\n"
        "- Never commit to `main`: branch, pull request, owner review.\n"
        "- Do not change established design, structure or architecture unless the owner asks; follow "
        "the owner's UI preferences.\n"
        "- No em dashes and no AI phrasing in any user-facing text or documentation.\n"
    )
    if key == "cursor":
        body = "---\ndescription: Mandatory standards\nalwaysApply: true\n---\n\n" + body
    return {"file": path, "block": body}


@mcp.resource("standards://mandatory")
def mandatory_resource() -> str:
    """The mandatory rules."""
    return _read("mandatory")


@mcp.resource("standards://engineering")
def engineering_resource() -> str:
    """The Engineering Standard (architecture, repository, documentation, handover)."""
    return _read("engineering")


@mcp.resource("standards://security")
def security_resource() -> str:
    """The Security Standard."""
    return _read("security")


@mcp.resource("standards://design")
def design_resource() -> str:
    """The Design Standard."""
    return _read("design")


@mcp.resource("standards://experience")
def experience_resource() -> str:
    """The Experience Standard (performance, data loading, emotional attractiveness)."""
    return _read("experience")


@mcp.resource("standards://checklist")
def checklist_resource() -> str:
    """The pre-ship checklist."""
    return _read("checklist")


@mcp.prompt()
def apply_standards(task: str) -> str:
    """Start a task with both standards loaded."""
    return (
        f"Task: {task}\n\nFollow these standards strictly.\n\n"
        f"=== MANDATORY RULES ===\n{_read('mandatory')}\n\n"
        f"=== SECURITY STANDARD ===\n{_read('security')}\n\n"
        f"=== DESIGN STANDARD ===\n{_read('design')}\n\n"
        f"=== EXPERIENCE STANDARD ===\n{_read('experience')}\n\n"
        f"=== ENGINEERING STANDARD ===\n{_read('engineering')}"
    )


if __name__ == "__main__":
    mcp.run()
