# Optimal Study Protocols

> **Note**: This example is a **hand-curated reference** of what the pipeline should produce for this input. Your own run of `/to-skill` may differ in wording and emphasis. Use this as a quality benchmark, not as a verbatim output guarantee.

**Input type**: Audio (podcast episode)
**Skill type**: Action
**Source**: [Huberman Lab — Optimal Protocols for Studying & Learning](https://www.youtube.com/watch?v=ddq8JIMhz7c) (3.5M views, 94K likes)

## About the Source

A 1h41m episode from the Huberman Lab podcast where neuroscientist Dr. Andrew Huberman discusses science-supported protocols for optimizing learning and memory retention. Covers neuroplasticity, self-testing, focus tools, interleaving, and the study habits of top performers.

## Pipeline Walkthrough

```
/to-skill https://www.youtube.com/watch?v=ddq8JIMhz7c
```

| Step | What Happens | Result |
|---|---|---|
| 0. Parse Intent | Detects YouTube URL, user wants a study skill | — |
| 1. Ingest | Downloads audio, transcribes via Whisper (~18,000 words) | Transcript extracted |
| 2. Classify | Finds step-by-step protocols, tools, prerequisites | **Action-type** |
| 3. Language | English primary, bilingual description added | EN + ZH description |
| 4. Generate | Creates SKILL.md following Action template | Study workflow |
| 5. Quality Check | Validates against 12-point checklist | 12/12 |

## What Changed from Input to Output

| Aspect | Podcast Audio | Generated Skill |
|---|---|---|
| Format | 1h41m spoken audio with tangents and sponsor reads | Structured 7-step study workflow |
| Signal density | ~18,000 words (lots of repetition, anecdotes) | ~200 lines of actionable protocols |
| Sponsor content | Multiple sponsor segments | Removed entirely |
| Scientific refs | Mentioned verbally | Organized in context, linked to steps |
| Actionability | "Studies show that..." | "Do this: [specific protocol]" |
| Tangents | Stories about students, personal anecdotes | Distilled to core techniques only |

## Files

- `SKILL.md` — Generated Action-type skill: 7-step science-based study protocol

## Try It Yourself

```bash
npx skills add skillforgeai-dev/content-to-skill
/to-skill https://www.youtube.com/watch?v=ddq8JIMhz7c
```
