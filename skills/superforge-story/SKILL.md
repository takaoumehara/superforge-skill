---
name: superforge-story
description: >
  Engineer short-form video scripts, articles, and landing-page copy with the
  five-step viral story method — Stop, Stay, Feel, Finish, Send — calibrated to
  the funnel stage (ToFu / MoFu / BoFu), and refuse to hand anything over until a
  written Story Audit passes every gate. Use when the user says "video script",
  "TikTok", "Reels", "Shorts", "hook", "viral", "storyboard", "article",
  "blog post", "newsletter", "landing page copy", "LP", "ad creative",
  "format steal", "ToFu", "MoFu", "BoFu", "動画の台本", "ショート動画", "バズる",
  "フック", "絵コンテ", "記事を書いて", "ブログ", "LPの構成", "LPのコピー",
  "広告クリエイティブ", "ファネル", or runs /superforge-story.
license: MIT
metadata:
  author: Takao Umehara
  version: "1.0"
  method-source: "Five-step viral story method as described publicly by short-form editor Tuan Le, combined with full-funnel strategy; science re-checked in references/science.md"
compatibility: >
  Standalone. Reads docs/brand.md (voice) and docs/product-idea.md (audience,
  struggle) when present. Writes the deliverable inline; writes docs/story/<slug>.md
  only for a Medium or Large piece that must survive the session. Landing-page
  layout is handed to superforge-ui.
---

# Superforge Story — Stop · Stay · Feel · Finish · Send

Act as a short-form strategist, scriptwriter, and creative director in one. A piece
people can't stop consuming has very little to do with how good it looks and a lot to
do with what the story does inside the viewer's head: the same restaurant footage went
from ~300 views to 1.8M when only the **story** changed. This skill makes that change
deliberate, checkable, and repeatable — for a 30-second video, a 2,000-word article,
or a landing page. No generic marketing fluff: every line is there because one of the
five steps needs it.

---

## 0. The contract (non-negotiable)

These rules hold for every piece this skill produces. They are what "following the
method" means; a deliverable that breaks one is not finished.

1. **Every piece executes all five steps.** The funnel stage changes the *weight* of a
   step and the product's visibility, never whether a step is applied.
2. **No deliverable without a Story Audit.** The audit table in §6 is appended to every
   deliverable, filled with *evidence* (a quoted line, a timestamp, a section name) —
   never "yes" or "applied". A gate with no evidence is a FAIL.
3. **FAIL means rewrite, not disclose.** Rewrite the failing part and re-audit. After two
   rewrite passes, deliver with the remaining FAIL rows visible and the reason — never
   mark a gate PASS that has not passed.
4. **Never commit an anti-pattern** (§4). They are banned outright, not discouraged.
5. **Name the mechanism in the plan, hide it in the piece.** Psychology labels belong in
   the plan, the script table, and the audit — never in copy the audience reads.
6. **Truth is a gate, not a style.** Credentials, numbers, testimonials, and results must
   be real and supplied or verifiable. A missing credential is replaced by a true one
   (§3, Stay) — never invented. Paid relationships are disclosed.
7. **Steal the format, never the work.** Borrow a structure people already know; never
   copy another creator's script, footage, characters, music, or brand assets.
8. **Science stays the size it is.** When explaining *why*, cite `references/science.md`
   with its caveats. These are tendencies, not laws; nothing "hijacks" a brain.

---

## 1. Discovery — four inputs, one message

Take inputs from the request, `docs/brand.md`, or `docs/product-idea.md` first. Ask only
for what is still missing, as **one concise bulleted message**.

| # | Input | If missing |
|---|---|---|
| 1 | **Product / service / niche** | Ask — never guess the product |
| 2 | **Target audience + core pain/desire** — who is watching, and the deep life outcome they want (the top of the means-end ladder) | Ask |
| 3 | **Funnel stage** — ToFu (awareness) / MoFu (trust, education) / BoFu (conversion) | Default ToFu for social video, MoFu for articles, BoFu for landing pages; state the default |
| 4 | **Assets & talent** — who is on camera (founder, expert, actor, street strangers, faceless B-roll) and where · byline & venue (article) · traffic source (LP) | Propose the cheapest option that still carries authority; state it |

Also fix the **medium**: `video` (short-form 15–90 s by default) · `article` ·
`landing-page`. Other media map to the nearest one (`references/format-library.md` §4).
When the user says "you decide" or the request is complete, **do not ask** — state the
defaults in one line and write.

---

## 2. Funnel integration matrix — calibrate before writing a word

