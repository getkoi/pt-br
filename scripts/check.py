#!/usr/bin/env python3
"""Checks do repositório: manifestos, versão e links. Só biblioteca padrão."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "pt-br"
MANIFESTS = [
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
]
errors = []


def slug(heading):
    """Âncora que o GitHub gera para um título."""
    text = re.sub(r"[`*_]", "", heading.strip().lower())
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(path):
    return {
        slug(m.group(1))
        for m in re.finditer(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M)
    }


# 1. Manifestos: JSON válido.
versions = {}
for name in MANIFESTS:
    try:
        data = json.loads((ROOT / name).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{name}: JSON inválido ({exc})")
        continue
    if "version" in data:
        versions[name] = data["version"]

# 2. Versão igual nos manifestos e no frontmatter da skill.
skill_text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
match = re.search(r'^\s*version:\s*"?([^"\n]+)"?\s*$', skill_text, re.M)
if match:
    versions["skills/pt-br/SKILL.md"] = match.group(1)
else:
    errors.append("skills/pt-br/SKILL.md: versão ausente no frontmatter")
if len(set(versions.values())) > 1:
    detail = ", ".join(f"{k}={v}" for k, v in versions.items())
    errors.append(f"versões diferentes: {detail}")

# 3. Links relativos, âncoras e ponteiros para references/.
for path in sorted(ROOT.rglob("*.md")):
    if ".git" in path.parts:
        continue
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    for m in re.finditer(r"\]\(([^)\s]+)\)", text):
        target, _, anchor = m.group(1).partition("#")
        if re.match(r"[a-z]+:", target):
            continue
        dest = (path.parent / target).resolve() if target else path
        if not dest.exists():
            errors.append(f"{rel}: link quebrado para {m.group(1)}")
        elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
            errors.append(f"{rel}: âncora inexistente em {m.group(1)}")
    if SKILL_DIR in path.parents:
        for m in re.finditer(r"`(references/[\w.\-]+)`", text):
            if not (SKILL_DIR / m.group(1)).exists():
                errors.append(f"{rel}: ponteiro quebrado para {m.group(1)}")

for error in errors:
    print(f"ERRO {error}")
if errors:
    sys.exit(1)
print("Checks ok: manifestos, versão e links.")
