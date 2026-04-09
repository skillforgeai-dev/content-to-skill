# Git Rebase Workflow

> **Note**: This example is a **hand-curated reference** of what the pipeline should produce for this input. Your own run of `/to-skill` may differ in wording and emphasis. Use this as a quality benchmark, not as a verbatim output guarantee.

**Input type**: Text (Markdown article)
**Skill type**: Action
**Source**: `input.md` — a ~750-word team blog post about git rebase best practices

## Pipeline Walkthrough

```
/to-skill input.md
```

| Step | What Happens | Result |
|---|---|---|
| 0. Parse Intent | Detects user wants a rebase workflow skill | — |
| 1. Ingest | Extracts markdown content, 750 words, English | Text extracted |
| 2. Classify | Finds step-by-step workflow, commands, prerequisites | **Action-type** |
| 3. Language | English only, bilingual description auto-added | EN + ZH description |
| 4. Generate | Creates SKILL.md following Action template | Structured skill |
| 5. Quality Check | Validates against 12-point checklist | 12/12 |

## What Changed from Input to Output

| Aspect | Raw Article | Generated Skill |
|---|---|---|
| Structure | Blog post (narrative) | Structured sections (When to Use, Steps, Edge Cases) |
| Audience | Human readers | Claude (executable instructions) |
| Commands | Scattered in text | Organized in numbered workflow |
| Mistakes table | Informal | Mapped to Edge Cases & Error Handling |
| Team conventions | Mixed in | Separated into verification step |
| Aliases/hooks | "Nice to have" tips | Omitted (out of scope for the skill's purpose) |

## Files

- `input.md` — Raw article (the original content fed to the pipeline)
- `SKILL.md` — Generated Action-type skill with 5 steps, edge cases, and 3 examples

## Try It Yourself

```bash
npx skills add skillforgeai-dev/content-to-skill
/to-skill examples/git-rebase-workflow/input.md
```