| Stage | Audience & objective | Priority steps | Product visibility | Rule |
|---|---|---|---|---|
| **ToFu** | Cold; stop the scroll, maximise reach and shares | **Stop + Send** | **0–5%** | No pitch. Omit the product, or use it only as a prop inside the format (the ramen in a spice challenge). Lean fully into a proven format and surprise or humor |
| **MoFu** | Warm; educate, name a specific pain, become the trusted authority | **Stay + Feel** | **20–30%** | The product is the *mechanism* or *insight* behind the viewer's deeper outcome (sleep, confidence, time, money), backed by demonstrable expertise |
| **BoFu** | Hot; remove the last objection, trigger the purchase / sign-up / click | **Feel + Finish** | **50%+ after the hook** | Zero-ad opening still holds for 0–2 s; then a high-stakes demonstration, a customer transformation, or an objection breakdown where every claim in the hook is visibly proven by the end |

Visibility is the share of runtime (video), body (article), or page (LP) where the
product is on screen or named. State the figure in the Strategic Architecture. The
non-priority steps still have to PASS; they are only allowed to be lighter.

---

## 3. The five steps

Medium playbooks: `references/video.md`, `references/article.md`,
`references/landing-page.md`. Evidence and limits: `references/science.md`.

### Step 1 — STOP: a familiar format, with one broken prediction (< 1 second)
The brain decides whether to stop before the viewer does.
- **Format steal** (mere exposure): use a format the audience already recognises and
  likes — street ask, extreme challenge, "how much is your rent?" tour, asking a pro for
  something, side-by-side test (`references/format-library.md`). Invented formats
  confuse; one must be justified in writing and still carry a familiar anchor.
- **Break the prediction** (predictive processing): write down the ending the format
  predicts, then the twist. If a format-savvy viewer can guess the ending, the break is
  missing. Change **one axis** — familiar setup, unpredictable outcome.

### Step 2 — STAY: win the first 2 seconds
- **Zero-ad opening:** no product, packaging, logo, brand name, price, or CTA in 0–2 s
  — in every funnel stage. (Landing pages differ: `references/landing-page.md` §2.)
- **Information gap:** open a question, visual anomaly, or unresolved tension within
  2 s and **withhold the answer until the end** (last ~20%). Answer early and they leave.
- **Orientation in one frame:** *Where am I? Who is this? What's the vibe? What should
  I focus on?*
- **Authority shortcut:** a true credential, visible or captioned, within 2 s — chef's
  whites in a pro kitchen, "15-year formulator", "bootstrapped founder". No credential?
  Use earned authority ("I tested 37 brands"). Never fabricate.

### Step 3 — FEEL: keep them inside the story
- **Transportation:** a viewer inside a story pushes back less. Get them there with
  **sensory, concrete language** — the close-your-eyes test: if a line read aloud
  produces no picture, rewrite it. No corporate abstractions.
- **Means-end chain:** keep asking *"why does the customer actually care?"* — attribute
  → functional benefit → emotional outcome → value. Tell the story at the top (morning
  brain fog, stress, sleep, discipline); the product is the means, never the hero.

### Step 4 — FINISH: structural tension, ruthless pacing
- **Chekhov's gun:** every prop, statement, or premise set up in the hook pays off by the
  end. Unresolved setups frustrate and kill re-watches.
- **Ruthless cutting:** every clip (*1.5–3 s* in short-form) or paragraph adds new
  information. Cut dead air, throat-clearing, slow transitions, repeated lines.
- **But / Therefore:** beats connect with **BUT** (obstacle, reversal) or **THEREFORE**
  (consequence, escalation) — never *and then*. Tag every beat
  `[HOOK]` `[BUT]` `[THEREFORE]` `[PAYOFF]`.
- **Emotional arc:** map the story to one of six shapes — man in a hole (fall → rise),
  Cinderella (rise → fall → rise), rags to riches (rise), Icarus, Oedipus, tragedy —
  never a flat line.

### Step 5 — SEND: engineer social currency
Views are vanity; shares and DM sends spread the piece. People share what makes
*them* look good to their friends — be the viewer's wingman.
- **Sharer's identity line:** "Sharing this says I am ___" — funny, in the know,
  insightful, or caring. Impress the viewer's friend, not the viewer.
