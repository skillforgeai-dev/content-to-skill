# Contributing to content-to-skill

Thanks for your interest in contributing! Here's how to get started.

## Ways to Contribute

**Add example skills** — Generate a skill from interesting content and add it to `examples/`. This is the easiest way to contribute.

**Add input format support** — Know how to parse Notion exports, Obsidian vaults, or RSS feeds? Add extraction logic to SKILL.md's "Supported Inputs" table.

**Improve classification** — Found a case where Knowledge/Action classification got it wrong? Open an issue with the input content and expected result.

**Translate commands** — The `commands/` directory has 8 slash commands. Help translate their descriptions and usage instructions.

**Report quality issues** — If a generated skill is low quality, file an issue with the input, the output, and what you expected.

## How to Submit

1. Fork the repository
2. Create a feature branch (`git checkout -b add-notion-parser`)
3. Make your changes
4. Run the validation: `python3 .github/scripts/validate_skill.py SKILL.md`
5. If adding an example skill, validate it too: `python3 .github/scripts/validate_skill.py examples/your-skill/SKILL.md`
6. Submit a Pull Request

## Skill Quality Standards

Every skill (including examples in `examples/`) must pass the validation script, which checks:

- YAML frontmatter with `name` and `description`
- `name` is kebab-case (lowercase, hyphens only)
- Description is sufficiently detailed
- SKILL.md is under 500 lines
- Has at least one markdown header

## Code of Conduct

Be kind, be constructive. We're all here to make Claude better.
