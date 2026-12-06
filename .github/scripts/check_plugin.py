"""Gate for the repo rules in CLAUDE.md that the version check does not cover.

Usage: python3 .github/scripts/check_plugin.py [repo_root]
Prints one line per violation and exits 1 if any.
"""

import json
import re
import sys
from pathlib import Path

MANIFESTS = (".claude-plugin/marketplace.json", "plugins/aizapzap/.claude-plugin/plugin.json")
JSON_FILES = MANIFESTS + ("plugins/aizapzap/.mcp.json",)
GUIDE = "plugins/aizapzap/skills/ajuda/guia"
PAGE_LINES = ("Link:", "Para quem:")
PAGE_HEADINGS = ("Para que serve", "Como usar", "Dúvidas comuns", "Pelo Claude", "English")
DASHES = ("—", "–")


def check(root: Path) -> list[str]:
    errors = []
    for rel in JSON_FILES:
        try:
            data = json.loads((root / rel).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{rel}: invalid JSON ({exc})")
            continue
        if rel in MANIFESTS:
            entries = [data] + list(data.get("plugins", []))
            if any(isinstance(e, dict) and "version" in e for e in entries):
                errors.append(f"{rel}: remove the 'version' key (see CLAUDE.md)")

    for path in sorted((root / "plugins").rglob("*")):
        if path.suffix not in {".md", ".json"}:
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if any(d in line for d in DASHES):
                errors.append(f"{path.relative_to(root)}:{n}: em/en dash is not allowed")

    guide = root / GUIDE
    index = (guide / "index.md").read_text(encoding="utf-8")
    for page in sorted(guide.glob("*.md")):
        if page.name == "index.md":
            continue
        rel = page.relative_to(root)
        lines = page.read_text(encoding="utf-8").splitlines()
        for prefix in PAGE_LINES:
            if not any(line.startswith(prefix) for line in lines):
                errors.append(f"{rel}: missing '{prefix}' line")
        for heading in PAGE_HEADINGS:
            if f"## {heading}" not in lines:
                errors.append(f"{rel}: missing '## {heading}' heading")
        if not re.search(rf"\]\({re.escape(page.name)}\)", index):
            errors.append(f"{rel}: not linked from guia/index.md")
    return errors


if __name__ == "__main__":
    found = check(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    for error in found:
        print(f"::error::{error}")
    sys.exit(1 if found else 0)