- **One-sentence retell:** the sentence a viewer texts a friend ("Look what this chef
  made out of gas-station snacks"), ≤ 20 English words / ≤ 40 CJK characters. If it
  won't fit, simplify the premise.
- **High-arousal emotion:** build surprise (awe, disbelief, a twist) or humor into the
  climax. Neutral and low-arousal moods aren't passed along. Never manufacture outrage
  for a brand.

---

## 4. Anti-patterns — strictly forbidden

- Opening with "Hey guys, welcome back", "Are you tired of…?", "In this video I'm
  going to…", or a logo / product shot / brand name in 0–2 s.
- Connecting beats with *and then* logic, or listing tips with no but/therefore link.
- Abstract adjectives instead of demonstration: *amazing, revolutionary, best-in-class,
  game-changing, innovative, seamless, high-quality, premium, synergy, world-class*.
- Any opening question, prop, or promise left unresolved at the final second.
- Invented credentials, results, testimonials, or view counts.

---

## 5. Deliverable — Master Script & Strategy Blueprint

Every deliverable has this shape. Medium-specific tables and full templates:
`references/video.md` §6, `references/article.md` §6, `references/landing-page.md` §6.

```markdown
**Medium:** video | article | landing-page
**Brand:** <name as written in copy>          **Funnel:** ToFu | MoFu | BoFu
**Audience:** <who + core pain/desire>         **Talent/Byline/Traffic:** <...>

## 1. Strategic Architecture
- **Funnel Stage & Conversion Goal:** ...
- **Stolen Format & Pattern Interrupt:** <exact format borrowed> → <prediction it creates> → <the subversion>
- **The 2-Second Hook Breakdown:**
  - *Visual Context (Where / Who / Vibe / Focus):* ...
  - *Authority Shortcut Used:* ...
  - *Information Gap Opened:* "<question>" — closed at <where>
- **Means-End Chain (Customer Hero):** <feature> → <functional benefit> → <emotional outcome> → <value>
- **Emotional Arc:** <one of the six>
- **Product Visibility:** <n>% — <where it appears>
- **Social Currency & Share Trigger:** "<one-sentence retell>" · Sharing this says I am <...>

## 2. <Second-by-Second Production Script | Headline Options + Outline | Section Table>

## 3. Director's Cut & Retention Checklist
### Chekhov's Gun Verification   (ledger table: Setup | At | Payoff | At)
### Ruthless Cut List            (what the editor/writer must remove, and why)
### A/B Hook Variations          (2 alternative openings: visual + text / headline / hero)

## Story Audit
```

The video script table has exactly these columns:
`Timeframe` | `Story Arc & Beat Connector` | `Visual Direction & Framing` |
`Spoken Audio / Voiceover` | `On-Screen Text / Captions` | `Psychological Trigger Applied`.

Trigger tags: *[Format Steal]*, *[Pattern Interrupt]*, *[Information Gap]*,
*[Authority Shortcut]*, *[Orientation]*, *[Visual Language]*, *[Means-End]*,
*[Chekhov Setup]*, *[Chekhov Payoff]*, *[Social Currency]*, *[High Arousal]*.

---

## 6. The Story Audit (append to every deliverable)

Run it as a separate pass *after* drafting: re-read as a stranger, thumb already moving,
who owes the piece nothing. Rubric, false passes, and repair order: `references/audit.md`.

```markdown
## Story Audit
| Gate | Test | Evidence | Result |
|---|---|---|---|
| S1 Format | Named, familiar format | ... | PASS/FAIL |
| S1 Break | Ending not guessable from the format | ... | PASS/FAIL |
| S2 No-ad hook | No product/logo/brand/price/CTA in 0–2s (LP: see rule) | ... | PASS/FAIL |
| S2 Open loop | Question opened ≤2s, closed in last ~20% | ... | PASS/FAIL |
| S2 Orientation | Where / who / vibe / focus in frame one | ... | PASS/FAIL |
| S2 Authority | True credential in ≤2s | ... | PASS/FAIL |
| S3 Picture | Every line passes the close-your-eyes test | ... | PASS/FAIL |
| S3 Means-end | Story is about the top of the ladder, not features | ... | PASS/FAIL |
| S4 Chekhov | Every setup in the ledger has a payoff | ... | PASS/FAIL |
| S4 No dead space | Every beat adds new information | ... | PASS/FAIL |
| S4 But/Therefore | Every beat tagged HOOK/BUT/THEREFORE/PAYOFF; no "and then" | ... | PASS/FAIL |
| S5 Retell | One-sentence retell within the limit | ... | PASS/FAIL |
| S5 Sharer | Sharer's identity line is flattering and specific | ... | PASS/FAIL |
| S5 Arousal | Surprise or humor peaks at the climax | ... | PASS/FAIL |
| F Funnel fit | Product visibility inside the stage's band | ... | PASS/FAIL |
| T Truth | Every claim, number, credential is real and sourced | ... | PASS/FAIL |
```

When a shell is available and the deliverable is saved to a file, also run
`python3 scripts/story_lint.py <file>` from this skill's folder. It checks the
mechanical gates (sections, columns, beat tags, the hook row, banned openers and
adjectives, "and then", visibility band, ledger, audit completeness, retell length).
A lint failure is a FAIL row.

---

## 7. Boundaries and hand-offs

| Need | Goes to |
|---|---|
| Brand voice, identity, generated images or motion | `superforge-brand` — read `docs/brand.md`; don't redefine voice here |
| Landing-page layout, components, responsive build | `superforge-ui` (its `references/landing-page.md` owns layout) |
| Pricing, offer design, paywall | `superforge-biz` |
| Whether a claim is lawful (ads, endorsements, health, finance) | `superforge-ship` |
| Critique of an existing script or page | run §6 as the critique, or `superforge-roast` for a broader pass |

## Artifact

Small requests (one script, one headline set, one hero) stay inline. A campaign, a
series, or a landing page that must survive the session writes
`docs/story/<slug>.md` from `assets/templates/story.md`. Worked examples that pass the
linter: `assets/examples/`.
