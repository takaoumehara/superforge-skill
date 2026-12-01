# superforge-story

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](https://claude.com/claude-code)

> **Write videos, articles, and landing pages people can't stop consuming — and prove it with an audit before you ship.**

## What is this?

A restaurant's beautiful, Food Network–quality videos got about 300 views. The same
restaurant, in a borrowed street format ("Hey chef, can you make me something
gourmet?"), got 1.8 million. Only the story changed.

This skill turns that change into a procedure an AI must follow. Every piece runs
through five steps — **Stop, Stay, Feel, Finish, Send** — calibrated to the funnel
stage (ToFu / MoFu / BoFu), and nothing is handed over until a 16-gate **Story Audit**
passes with evidence.

## Install just this skill

| Where | How |
|---|---|
| Claude Code | `/plugin marketplace add takaoumehara/superforge-skill` then `/plugin install superforge-story@superforge` |
| Any coding agent | `npx skills add takaoumehara/superforge-skill --skill superforge-story` |
| Claude.ai | Download [`superforge-story.zip`](https://github.com/takaoumehara/superforge-skill/releases/latest/download/superforge-story.zip), then Customize → Skills → Upload a skill |
| Claude API | Upload this folder with the Skills API (`POST /v1/skills`) |

It works on its own. With the rest of the suite installed, it hands layout to
`superforge-ui`, voice to `superforge-brand`, and claim legality to `superforge-ship`.

## The five steps

| Step | Job | Rules it enforces |
|---|---|---|
| **Stop** | Interrupt the scroll in under a second | Steal a proven format; break the one prediction it creates |
| **Stay** | Win the first 2 seconds | No product in the hook; open a question and hold the answer; orient in one frame; a true credential |
| **Feel** | Keep them in the story | Concrete, picturable language; the customer's life is the hero (means-end chain) |
| **Finish** | Pay off everything | Chekhov's gun; cut anything without new information; beats joined by *but* / *therefore* |
| **Send** | Make sharing flattering | One-sentence retell; "sharing this says I am…"; surprise or humor at the climax |

## Funnel calibration

| Stage | Priority | Product visibility |
|---|---|---|
| ToFu | Stop + Send | 0–5% |
| MoFu | Stay + Feel | 20–30% |
| BoFu | Feel + Finish | 50%+ after a product-free hook |

## Media

- **Short-form video** — Strategic Architecture, a six-column second-by-second script
  with beat tags, a Director's Cut checklist with two A/B hooks.
- **Articles** — headline = format, headline + first two lines = the 2-second window,
  sections joined by but/therefore, a named idea readers can share.
- **Landing pages** — the rules invert where they must: clarity before curiosity,
  message match with the ad, every hero claim paid off by a proof section. Layout goes
  to `superforge-ui`.

## Enforcement

- A **contract** of non-negotiable rules and a banned anti-pattern list in `SKILL.md`.
- A **Story Audit** appended to every deliverable, evidence required per gate.
- `scripts/story_lint.py` — a mechanical checker for saved deliverables (sections,
  columns, beat tags, product in the hook, banned openers and adjectives, "and then",
  visibility band, ledger, audit completeness, retell length).
- Worked examples that pass the linter in `assets/examples/`.

## Evidence

`references/science.md` cites each study behind the method (Zajonc, Loewenstein,
Green & Brock, Stephens–Silbert–Hasson, Gutman, Reagan et al., Berger & Milkman, …)
with what was actually found, the caveats, and which claims are practitioner numbers.
It also lists the popular phrasings ("hijacks the brain") the studies do not support.

## Credit

The five-step method is as described publicly by short-form editor Tuan Le. This skill
paraphrases and extends it; no text is copied, and the reported view counts are his
self-reported figures.
