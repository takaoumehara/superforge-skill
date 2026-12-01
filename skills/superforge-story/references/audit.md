# Story Audit — the gate between a draft and a deliverable

The audit is a **separate pass**. Draft first; then re-read the piece as a stranger on
a phone, thumb already moving, who owes it nothing. The pass that wrote the draft
wants it to pass; this pass is looking for the reason a stranger leaves.

## 1. Rules for filling the table

- **Evidence is a quote, a timestamp, or a section name.** "Applied", "yes", "✓",
  "strong hook" are not evidence. A gate without evidence is a FAIL.
- **FAIL → rewrite → re-audit.** Up to two rewrite passes. After that, deliver with the
  remaining FAIL rows visible and one line on why. Never upgrade a FAIL to PASS
  without changing the piece.
- **Medium readings:** "≤2s" means the first 2 s of video, the headline + first two
  lines of an article, or the hero of a landing page.
- **Funnel weight changes depth, not the result.** A ToFu piece may have a light S3; it
  still needs a PASS.

## 2. Gates, tests, and common false passes

| Gate | Test | Looks like a pass, but fails |
|---|---|---|
| **S1 Format** | A named format a viewer has seen before | "A creative mini-documentary" — that's a genre, not a format |
| **S1 Break** | Write the ending a format-savvy viewer expects. The piece must not end that way | The break is in the visuals (a filter, a transition), not in the outcome |
| **S2 No-ad hook** | Freeze at 2 s / read only the headline: is there a product, logo, brand name, price, CTA, or a banned opener? (LP: is it clear *what it is*?) | Brand name in the first caption; branded intro sting; a product "accidentally" in frame; "Hey guys, welcome back"; "Are you tired of…?" |
| **S2 Open loop** | Write the question. Find where it closes. It must close in the last ~20% | The hook asks a question and the next line answers it |
| **S2 Orientation** | From frame one: where, who, vibe, what to watch | Text-on-black "You won't believe this"; context only arrives at 5 s |
| **S2 Authority** | Credential is true, visible or spoken by 2 s | Credential appears at 8 s; credential is vague ("expert") or invented |
| **S3 Picture** | Read every line with eyes closed; each must produce an image | "Amazing", "revolutionary", "best-in-class", "high-quality", "innovative", "seamless", "solution", "leverage" |
| **S3 Means-end** | Is the story about the emotional/value rung, with the product as the means? | Feature list told by a smiling person; "customer-centric" but the product is still the subject |
| **S4 Chekhov** | Every ledger setup has a payoff location | A prop or stat shown early that never returns; a headline promise the body doesn't keep |
| **S4 No dead space** | For each beat: what is new here? | Second reaction shot; "In this video I'm going to…"; recap paragraphs |
| **S4 But/Therefore** | Every beat tagged `[HOOK]` `[BUT]` `[THEREFORE]` `[PAYOFF]`; first is HOOK, last is PAYOFF; join them aloud — any AND THEN fails | Lists of tips; "Next…", "Also…"; a `[BUT]` tag on a beat with no obstacle |
| **S5 Retell** | The retell sentence fits ≤ 20 English words / ≤ 40 Japanese characters | Retell needs "and" twice; retell describes the brand, not the event |
| **S5 Sharer** | "Sharing this says I am ___" — would a person say that proudly? | "…someone who likes this brand" |
| **S5 Arousal** | Surprise or humor peaks at the climax | "Heartwarming", "informative", "calm"; the funniest moment is in the middle |
| **F Funnel fit** | Product visibility inside the band: ToFu 0–5% · MoFu 20–30% · BoFu 50%+ after the hook | ToFu piece with a "quick plug" at the end; BoFu demo with the product only in the CTA |
| **T Truth** | Every credential, number, testimonial, and result is real and sourced; paid relationships disclosed | Rounded-up view counts; composite testimonials; "doctors recommend" |

## 3. Severity when time runs out

If only one rewrite is possible, fix in this order: **T** → **S2 No-ad / Open loop** → **F** →
**S1 Break** → **S4 Chekhov** → **S5 Retell** → the rest. Truth first because it is
the only failure that can harm someone; the hook next because nothing after it is
seen if it fails.

## 4. Auditing someone else's piece

Use the same table as a critique. Lead with the single worst gate, give the rewritten
line for every FAIL, and keep the evidence column — it is what makes the critique
checkable rather than an opinion.

## 5. Mechanical check

For a deliverable saved as Markdown:

```bash
python3 scripts/story_lint.py path/to/deliverable.md
```

It checks: the header block (Medium, Brand, Funnel); the Strategic Architecture
fields; the medium's required sections and table columns; beat tags (first HOOK, last
PAYOFF, nothing else); brand name, prices, CTA words, and banned openers absent from
the hook row (video) or ToFu/MoFu headlines (article); banned abstract adjectives and
"and then" in audience-facing text; product visibility inside the funnel band; a
Chekhov ledger with every payoff filled; two A/B hook variations; all sixteen audit
gates present, each with evidence and PASS; retell length. It cannot judge whether the story is *good* — that is this file's job.
