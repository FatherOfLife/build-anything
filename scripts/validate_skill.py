#!/usr/bin/env python3
"""Dependency-free structural validator for the Build Anything Agent Skill."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "build-anything"
SKILL_FILE = SKILL_DIR / "SKILL.md"

def fail(message):
    print(f"FAIL: {message}")
    raise SystemExit(1)

if not SKILL_FILE.is_file():
    fail("build-anything/SKILL.md is missing")

text = SKILL_FILE.read_text(encoding="utf-8")
if not text.startswith("---\n"):
    fail("SKILL.md must start with YAML frontmatter")
parts = text.split("---", 2)
if len(parts) < 3:
    fail("YAML frontmatter closing delimiter is missing")
front = parts[1]
name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", front)
description = re.search(r"(?m)^description:\s*(.+)$", front)
if not name:
    fail("required name field missing or invalid")
if name.group(1) != SKILL_DIR.name:
    fail(f"name '{name.group(1)}' must match parent directory '{SKILL_DIR.name}'")
if len(name.group(1)) > 64 or "--" in name.group(1) or name.group(1).startswith("-") or name.group(1).endswith("-"):
    fail("name violates Agent Skills naming constraints")
if not description or not description.group(1).strip():
    fail("required non-empty description field missing")
if len(description.group(1)) > 1024:
    fail("description exceeds 1024 characters")
if len(text.splitlines()) > 500:
    fail("SKILL.md exceeds recommended 500-line progressive-disclosure limit")

refs = list((SKILL_DIR / "references").glob("*.md"))
if not refs:
    fail("no reference files found")
for ref in refs:
    if not ref.read_text(encoding="utf-8").strip():
        fail(f"empty reference file: {ref}")

for required in ("README.md", "LICENSE", "CONTRIBUTING.md", "THIRD_PARTY_NOTICES.md"):
    if not (ROOT / required).is_file():
        fail(f"missing root file: {required}")

print("PASS: Agent Skill directory and required metadata")
print(f"PASS: SKILL.md lines: {len(text.splitlines())}")
print(f"PASS: reference files: {len(refs)}")
print("PASS: repository documentation and license files")
