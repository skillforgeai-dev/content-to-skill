# AI Industry Insights

> **Note**: This example is a **hand-curated reference** of what the pipeline should produce for this input. Your own run of `/to-skill` may differ in wording and emphasis. Use this as a quality benchmark, not as a verbatim output guarantee.

**Input type**: Video (interview)
**Skill type**: Knowledge
**Source**: [Jensen Huang on All-In Podcast](https://www.youtube.com/watch?v=gwW8GKwHB3I) (503K views) — covers inference scaling, agents, physical AI, open source, and AI industry strategy

## About the Source

A 1h06m interview with NVIDIA CEO Jensen Huang on the All-In Podcast (March 2026). Covers the inference explosion, physical AI's $50T market, agent architectures, open vs closed models, AI revenue potential, and advice for navigating the AI era.

## Pipeline Walkthrough

```
/to-skill https://www.youtube.com/watch?v=gwW8GKwHB3I
```

| Step | What Happens | Result |
|---|---|---|
| 0. Parse Intent | Detects YouTube video URL, user wants a skill | — |
| 1. Ingest | Downloads audio track, transcribes via Whisper (~12,000 words) | Transcript extracted |
| 2. Classify | Expert insights, industry analysis, no step-by-step workflow | **Knowledge-type** |
| 3. Language | English primary, bilingual description added | EN + ZH description |
| 4. Generate | Creates SKILL.md following Knowledge template | Analysis framework |
| 5. Quality Check | Validates against 12-point checklist | 12/12 |

## What Changed from Input to Output

| Aspect | Video Interview | Generated Skill |
|---|---|---|
| Format | 1h06m conversational video with multiple hosts | Structured Knowledge skill with frameworks |
| Content | Q&A format, tangents, cross-talk | Organized by analytical dimensions |
| Opinions | Jensen's personal views mixed with facts | Separated into framework vs data vs opinion |
| Actionability | "Here's what I think about AI" | "Here's how to analyze AI industry developments" |
| Scope | NVIDIA-centric perspective | Generalized industry analysis framework |

## Files

- `SKILL.md` — Generated Knowledge-type skill: AI industry analysis framework with 5 dimensions

## Try It Yourself

```bash
npx skills add skillforgeai-dev/content-to-skill
/to-skill https://www.youtube.com/watch?v=gwW8GKwHB3I
```
