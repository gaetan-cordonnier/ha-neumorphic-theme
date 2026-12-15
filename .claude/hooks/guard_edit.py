#!/usr/bin/env python3
"""PreToolUse (Edit|Write|MultiEdit) : interdit l'édition manuelle du YAML généré."""
import json
import sys

data = json.load(sys.stdin)
path = (data.get("tool_input") or {}).get("file_path", "")
if path.replace("\\", "/").endswith("themes/neumorphic.yaml"):
    print(
        "themes/neumorphic.yaml est généré. Modifier scripts/build_themes.py "
        "puis lancer python3 scripts/build_themes.py.",
        file=sys.stderr,
    )
    sys.exit(2)
