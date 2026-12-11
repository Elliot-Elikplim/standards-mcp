"""Claude Code SessionStart hook: puts MANDATORY.md into every session's context.

Registered in ~/.claude/settings.json (see README). Prints the JSON that Claude Code
expects; prints nothing (and exits 0) if the file is missing, so a session never fails to start.
"""
import json
import sys
from pathlib import Path

RULES = Path(__file__).resolve().parent.parent / "MANDATORY.md"


def main() -> int:
    try:
        rules = RULES.read_text(encoding="utf-8")
    except OSError:
        return 0
    context = (
        "MANDATORY STANDARDS (from the user's global standards; apply at every step of every task):\n\n"
        + rules
    )
    sys.stdout.write(
        json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context}})
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
