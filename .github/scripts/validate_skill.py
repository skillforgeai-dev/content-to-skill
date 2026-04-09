#!/usr/bin/env python3
"""
Validate a SKILL.md file meets quality standards.

Checks the 12-point quality checklist:
 1. YAML frontmatter has `name` and `description`
 2. `name` is kebab-case
 3. Description is "pushy" (>= 80 chars with trigger context)
 4. Description is bilingual if body contains non-ASCII (heuristic)
 5. Skill type is appropriate (knowledge vs action)
 6. Knowledge-type: has framework/analysis section
 7. Action-type: has executable steps/workflow section
 8. Language matches (frontmatter always English)
 9. Under 500 lines (or properly split into references)
10. At least 1 example included
11. "When NOT to Use" section present
12. At least one markdown header
"""
import re
import sys
import yaml


def validate(path: str) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for the given SKILL.md."""
    errors = []
    warnings = []

    with open(path) as f:
        content = f.read()

    # --- Check 1: Frontmatter exists ---
    fm_match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not fm_match:
        errors.append("Missing YAML frontmatter (--- delimiters)")
        return errors, warnings

    try:
        meta = yaml.safe_load(fm_match.group(1))
    except yaml.YAMLError as e:
        errors.append(f"Invalid YAML frontmatter: {e}")
        return errors, warnings

    if not isinstance(meta, dict):
        errors.append("Frontmatter is not a YAML mapping")
        return errors, warnings

    body = content[fm_match.end():]

    # --- Check 2: name is kebab-case ---
    if not meta.get("name"):
        errors.append("Missing 'name' in frontmatter")
    else:
        name = str(meta["name"])
        if not re.match(r'^[a-z][a-z0-9]*(-[a-z0-9]+)*$', name):
            errors.append(f"name '{name}' is not kebab-case (expected: lowercase-with-hyphens)")

    # --- Check 3: Description is "pushy" (>= 80 chars) ---
    if not meta.get("description"):
        errors.append("Missing 'description' in frontmatter")
    else:
        desc = str(meta["description"]).strip()
        if len(desc) < 30:
            errors.append(f"Description too short ({len(desc)} chars, min 30)")
        elif len(desc) < 80:
            warnings.append(f"Description may not be 'pushy' enough ({len(desc)} chars, recommend >= 80)")

    # --- Check 4: Bilingual description if body has significant non-ASCII ---
    non_ascii_ratio = sum(1 for c in body if ord(c) > 127) / max(len(body), 1)
    if non_ascii_ratio > 0.05 and meta.get("description"):
        desc = str(meta["description"])
        has_ascii_text = bool(re.search(r'[a-zA-Z]{10,}', desc))
        has_non_ascii = any(ord(c) > 127 for c in desc)
        if not (has_ascii_text and has_non_ascii):
            warnings.append("Body contains non-English content but description may not be bilingual")

    # --- Check 9: Line count ---
    lines = content.split("\n")
    if len(lines) > 500:
        errors.append(f"SKILL.md is {len(lines)} lines (max 500)")

    # --- Check 12: At least one markdown header ---
    if not re.search(r'^#+\s', content, re.MULTILINE):
        errors.append("No markdown headers found")

    # --- Check 11: "When NOT to Use" section ---
    has_not_use = bool(re.search(
        r'^##\s.*(not\s+to\s+use|不适用|when\s+not)',
        body,
        re.MULTILINE | re.IGNORECASE
    ))
    if not has_not_use:
        warnings.append("Missing 'When NOT to Use' section (recommended to prevent false triggers)")

    # --- Check 10: At least 1 example ---
    has_examples = bool(re.search(
        r'^##\s.*(?:example|示例|例子|用例)',
        body,
        re.MULTILINE | re.IGNORECASE
    ))
    if not has_examples:
        warnings.append("No 'Examples' section found (at least 1-2 examples recommended)")

    # --- Checks 5-7: Skill type structure ---
    knowledge_signals = [
        re.search(r'^##\s.*(framework|框架|core\s+framework)', body, re.MULTILINE | re.IGNORECASE),
        re.search(r'^##\s.*(analysis|分析|workflow)', body, re.MULTILINE | re.IGNORECASE),
        re.search(r'^##\s.*(key\s+concepts|核心概念|概念)', body, re.MULTILINE | re.IGNORECASE),
        re.search(r'^##\s.*(output\s+template|输出模板)', body, re.MULTILINE | re.IGNORECASE),
    ]
    action_signals = [
        re.search(r'^##\s.*(step|步骤|workflow|流程)', body, re.MULTILINE | re.IGNORECASE),
        re.search(r'^##\s.*(prerequisit|前置|依赖)', body, re.MULTILINE | re.IGNORECASE),
        re.search(r'^##\s.*(input.*output|输入.*输出|I/O)', body, re.MULTILINE | re.IGNORECASE),
        re.search(r'^##\s.*(verification|验证)', body, re.MULTILINE | re.IGNORECASE),
    ]
    k_score = sum(1 for s in knowledge_signals if s)
    a_score = sum(1 for s in action_signals if s)

    if k_score == 0 and a_score == 0:
        warnings.append("Could not detect Knowledge-type or Action-type structure (missing key sections)")

    return errors, warnings


def main():
    if len(sys.argv) < 2:
        print("Usage: validate_skill.py <path-to-SKILL.md> [--strict]")
        sys.exit(1)

    path = sys.argv[1]
    strict = "--strict" in sys.argv

    errors, warnings = validate(path)

    if errors:
        print(f"FAIL: {path}")
        for e in errors:
            print(f"  ERROR: {e}")
        for w in warnings:
            print(f"  WARN:  {w}")
        sys.exit(1)
    elif warnings:
        print(f"PASS (with warnings): {path}")
        for w in warnings:
            print(f"  WARN: {w}")
        if strict:
            sys.exit(1)
    else:
        print(f"PASS: {path}")


if __name__ == "__main__":
    main()
