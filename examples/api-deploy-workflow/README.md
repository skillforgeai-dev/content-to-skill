# API Deploy Workflow

> **Note**: This example is a **hand-curated reference** of what the pipeline should produce for this input. Your own run of `/to-skill` may differ in wording and emphasis. Use this as a quality benchmark, not as a verbatim output guarantee.

**Input type**: PDF (multi-section deployment guide)
**Skill type**: Action
**Source**: An internal deployment runbook covering staging/production rollouts, health checks, and rollback procedures

## What This Example Demonstrates

This is the **multi-file output** example — it shows what `/to-skill` produces when content is rich enough to warrant more than a single `SKILL.md`:

```
api-deploy-workflow/
├── SKILL.md                                   # Core workflow (5 phases, 16 steps)
├── commands/
│   ├── deploy-staging.md                      # /deploy-staging sub-command
│   ├── deploy-prod.md                         # /deploy-prod sub-command
│   └── rollback.md                            # /rollback sub-command
├── scripts/
│   └── health_check.py                        # HTTP health check with retries
└── references/
    └── environment-config.md                  # Environment-specific config patterns
```

## Pipeline Walkthrough

```
/to-skill deployment-runbook.pdf
```

| Step | What Happens | Result |
|---|---|---|
| 0. Parse Intent | Detects PDF input, user wants deployment workflow | — |
| 1. Ingest | Extracts PDF text via pypdf (~2,500 words) | Text extracted |
| 2. Classify | Finds phased steps, commands, verification checks | **Action-type** |
| 3. Language | English primary, bilingual description added | EN + ZH description |
| 4. Generate | Creates SKILL.md + 3 sub-commands + 1 script + 1 reference | Multi-file skill |
| 5. Quality Check | Validates against 12-point checklist | 12/12 |

## Why Multi-File

This example was chosen because the source content has **distinct sub-workflows** (deploy to staging, deploy to production, roll back) that users might want to invoke independently via slash commands, **deterministic helper logic** (HTTP health checks with retries) that belongs in a script, and **lookup material** (environment config patterns) that would bloat `SKILL.md` if inlined.

The pipeline's decision rules for `commands/`, `scripts/`, and `references/` all fired — so the output matches.

## Files

- `SKILL.md` — Core 5-phase deployment workflow
- `commands/` — 3 slash commands exposed for independent invocation
- `scripts/health_check.py` — Helper script for health validation
- `references/environment-config.md` — Config patterns and secrets management

## Try It Yourself

```bash
npx skills add skillforgeai-dev/content-to-skill
/to-skill <your-deployment-runbook.pdf>
```
