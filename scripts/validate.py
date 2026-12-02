#!/usr/bin/env python3
"""Dependency-free validation for the 7th Tribe public agent skill."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1]
skill = root / "skills/seventh-tribe-ui-designer/SKILL.md"
plugin_skill = root / "plugins/seventh-tribe-design/skills/seventh-tribe-ui-designer"
text = skill.read_text(encoding="utf-8")
assert text.startswith("---\n"), "Missing YAML frontmatter"
frontmatter = text.split("---", 2)[1]
assert re.search(r"(?m)^name: seventh-tribe-ui-designer$", frontmatter)
assert re.search(r"(?m)^description: .{30,}$", frontmatter)
assert "James Vendi Bitrus" in text
assert "Mandatory preflight" in text
assert "Protected theme invariants" in text
for relative in [
    "references/PROJECT-COMPATIBILITY.md",
    "references/QUALITY-RUBRIC.md",
    "references/REFERENCE-MAP.md",
    "examples/PROMPTS.md",
    "assets/tokens.css",
]:
    original = (skill.parent / relative).read_text(encoding="utf-8")
    plugin = (plugin_skill / relative).read_text(encoding="utf-8")
    assert original == plugin, f"Plugin content out of sync: {relative}"
assert text == (plugin_skill / "SKILL.md").read_text(encoding="utf-8")
css = (skill.parent / "assets/tokens.css").read_text(encoding="utf-8")
assert ".st-skill-surface {" in css, "Missing opt-in fallback scope"
assert not re.search(r"(?m)^\s*(?::root|html|body|\*)\s*\{", css), "Global selector is forbidden"
assert not re.search(r"(?m)^\s*--(?:primary|font-sans)\s*:", css), "Host-token overwrite is forbidden"
for path in [
    ".claude-plugin/marketplace.json",
    ".cursor-plugin/plugin.json",
    "plugins/seventh-tribe-design/.claude-plugin/plugin.json",
]:
    metadata = json.loads((root / path).read_text(encoding="utf-8"))
    assert metadata.get("name"), f"Invalid manifest: {path}"
assert not list(root.rglob("*.webp")), "Public release must not bundle the unreleased Figma screenshots"
assert (root / "LICENSE").read_text(encoding="utf-8").find("James Vendi Bitrus") >= 0
print("PASS: skill, mirrors, manifests, fallback safety, attribution and asset safeguards")
