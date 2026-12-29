#!/usr/bin/env python3
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
errors = []

json_paths = [
    root / "skills.sh.json",
    root / ".claude-plugin" / "marketplace.json",
    root / ".cursor-plugin" / "marketplace.json",
    root / "plugins" / "review" / "plugin.json",
    root / "plugins" / "review" / ".cursor-plugin" / "plugin.json",
    root / "plugins" / "writing" / "plugin.json",
    root / "plugins" / "writing" / ".cursor-plugin" / "plugin.json",
    root / "plugins" / "workflow" / "plugin.json",
    root / "plugins" / "workflow" / ".cursor-plugin" / "plugin.json",
]
parsed = {}
for path in json_paths:
    rel = path.relative_to(root)
    if not path.is_file():
        errors.append(f"missing {rel}")
        continue
    try:
        parsed[path] = json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        errors.append(f"{rel}: {exc}")

skill_files = sorted(root.glob("plugins/*/skills/*/SKILL.md"))
if not skill_files:
    errors.append("no skills found")

for skill_md in skill_files:
    rel = skill_md.relative_to(root)
    folder = skill_md.parent.name
    text = skill_md.read_text()
    if not text.startswith("---\n"):
        errors.append(f"{rel}: missing frontmatter")
        continue
    end = text.find("\n---\n", 4)
    if end < 0:
        errors.append(f"{rel}: unclosed frontmatter")
        continue
    name = None
    description = None
    for line in text[4:end].splitlines():
        if line.startswith("name:"):
            name = line.split(":", 1)[1].strip()
        elif line.startswith("description:"):
            description = line.split(":", 1)[1].strip()
    if not name:
        errors.append(f"{rel}: missing name")
    elif name != folder:
        errors.append(f"{rel}: name {name} != folder {folder}")
    if not description:
        errors.append(f"{rel}: missing description")

audit_dir = root / "plugins" / "review" / "skills" / "audit"
if not (audit_dir / "references" / "review.md").is_file():
    errors.append("missing plugins/review/skills/audit/references/review.md")
siblings = [
    "codebase",
    "security",
    "release",
    "performance",
    "repository",
    "ci",
    "design",
    "accessibility",
    "ux",
    "motion",
    "seo",
]
for name in siblings:
    needed = [f"{name}/SKILL.md", f"{name}/references/checks.md", f"{name}/references/review.md"]
    if name == "ci":
        needed.extend(["ci/references/measure.md", "ci/references/report.md"])
    for rel in needed:
        path = audit_dir.parent / rel
        if not path.is_file():
            errors.append(f"missing sibling {path.relative_to(root)}")

huh = root / "plugins" / "writing" / "skills" / "huh" / "SKILL.md"
if not huh.is_file():
    errors.append("missing plugins/writing/skills/huh/SKILL.md")

initialize = root / "plugins" / "workflow" / "skills" / "initialize" / "SKILL.md"
if not initialize.is_file():
    errors.append("missing plugins/workflow/skills/initialize/SKILL.md")

verify = root / "plugins" / "workflow" / "skills" / "verify" / "SKILL.md"
if not verify.is_file():
    errors.append("missing plugins/workflow/skills/verify/SKILL.md")

build = root / "plugins" / "workflow" / "skills" / "build" / "SKILL.md"
if not build.is_file():
    errors.append("missing plugins/workflow/skills/build/SKILL.md")

claude = parsed.get(root / ".claude-plugin" / "marketplace.json")
if claude:
    for plugin in claude.get("plugins", []):
        source = root / plugin.get("source", "")
        if not source.is_dir():
            errors.append(f"claude marketplace source missing: {plugin.get('source')}")
        elif plugin.get("name") != source.name:
            errors.append(f"claude marketplace name {plugin.get('name')} != {source.name}")

cursor = parsed.get(root / ".cursor-plugin" / "marketplace.json")
if cursor:
    plugin_root = root / cursor.get("metadata", {}).get("pluginRoot", "")
    for plugin in cursor.get("plugins", []):
        source = plugin_root / plugin.get("source", "")
        manifest = source / ".cursor-plugin" / "plugin.json"
        skills = source / "skills"
        if not source.is_dir():
            errors.append(f"cursor marketplace source missing: {plugin.get('source')}")
        if not manifest.is_file():
            errors.append(f"missing {manifest.relative_to(root)}")
        if not skills.is_dir():
            errors.append(f"missing {skills.relative_to(root)}")

skills_sh = parsed.get(root / "skills.sh.json")
if skills_sh:
    for rel in skills_sh.get("paths", []):
        path = root / rel
        if not path.is_dir():
            errors.append(f"skills.sh path missing: {rel}")

for plugin_name in ("review", "writing", "workflow"):
    plugin_dir = root / "plugins" / plugin_name
    plugin_json = parsed.get(plugin_dir / "plugin.json")
    if plugin_json and plugin_json.get("name") != plugin_name:
        errors.append(f"{plugin_name} plugin.json name mismatch")
    cursor_json = parsed.get(plugin_dir / ".cursor-plugin" / "plugin.json")
    if cursor_json:
        if cursor_json.get("name") != plugin_name:
            errors.append(f"{plugin_name} cursor plugin.json name mismatch")
        skills_rel = cursor_json.get("skills", "./skills/")
        if not (plugin_dir / skills_rel).is_dir():
            errors.append(f"{plugin_name} skills path missing: {skills_rel}")
        logo = cursor_json.get("logo")
        if logo and not (plugin_dir / logo).is_file():
            errors.append(f"{plugin_name} logo missing: {logo}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
