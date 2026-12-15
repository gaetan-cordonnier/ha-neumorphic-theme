#!/usr/bin/env python3
"""PreToolUse (Bash) : avant git commit ou git push, vérifie que le YAML généré est à jour."""
import json
import os
import re
import subprocess
import sys

data = json.load(sys.stdin)
cmd = (data.get("tool_input") or {}).get("command", "")
if not re.search(r"\bgit\s+(commit|push)\b", cmd):
    sys.exit(0)

root = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
r = subprocess.run(
    [sys.executable, "scripts/build_themes.py", "--check"],
    cwd=root, capture_output=True, text=True,
)
if r.returncode != 0:
    print(
        "themes/neumorphic.yaml n'est pas à jour. Lancer python3 scripts/build_themes.py "
        "et l'inclure dans le commit.",
        file=sys.stderr,
    )
    sys.exit(2)

branch = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=root, capture_output=True, text=True).stdout.strip()
is_push = re.search(r"\bgit\s+push\b", cmd)
to_main = branch in ("main", "master") or (is_push and re.search(r"\bmain\b|\bmaster\b", cmd))
if to_main:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": "Branche main : les développements se font sur develop, main ne reçoit que des fonctionnalités testées et validées. Confirmer.",
    }}))
