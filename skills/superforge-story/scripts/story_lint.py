#!/usr/bin/env python3
"""Mechanical gate check for a superforge-story deliverable saved as Markdown.

Usage: python3 story_lint.py <deliverable.md> [...]

It checks structure, not quality: the header block, the Strategic Architecture,
the medium's required sections and table columns, beat tags, the hook, banned
openers and adjectives, "and then" connectors, product visibility per funnel
stage, the Chekhov ledger, A/B hooks, the sixteen Story Audit gates, and the
retell length. Exit code 1 when any check fails. Whether the story is *good* is
references/audit.md's job.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

GATES = (
    "S1 Format", "S1 Break",
    "S2 No-ad hook", "S2 Open loop", "S2 Orientation", "S2 Authority",
    "S3 Picture", "S3 Means-end",
    "S4 Chekhov", "S4 No dead space", "S4 But/Therefore",
    "S5 Retell", "S5 Sharer", "S5 Arousal",
    "F Funnel fit", "T Truth",
)
ARCHITECTURE_FIELDS = (
    "Funnel Stage & Conversion Goal", "Stolen Format & Pattern Interrupt",
    "The 2-Second Hook Breakdown", "Visual Context", "Authority Shortcut Used",
    "Information Gap Opened", "Means-End Chain", "Emotional Arc",
    "Product Visibility", "Social Currency & Share Trigger",
)
BEAT = "Story Arc & Beat Connector"
TRIGGER = "Psychological Trigger Applied"
MAIN_TABLES = {
    "video": ("Timeframe", BEAT, "Visual Direction & Framing", "Spoken Audio / Voiceover",
              "On-Screen Text / Captions", TRIGGER),
    "article": ("Section", BEAT, "Purpose", "Key Line", TRIGGER),
    "landing-page": ("Section", BEAT, "Copy", "Visual", TRIGGER, "Objection Resolved"),
}
REQUIRED_HEADINGS = {
    "video": ("Strategic Architecture", "Second-by-Second Production Script"),
    "article": ("Strategic Architecture", "Headline Options", "Outline"),
    "landing-page": ("Strategic Architecture", "Section Table", "Message-Match Note"),
}
COMMON_HEADINGS = ("Director's Cut & Retention Checklist", "Chekhov's Gun Verification",
                   "Ruthless Cut List", "A/B Hook Variations", "Story Audit")
# Columns whose text the audience actually sees or hears.
AUDIENCE_COLUMNS = {
    "video": ("Visual Direction & Framing", "Spoken Audio / Voiceover",
              "On-Screen Text / Captions"),
    "article": ("Key Line",),
    "landing-page": ("Copy",),
}
VISIBILITY = {"ToFu": (0, 5), "MoFu": (20, 30), "BoFu": (50, 100)}
BEAT_TAGS = {"[HOOK]", "[BUT]", "[THEREFORE]", "[PAYOFF]"}

AND_THEN = re.compile(r"\band then\b|そして次に|それから", re.I)
BANNED_OPENERS = re.compile(
    r"hey guys|welcome back|are you tired of|in this video,? i(?:'m| am) going to"
    r"|皆さんこんにちは|どうも[、,]?\s*\w*です|お悩みではありませんか",
    re.I,
)
BANNED_ADJECTIVES = re.compile(
    r"\b(?:amazing|revolutionary|best[- ]in[- ]class|game[- ]chang\w*|innovative"
    r"|seamless(?:ly)?|high[- ]quality|world[- ]class|synerg\w*|cutting[- ]edge)\b"
    r"|革新的|最高品質|画期的|圧倒的",
    re.I,
)
PRICE = re.compile(r"[$¥€£]\s?\d|\d[\d,]*\s?(?:円|yen|dollars?)\b", re.I)
CTA = re.compile(
    r"\b(?:buy now|shop now|order now|link in bio|use code|sign up|get yours)\b"
    r"|今すぐ|購入|ご注文|プロフィールのリンク|クーポン",
    re.I,
)
EMPTY = {"", "-", "—", "–", "yes", "ok", "applied", "pass", "done", "✓", "✔", "n/a",
         "tbd", "はい", "済", "適用"}
CJK = re.compile(r"[぀-ヿ㐀-鿿가-힯]")


def parse_tables(text: str) -> list[dict]:
    """Return every Markdown table as {'header': [...], 'rows': [[...]]}."""
    tables, block = [], []
    split = lambda row: [c.strip() for c in row.strip("|").split("|")]
    for line in text.splitlines() + [""]:
        if line.strip().startswith("|"):
            block.append(line.strip())
            continue
        if len(block) >= 2 and re.match(r"^\|[\s:|-]+\|$", block[1]):
            tables.append({"header": split(block[0]), "rows": [split(r) for r in block[2:]]})
        block = []
    return tables


def column_index(header: list[str], column: str) -> int | None:
    """Exact header match first, then a header that starts with the name
    ("Setup (hero claim / objection)" satisfies "Setup")."""
    for exact in (True, False):
        for i, name in enumerate(header):
            if (name == column) if exact else name.startswith(column + " "):
                return i
    return None


def find_table(tables: list[dict], columns: tuple[str, ...]) -> dict | None:
    for table in tables:
        if all(column_index(table["header"], col) is not None for col in columns):
            return table
    return None


def cell(table: dict, row: list[str], column: str) -> str:
    index = column_index(table["header"], column)
    return row[index] if index is not None and index < len(row) else ""


def heading_re(heading: str) -> str:
    return rf"^#+\s*(?:\d+\.\s*)?{re.escape(heading)}"


def section(text: str, heading: str) -> str:
    match = re.search(heading_re(heading) + ".*$", text, re.M)
    if not match:
        return ""
    rest = text[match.end():]
    level = len(match.group(0)) - len(match.group(0).lstrip("#"))
    end = re.search(rf"^#{{1,{level}}}\s", rest, re.M)
    return rest[: end.start()] if end else rest


def header_field(text: str, name: str) -> str:
    match = re.search(rf"\*\*{re.escape(name)}:\*\*\s*(.+?)(?:\s{{2,}}\*\*|$)", text, re.M)
    return match.group(1).strip() if match else ""


def retell_ok(retell: str) -> bool:
    if CJK.search(retell):
        return len(re.sub(r"[\s、。「」！？!?,.]", "", retell)) <= 40
    return len(retell.split()) <= 20


def lint(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    fails: list[str] = []
    tables = parse_tables(text)

    medium = header_field(text, "Medium").lower()
    brand = header_field(text, "Brand")
    funnel = header_field(text, "Funnel")
    if medium not in MAIN_TABLES:
        return [f"header: Medium must be one of {', '.join(MAIN_TABLES)} (got {medium!r})"]
    if not brand:
        fails.append("header: Brand is missing")
    if funnel not in VISIBILITY:
        fails.append(f"header: Funnel must be ToFu, MoFu, or BoFu (got {funnel!r})")

    for heading in REQUIRED_HEADINGS[medium] + COMMON_HEADINGS:
        if not re.search(heading_re(heading), text, re.M):
            fails.append(f"structure: missing section '{heading}'")
    architecture = section(text, "Strategic Architecture")
    for field in ARCHITECTURE_FIELDS:
        if field not in architecture:
            fails.append(f"architecture: missing '{field}'")

    # F Funnel fit — the stated visibility must sit inside the stage's band.
    vis = re.search(r"\*\*Product Visibility:\*\*\s*~?\s*(\d+)\s*(?:[–-]\s*(\d+))?\s*%", architecture)
    if not vis:
        fails.append("F Funnel fit: state 'Product Visibility: <n>%' in the architecture")
    elif funnel in VISIBILITY:
        low, high = VISIBILITY[funnel]
        values = [int(v) for v in vis.groups() if v]
        if not all(low <= v <= high for v in values):
            fails.append(f"F Funnel fit: {funnel} visibility must be {low}–{high}% (got {vis.group(0).split('**')[-1].strip()})")

    main = find_table(tables, MAIN_TABLES[medium])
    if not main or not main["rows"]:
        fails.append(f"structure: main table needs columns {' | '.join(MAIN_TABLES[medium])}")
    else:
        rows = main["rows"]
        beats = [cell(main, r, BEAT).strip() for r in rows]
        for i, beat in enumerate(beats):
            tags = set(re.findall(r"\[[A-Z]+\]", beat.upper()))
            if not tags or not tags <= BEAT_TAGS:
                fails.append(f"S4 But/Therefore: row {i + 1} beat must be [HOOK], [BUT], [THEREFORE], or [PAYOFF] (got {beat!r})")
        if beats and "[HOOK]" not in beats[0].upper():
            fails.append("S4 But/Therefore: the first beat must be [HOOK]")
        if beats and "[PAYOFF]" not in beats[-1].upper():
            fails.append("S4 But/Therefore: the last beat must be [PAYOFF]")
        for i, row in enumerate(rows):
            for col in AUDIENCE_COLUMNS[medium]:
                value = cell(main, row, col)
                if AND_THEN.search(value):
                    fails.append(f"S4 But/Therefore: 'and then' in row {i + 1} ({col})")
                if BANNED_ADJECTIVES.search(value):
                    word = BANNED_ADJECTIVES.search(value).group(0)
                    fails.append(f"S3 Picture: banned abstraction '{word}' in row {i + 1} ({col})")
        hook = " ".join(cell(main, rows[0], c) for c in AUDIENCE_COLUMNS[medium])
        if BANNED_OPENERS.search(hook):
            fails.append(f"S2 No-ad hook: banned opener '{BANNED_OPENERS.search(hook).group(0)}' in the hook")
        if medium == "video":
            if not re.match(r"^0\s*[–-]\s*[12](?:\.\d)?\s*s", cell(main, rows[0], "Timeframe")):
                fails.append("S2: first script row must be the 0–2s hook")
            if brand and brand.lower() in hook.lower():
                fails.append(f"S2 No-ad hook: brand '{brand}' appears in the 0–2s row")
            if PRICE.search(hook):
                fails.append("S2 No-ad hook: a price appears in the 0–2s row")
            if CTA.search(hook):
                fails.append("S2 No-ad hook: a call to action appears in the 0–2s row")

    if medium == "article":
        options = re.findall(r"^\s*\d+\.\s+(.+)$", section(text, "Headline Options"), re.M)
        if len(options) < 3:
            fails.append("S1: article needs at least 3 numbered headline options")
        if funnel != "BoFu" and brand and any(brand.lower() in o.lower() for o in options):
            fails.append(f"S2 No-ad hook: brand '{brand}' appears in a ToFu/MoFu headline")
    draft = section(text, "Draft")
    if AND_THEN.search(draft):
        fails.append("S4 But/Therefore: 'and then' in the draft")
    if BANNED_ADJECTIVES.search(draft):
        fails.append(f"S3 Picture: banned abstraction '{BANNED_ADJECTIVES.search(draft).group(0)}' in the draft")

    ab = re.findall(r"^\s*\d+\.\s+\S", section(text, "A/B Hook Variations"), re.M)
    if len(ab) < 2:
        fails.append("checklist: A/B Hook Variations needs 2 numbered alternatives")
    cuts = re.findall(r"^\s*[-*]\s+\S", section(text, "Ruthless Cut List"), re.M)
    if not cuts:
        fails.append("checklist: Ruthless Cut List is empty")

    ledger = find_table(tables, ("Setup", "Payoff"))
    if not ledger or not ledger["rows"]:
        fails.append("S4 Chekhov: Chekhov's Gun Verification table (Setup | Payoff) is missing or empty")
    else:
        for i, row in enumerate(ledger["rows"]):
            payoff = cell(ledger, row, "Payoff").strip()
            if payoff.lower() in EMPTY or "{{" in payoff:
                fails.append(f"S4 Chekhov: ledger row {i + 1} has no payoff")

    audit = find_table(tables, ("Gate", "Evidence", "Result"))
    if not audit:
        fails.append("audit: Story Audit table (Gate | Test | Evidence | Result) is missing")
    else:
        seen = {cell(audit, row, "Gate"): row for row in audit["rows"]}
        for gate in GATES:
            row = seen.get(gate)
            if row is None:
                fails.append(f"audit: gate '{gate}' is missing")
                continue
            evidence = cell(audit, row, "Evidence").strip()
            if evidence.lower() in EMPTY or len(evidence) < 4:
                fails.append(f"audit: gate '{gate}' has no evidence")
            if cell(audit, row, "Result").strip().upper() != "PASS":
                fails.append(f"audit: gate '{gate}' is not PASS")

    match = re.search(r"\*\*Social Currency & Share Trigger:\*\*\s*[\"“「](.+?)[\"”」]", architecture)
    if not match:
        fails.append("S5 Retell: quote the one-sentence retell in 'Social Currency & Share Trigger'")
    elif not retell_ok(match.group(1)):
        fails.append("S5 Retell: retell exceeds 20 words / 40 CJK characters")
    return fails


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    status = 0
    for name in argv:
        fails = lint(Path(name))
        if fails:
            status = 1
            print(f"FAIL {name}: {len(fails)} issue(s)")
            for item in fails:
                print(f"  - {item}")
        else:
            print(f"PASS {name}: all mechanical story gates hold")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
