#!/usr/bin/env python3
"""PostToolUse (Edit|Write|MultiEdit) : régénère le thème après modification du générateur."""
import json
import os
import subprocess
import sys

data = json.load(sys.stdin)
path = (data.get("tool_input") or {}).get("file_path", "").replace("\\", "/")
if not path.endswith("scripts/build_themes.py"):
    sys.exit(0)

root = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
r = subprocess.run(
    [sys.executable, "scripts/build_themes.py"], cwd=root, capture_output=True, text=True
)
if r.returncode != 0:
    print(r.stdout + r.stderr, file=sys.stderr)
    sys.exit(2)
print(r.stdout.strip())
