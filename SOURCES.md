# Sources — what this suite claims about the outside world, and when it was checked

Most of superforge is method, and method does not expire. But some of it makes
claims about **things other people ship** — model names, effort levels, API
shapes, directory paths, another vendor's guidance — and those go stale silently.
A skill that confidently names a model that no longer exists is worse than one
that says nothing.

This file is the ledger. Every externally-dependent claim in the suite has a row:
what it claims, where it lives, the source, and **the date it was last verified
against that source**. Nothing else in the suite may make a version-dependent
claim without adding a row here.

> **How to read a stale row.** If a row's date is more than about six months old
> and the claim is gating a decision you are about to make, verify it before
> relying on it. `/superforge-freshness` does this automatically; §3 covers the
> case where you cannot run it.

---

## 1. Checked

| Claim | Lives in | Source | Checked |
|---|---|---|---|
| Model line and tiering: Opus 5 judgment · Fable 5 endurance · Sonnet 5 volume · Haiku 4.5 routine | `superforge-dev/SKILL.md` §2 · `superforge/references/model-prompting.md` (per-tier prompting) | [Claude models overview](https://platform.claude.com/docs/en/about-claude/models/overview) | 2026-08-05 |
| Fable 5: long autonomous runs, effort defaults, independent-context verifiers beat self-critique, over-prescriptive skills degrade output, `reasoning_extraction` refusal | `superforge/references/model-prompting.md` §2 | [Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5) | 2026-08-05 |
| Opus 5: delete explicit self-verification instructions, cap delegation, effort ≠ response length, review prompts must not pre-filter | `superforge/references/model-prompting.md` §1 | [Prompting Claude Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) | 2026-08-05 |
| Sonnet 5: literal instruction following, no `temperature`/`top_p`, ~30% more tokens per text, design defaults collapse to one house style | `superforge/references/model-prompting.md` §3 · `superforge-ui` | [Prompting Claude Sonnet 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5) | 2026-08-05 |
| Dynamic workflows: script API (`agent`/`parallel`/`pipeline`/`phase`/`log`/`args`/`budget`), `meta` required fields, no `Date.now()`/`Math.random()` | `workflows/*.js` · `superforge-dev/references/workflow-graphs.md` | [Claude Code — dynamic workflows](https://code.claude.com/docs/en/workflows) | 2026-08-05 |
| Workflow agents inherit the session model unless the script sets `opts.model`; `CLAUDE_CODE_SUBAGENT_MODEL` overrides both | `superforge-dev/SKILL.md` §1 · `workflow-graphs.md` §1 | same | 2026-08-05 |
| Workflow discovery: `.claude/workflows/` (project) · `~/.claude/workflows/` or `$CLAUDE_CONFIG_DIR/workflows/` (personal) · plugin `workflows/` namespaced as `/<plugin>:<name>` | `install.sh` · `install.ps1` · `workflow-graphs.md` §7 | same | 2026-08-05 |
| Workflow limits: v2.1.154+, 16 concurrent agents, 1,000 per run, no mid-run user input, resume replays in start order | `workflow-graphs.md` §4 | same | 2026-08-05 |
| Devin: suited to specified, CI-verifiable, long work; needs explicit completion criteria; Knowledge vs Playbooks distinction; vague prompts are the main failure mode | `superforge-handoff/references/external-agents.md` | [Devin intro](https://docs.devin.ai/get-started/devin-intro) · [Instructing Devin effectively](https://docs.devin.ai/essential-guidelines/instructing-devin-effectively) | 2026-08-05 |
| Claude custom skill upload: ZIP contains one folder named after the skill and a `SKILL.md`; `name` is at most 64 characters and `description` at most 200 characters; upload from Customize → Skills | `README*.md` · `scripts/package_skills.py` | [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | 2026-09-21 |
| 77% of DAUs lost within 3 days of install — average Android app, 2015 data | `superforge-roast/references/claim-audit.md` §3 | [Andrew Chen — losing 80% of mobile users is normal](https://andrewchen.com/new-data-shows-why-losing-80-of-your-mobile-users-is-normal-and-that-the-best-apps-do-much-better/) | 2026-10-08 |
| ~82% of trial starts on install day (85% business apps); Adapty reports ~90% | `claim-audit.md` §3 · `superforge-biz/references/conversion-patterns.md` §2 · `superforge-ui/references/first-run.md` §4b | [RevenueCat State of Subscription Apps](https://www.revenuecat.com/state-of-subscription-apps-2025/) · [Adapty 2026](https://adapty.io/blog/mobile-app-monetization-2026/) — edition year of the 82% not confirmed | 2026-10-08 |
| Noom web funnel up to 113 screens (other counts 77–109) | `claim-audit.md` §3 · `first-run.md` §4b | [RevenueCat — web-to-app onboarding funnel](https://www.revenuecat.com/blog/growth/web-to-app-onboarding-funnel) | 2026-10-08 |
| Blinkist trial-timeline paywall: +23% trial starts, fewer complaints (single case; one replication negative) | `claim-audit.md` §3 · `conversion-patterns.md` §2 | [growth.design case study](https://growth.design/case-studies/trial-paywall-challenge) · [UX Planet write-up](https://uxplanet.org/how-solving-our-biggest-customer-complaint-at-blinkist-led-to-a-23-increase-in-conversion-b60ad514134b) | 2026-10-08 |
| Rive MCP: Early Access, macOS desktop editor, local server Claude Code can drive (state machines, ViewModels, scripts); runtime export needs a paid tier; web WASM ~261 KB brotli as of runtime v2.0 | `superforge-ui/references/rive.md` · `toolchain.md` | [Rive on X — MCP Early Access](https://x.com/rive_app/status/2065197395496022108) · [Rive pricing docs](https://rive.app/docs/account-admin/pricing) · [Rive web migration guide](https://rive.app/docs/runtimes/web/migrating-from-v1-to-v2) · [awesome-rive](https://github.com/rive-app/awesome-rive) | 2026-10-08 |
| Apple HIG: tab bar is for navigation, not actions | `superforge-ui/references/component-patterns.md` §1 | [HIG — Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars) — read via search mirror; tab-count wording not confirmed | 2026-10-08 |
| Story science: Zajonc 1968, Bornstein 1989, Hekkert et al. 2003, Berger & Packard 2018, Loewenstein 1994, Kang et al. 2009, Chaiken 1980, Green & Brock 2000, van Laer et al. 2014 (132 effects / 76 articles), Stephens–Silbert–Hasson 2010, Packard & Berger 2021, Gutman 1982, Reagan et al. 2016 (six arcs), Berger & Milkman 2012 (~7,000 NYT articles; arousal predicts sharing) | `superforge-story/references/science.md` | publisher pages and abstracts via search (full texts not reachable from the environment this was written in) | 2026-12-01 |
| Platform hook guidance: TikTok *Creative Codes* "the first six seconds are vital"; Meta "the first 3 to 10 seconds… are really important" | `superforge-story/references/science.md` §13 | [TikTok Creative Codes](https://ads.tiktok.com/business/library/Creative_Codes_ENG.pdf) · [Meta for Creators](https://creators.facebook.com/three-video-best-practices/) | 2026-12-01 |

## 2. Named but not verified in the last pass

Listed so the gap is visible rather than implied. Verify before relying on any of
these, and move the row up when you do.

| Claim | Lives in | Source to check against |
|---|---|---|
| Devin ACU pricing and per-task cost | `external-agents.md` §2 — deliberately states no number | Devin pricing page |
| `gemini-3.6-flash` model id and effort syntax for the local `gemini` CLI | `superforge-dev/SKILL.md` §2 tier D | Gemini CLI docs |
| Codex tier names (Sol / Terra / Luna), Kimi tier names (K3 Max / High / Standard) | `superforge-dev/SKILL.md` §2 | each vendor's docs |
| WCAG version and criterion numbering | `superforge-a11y` | W3C WCAG |
| Tab-bar label/icon sizes, 3–5 destination count, ~34pt home-indicator inset | `superforge-ui/references/component-patterns.md` §1 | Apple HIG · Material 3 navigation bar |
| App Store / Play Store review requirements, and the privacy-disclosure rules | `superforge-ship` | Apple · Google developer policy |
| Image and video generation pricing and commercial-use terms | `superforge-brand` | each vendor |
| Kie.ai API shape: base `https://api.kie.ai`, bearer auth, `POST /api/v1/jobs/createTask` + task polling, per-model `input` schema, image inputs as URLs | `superforge-scroll/references/providers.md` §3 | `docs.kie.ai` — **not reachable from the environment this was written in**; the skill's §4 probe is the standing substitute |
| Which model families accept a first frame, an optional last frame, or a mandatory last frame (Kling, Veo 3.1, Seedance, Wan FLF2V, Sora 2, Hailuo) | `superforge-scroll/references/providers.md` §3 | each vendor's docs — catalogues move in both directions; re-check per build |
| Higgsfield and Monid CLI flags, model ids, and per-clip prices carried over from the upstream scroll-world skill | `superforge-scroll/references/providers.md` §3 | [oso95/scroll-world](https://github.com/oso95/scroll-world) — measured by that project in 2026-07, not re-verified here |
| Pooled effect sizes in van Laer et al. 2014; which of Reagan's six arcs earned most downloads; Bornstein's exposure-count ceiling; Kang's inverted U; exact Chekhov wording | `superforge-story/references/science.md` | the papers' full texts |
| Tuan Le's view counts (4B+ total, 1.8M/2M restaurant, ~900M ramen account, 1.1M rent-question tour) and "sends" as a ranking signal | `superforge-story` (marked `[P]` / `[K]` where used) | the creator's posts on X; platform statements |

---

## 3. Keeping this true — three layers, and only two of them can be fixed

**Layer 0 — real use.** The suite's own quality is not in this file, because it
is not an external fact. It is in `docs/superforge-log.md`, written by the person
it failed, and `/superforge-selfcheck` turns that into proposed edits. Staleness
and unfitness are different problems with different evidence:
`superforge/references/run-log.md`.

**Layer 1 — the repository.** Where Claude Code is available, run
`/superforge-freshness` (`workflows/superforge-freshness.js`); everywhere else,
work down §1 by hand from the oldest date, which is the same loop without the
fan-out. It re-fetches every source in §1 in
parallel, compares it against what the file claims, and reports only the rows
that drifted, with the replacement text. Run it monthly, or on any release. It
does not edit anything — drift is a judgment call, and a workflow that silently
rewrote the suite's own instructions would be the worst possible failure mode
here.

**Layer 2 — an installed copy.** `./install.sh` **symlinks** each skill into
every tool's skills directory, so `git pull` in the clone updates every installed
skill everywhere, instantly, with nothing else to do. Workflows are copied rather
than symlinked (Claude Code will not load one through a symlink), so those need
`./install.sh --update`, which pulls and re-copies in one step. Plugin
installations update through the plugin marketplace.

**Layer 3 — a detached copy.** A `.zip` uploaded to claude.ai, a file
pasted into a repository, a fork nobody pulls. **There is no update path for
these, and pretending otherwise is worse than admitting it.** So the design has
to assume a stale reader, which is what §4 is for.

---

## 4. The contract that survives a stale copy

Any reader — including one running a year-old copy that will never be updated —
has one thing the file does not: **it knows today's date.**

So every claim in this suite that depends on the outside world carries its check
date, either in this ledger or inline as a `> Checked: <source> · <date>` line at
the top of the section that makes it. And the instruction that goes with it,
stated once here and pointed at from `superforge/SKILL.md` §6:

> When a version-dependent claim is about to gate a real decision — which model
> to dispatch, which API shape to write against, whether a store will accept
> something — and its check date is more than about six months old, **verify it
> before relying on it, and say that you did**. Do not silently trust it, and do
> not silently discard it either; a stale claim is usually still roughly right,
> and "this was checked in 2026-08 and may have moved" is a more useful sentence
> than either confident assertion or silence.

Method has no check date and needs none. "Two tasks may run in parallel only if
the files they write are disjoint" will not expire. It is the model names, the
effort levels, the directory paths, and the other vendors that will.
