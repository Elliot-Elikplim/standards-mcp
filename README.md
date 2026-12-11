# Security and Design Standards

Global rules for every project: programming, system design, interfaces and writing.

| File | What it is |
|---|---|
| `MANDATORY.md` | **The non-negotiable rules.** Applied at every step; loaded into every Claude Code session by a hook; must be installed in every AI tool's instruction file |
| `SECURITY_STANDARD.md` | Security rules for any stack (generalised from the ELISO studio docs and upgraded for OWASP 2025, LLM risks and AI-assisted development) |
| `DESIGN_STANDARD.md` | Visual design and writing rules: professional and distinctive, with no AI-generic look or language |
| `EXPERIENCE_STANDARD.md` | Priority order, performance budgets, fast security, CDN, pagination and data loading, loading states, emotional attractiveness and ethical retention |
| `ENGINEERING_STANDARD.md` | Work brief and architecture choice before building, industry practice over invention, clean repository, code and system documentation, handover |
| `CHECKLIST.md` | Short pre-ship checklist for all four |
| `mcp-server/` | MCP server that serves these files to any AI tool and checks copy for AI-writing tells |

## How it is applied

- **Claude Code (all projects):** `~/.claude/CLAUDE.md` tells Claude to follow these standards, and the `standards` MCP server is registered at user scope (`claude mcp list` shows it).
- **Other AI tools** (Claude Desktop, Cursor, Windsurf, VS Code and others that support MCP): add this server to the tool's MCP config (on Windows the interpreter is `mcp-server/.venv/Scripts/python.exe`):

```json
{
  "mcpServers": {
    "standards": {
      "command": "/path/to/standards-mcp/mcp-server/.venv/bin/python",
      "args": ["/path/to/standards-mcp/mcp-server/server.py"]
    }
  }
}
```

- **Tools without MCP:** paste or attach the relevant `.md` file at the start of the session.

## MCP server

| Tool | Use |
|---|---|
| `mandatory_rules()` | The non-negotiable rules. Read first in every session |
| `project_rules_block(tool)` | The standards block for a project's instruction file and where it goes (`claude`, `codex`, `cursor`, `copilot`, `windsurf`, `gemini`) |
| `task_requirements(task_type)` | Mandatory steps for a task: `new_project`, `ui_design` (in a design tool, before coding), `feature`, `ui`, `api_backend`, `documentation`, `repository_cleanup`, `client_standards`. Call it first |
| `list_standards` | What is available |
| `get_standard(name, section?)` | Full standard (`security`, `design`, `experience`, `engineering`, `checklist`) or one section, e.g. `section="Authentication"` |
| `search_standards(query)` | Find every rule that mentions something, e.g. `"webhook"` |
| `check_copy(text)` | Finds em/en dashes, banned words and phrases, "not just X, it's Y" style structures and emoji |

Resources: `standards://security`, `standards://design`, `standards://experience`, `standards://engineering`, `standards://checklist`. Prompt: `apply_standards(task)`.

The server reads the `.md` files on every call, so **editing a standard takes effect immediately**. No restart needed. Changes to `server.py` itself (for example adding a new standard file or new banned words) apply to sessions started after the change.

Reinstall (if the virtual environment is deleted):

```bash
cd standards-mcp/mcp-server
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt    # Windows: .venv/Scripts/python
```

## Making the rules mandatory

- **Claude Code:** `hooks/session_start.py` is registered as a SessionStart hook in `~/.claude/settings.json`, so `MANDATORY.md` is in the context of every session, in every project, from the first message. The global `~/.claude/CLAUDE.md` points to the same rules.
- **Other AI tools:** run `project_rules_block` for the tool and add the block to the file it names (for example `AGENTS.md`, `.cursor/rules/standards.mdc`, `.github/copilot-instructions.md`).
- **Every project:** its instruction file must contain the block; agents check and add it at the start of work.

Hook entry for `~/.claude/settings.json` on another machine (adjust paths):

```json
"hooks": {
  "SessionStart": [
    { "hooks": [ { "type": "command",
      "command": "<path>/mcp-server/.venv/Scripts/python.exe",
      "args": ["<path>/hooks/session_start.py"],
      "timeout": 15 } ] }
  ]
}
```

## Use on another machine

```bash
git clone https://github.com/Elliot-Elikplim/standards-mcp.git
cd standards-mcp/mcp-server
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt     # macOS/Linux: .venv/bin/python
claude mcp add standards --scope user -- "<full path>/mcp-server/.venv/Scripts/python.exe" "<full path>/mcp-server/server.py"
```

Then point that machine's global `CLAUDE.md` at the cloned files. Pull to get updates: `git pull`.

## Updating the standards

1. Edit the `.md` file.
2. Add a line to the upgrade log at the end of `SECURITY_STANDARD.md` (or note the change in `DESIGN_STANDARD.md`).
3. Run `check_copy` on new design-standard text to keep it free of the patterns it bans.
