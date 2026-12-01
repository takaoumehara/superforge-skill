# Landing-Page Playbook — the story layer on top of the layout

`superforge-ui/references/landing-page.md` owns the page's layout, section order,
and build. This file owns what the page **says** and in what narrative order. Run
this first, then hand the section table to `superforge-ui`.

A landing page is the one medium where several video rules **invert**, because the
visitor has already stopped: an ad, a post, or a search result did Step 1 for you.
Getting the inversions right is the difference between applying the method and
cargo-culting it.

---

## 1. Stop — message match, not a new format

- The visitor's prediction was set by **whatever they clicked.** The hero must
  continue that exact story — same promise, same words, same visual world. A
  mismatch reads as "wrong page" and they leave.
- So the "familiar format" on a landing page is *the ad's own format, continued*.
  Write a **message-match note**: the ad's hook → the hero's headline → shared words.
- The pattern break moves **down the page**: the proof, the demo, or the
  comparison is where the visitor's expectation gets broken.

## 2. Stay — clarity first, curiosity second (inversion)

| Video rule | Landing-page version | Why |
|---|---|---|
| No product in the first 2 s | **Say what it is and what it does in the hero.** BoFu/MoFu pages show the real product above the fold | A visitor who can't tell what's offered in ~5 s leaves; curiosity about *what the product is* costs conversions |
| Open a question, answer at the end | Open the loop about **how / why it works** or **what your result will be**, never about what is being sold | The gap must sit on top of clarity, not replace it |
| Credential in 2 s | **Proof strip** directly under the hero: real logos, a real number, a rating with its count | Same authority shortcut, borrowed credibility |
| Orientation | Hero answers: for whom, what outcome, how fast, at what cost | Same four questions |

**Exception — story pages (pattern L4) for ToFu social traffic:** the page continues
the video's story, and the pitch arrives only after the reader is transported. The
no-ad rule then applies to the first screen just as in video.

## 3. Feel — outcomes over features

- **Ladder every feature** (`references/science.md` §8). Features go in a table
  lower down; headlines and subheads speak from the emotional rung.
  "AES-256 encryption" → "Your client files are safe" → "Sleep through the audit".
- **Visualise the after.** A real customer, a real screenshot of their result, a
  before/after with dates. Stock illustrations of "people collaborating" fail the
  close-your-eyes test.
- **Testimonials are scenes**, not adjectives: name, role, the situation before, the
  moment it changed. Only real ones, with permission.

## 4. Finish — every promise in the hero gets paid

- **Chekhov ledger for the hero:** each claim in the headline and subhead has a
  section that proves it. A claim with no proof section is cut from the hero.
- **Objection ledger (BoFu):** list the biggest hesitation (price, switching effort,
  trust, "will it work for me"). Raise it early — in the visitor's words — and resolve
  it completely before the final CTA. The `Objection Resolved` column tracks this.
- **But/Therefore between sections** (tag each `[HOOK]` `[BUT]` `[THEREFORE]` `[PAYOFF]`): Problem → *but* the usual fix fails → *therefore*
  this approach → *but* you might worry about X → *therefore* here's the guarantee.
- **New-information rule:** a section that repeats the hero in different words is cut.
- **The final CTA pays off the open loop** — the visitor's result, the demo, the
  answer — and restates the hero's claim in one line.

## 5. Send — social currency for the person who forwards it

- **B2B:** the sharer is the internal champion. Give them the one sentence they'll
  paste to their boss ("It cuts our close from 5 days to 2, and it's SOC 2") and a
  screenshot-worthy number. Sharing it should make *them* look like the person who
  found the answer.
- **B2C:** a result worth posting (a quiz outcome, a calculator figure, a before/after)
  and a frictionless share or referral path.
- **Retell line:** what a visitor would say about the page/product to a friend.

## 6. Deliverable template

```markdown
**Medium:** landing-page
**Brand:** <name>          **Funnel:** <ToFu|MoFu|BoFu>
**Audience:** <who + core pain/desire>
**Talent/Byline/Traffic:** <traffic source + its hook>

## 1. Strategic Architecture
- **Funnel Stage & Conversion Goal:** ...
- **Stolen Format & Pattern Interrupt:** <page pattern L1–L7> → <prediction> → <subversion, and in which section>
- **The 2-Second Hook Breakdown:** (the hero)
  - *Visual Context (Where / Who / Vibe / Focus):* ...
  - *Authority Shortcut Used:* ...
  - *Information Gap Opened:* "<how / why / your-result question>" — closed at <section>
- **Means-End Chain (Customer Hero):** ...
- **Emotional Arc:** ...
- **Product Visibility:** <n>% — <where>
- **Social Currency & Share Trigger:** "<retell>" · Sharing this says I am <...>

## 2. Section Table
| Section | Story Arc & Beat Connector | Copy | Visual | Psychological Trigger Applied | Objection Resolved |
|---|---|---|---|---|---|
| Hero | [HOOK] | H1 / subhead / CTA | real product or result | [Orientation] [Information Gap] | — |
| Proof strip | [THEREFORE] | ... | ... | [Authority Shortcut] | "Is this legit?" |
| ... | [BUT] / [THEREFORE] | ... | ... | ... | ... |
| Final CTA | [PAYOFF] | ... | ... | [Chekhov Payoff] | ... |

## 3. Message-Match Note
Ad/post hook: "..." → Hero H1: "..." → Shared words: ...

## 4. Director's Cut & Retention Checklist
### Chekhov's Gun Verification
| Setup (hero claim / objection) | Where | Payoff (proof) | Where |
|---|---|---|---|
### Ruthless Cut List
- <section or line that repeats the hero> — because ...
### A/B Hook Variations
1. <alternative hero: H1 + visual> — [hook type]
2. <alternative hero> — [hook type]

## Story Audit
(table from SKILL.md §6 — S2 No-ad reads "product is clear in the hero; the gap is about how / why / your result")
```

Then hand the section table to `superforge-ui` for layout and build.
