#!/usr/bin/env python3
"""Validate Superforge's public docs, diagrams, portfolio, and Claude.ai ZIP."""

from __future__ import annotations

import argparse
import posixpath
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parent.parent

READMES = (
    "README.md",
    "README.ja.md",
    "README.es.md",
    "README.ko.md",
    "README.zh-CN.md",
)

LOCALES = ("", ".ja", ".es", ".ko", ".zh-CN")
DIAGRAMS = tuple(
    f"assets/superforge-{family}{locale}.svg"
    for family in ("map", "models")
    for locale in LOCALES
)

SPECIALISTS = (
    "superforge-brain",
    "superforge-biz",
    "superforge-brand",
    "superforge-story",
    "superforge-roast",
    "superforge-dev",
    "superforge-ui",
    "superforge-scroll",
    "superforge-a11y",
    "superforge-test",
    "superforge-debug",
    "superforge-secure",
    "superforge-verify",
    "superforge-ship",
    "superforge-handoff",
)

CONTRACT_COMMENT = "<!-- superforge-contract: phase-once auto-route follow-up -->"
README_TOKENS = (
    "`superforge quick`",
    "`superforge build`",
    "`superforge ship`",
    "Small",
    "Medium",
    "Large",
    "superforge-claude-web.zip",
)

STALE_MODEL_PATTERN = re.compile(
    r"(?:Opus|Sonnet|Haiku|Gemini|Kimi|GPT)[ -]?(?:\d|Flash|Pro)", re.IGNORECASE
)
LEGACY_BUNDLED_RESOURCE_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_/-])(?:skills/)?"
    r"superforge-[a-z-]+/references/\s*[A-Za-z0-9_./-]+\.md"
)
BUNDLED_RESOURCE_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_/-])"
    r"specialists/superforge-[a-z-]+/references/[A-Za-z0-9_./-]+\.md"
)


def read(relative: str) -> str:
    path = ROOT / relative
    if not path.is_file():
        raise FileNotFoundError(relative)
    return path.read_text(encoding="utf-8")


def check_readmes(errors: list[str]) -> None:
    for relative in READMES:
        try:
            content = read(relative)
        except FileNotFoundError:
            errors.append(f"missing README: {relative}")
            continue

        if CONTRACT_COMMENT not in content:
            errors.append(f"{relative}: missing phase-once/auto-route/follow-up contract")
        for token in README_TOKENS:
            if token not in content:
                errors.append(f"{relative}: missing public contract token {token}")
        for specialist in SPECIALISTS:
            if specialist not in content:
                errors.append(f"{relative}: missing specialist route {specialist}")
        if len(content.splitlines()) > 280:
            errors.append(f"{relative}: exceeds the 280-line public README ceiling")


def check_diagrams(errors: list[str]) -> None:
    for relative in DIAGRAMS:
        try:
            content = read(relative)
        except FileNotFoundError:
            errors.append(f"missing diagram: {relative}")
            continue
        if "<title" not in content or "<desc" not in content:
            errors.append(f"{relative}: must include accessible title and description")
        if STALE_MODEL_PATTERN.search(content):
            errors.append(f"{relative}: contains a fixed model/version routing claim")
        for token in ("quick", "build", "ship"):
            if token not in content:
                errors.append(f"{relative}: missing stable mode label {token}")


def check_marketplace(errors: list[str]) -> None:
    """Every specialist must also be installable on its own from the marketplace."""
    import json

    try:
        market = json.loads(read(".claude-plugin/marketplace.json"))
    except (FileNotFoundError, ValueError) as exc:
        errors.append(f"marketplace.json unreadable: {exc}")
        return
    entries = {plugin.get("name"): plugin for plugin in market.get("plugins", [])}
    if "superforge-skills" not in entries:
        errors.append("marketplace.json: missing the full-suite plugin superforge-skills")
    for specialist in SPECIALISTS:
        entry = entries.get(specialist)
        if entry is None:
            errors.append(f"marketplace.json: missing single-skill plugin {specialist}")
            continue
        source = entry.get("source", {})
        if not isinstance(source, dict) or source.get("source") != "git-subdir" \
                or source.get("path") != f"skills/{specialist}":
            errors.append(f"marketplace.json: {specialist} must be a git-subdir source at skills/{specialist}")


def check_portfolio(errors: list[str]) -> None:
    relative = "PORTFOLIO_CASE_STUDY.ja.md"
    try:
        content = read(relative)
    except FileNotFoundError:
        errors.append(f"missing portfolio case study: {relative}")
        return

    required = (
        "## エグゼクティブサマリー",
        "## 入口の肥大化が、小さな作業にも固定費を生んだ",
        "## Thin Routerで、必要な専門性だけを遅れて読む",
        "## 使い方は、フェーズの最初に一度だけ",
        "## 14の専門スキルを、一つの入口から選ぶ",
        "## ルールと配布構造を自動検査する",
        "## 静的検査だけでは、実利用の効果までは証明できない",
        "## ポートフォリオ掲載用コピー",
        "345行",
        "99行",
        "2,643語",
        "713語",
        "superforge-claude-web.zip",
    )
    for marker in required:
        if marker not in content:
            errors.append(f"{relative}: missing {marker}")


def check_zip(errors: list[str], zip_path: Path) -> None:
    if not zip_path.is_file():
        errors.append(f"missing Claude.ai bundle: {zip_path}")
        return

    try:
        with zipfile.ZipFile(zip_path) as archive:
            names = archive.namelist()
            bad = archive.testzip()
            if bad:
                errors.append(f"{zip_path.name}: corrupt entry {bad}")

            for name in names:
                path = PurePosixPath(name)
                if path.is_absolute() or ".." in path.parts:
                    errors.append(f"{zip_path.name}: unsafe path {name}")

            roots = {PurePosixPath(name).parts[0] for name in names if name}
            if roots != {"superforge"}:
                errors.append(f"{zip_path.name}: expected only top-level superforge/, got {sorted(roots)}")

            required = {
                "superforge/SKILL.md",
                "superforge/README-WEB.md",
                "superforge/PROVENANCE.md",
                "superforge/LICENSE",
                "superforge/references/claude-web.md",
                "superforge/specialists/superforge-ui/references/library-discovery.md",
            }
            required.update(
                f"superforge/specialists/{name}/GUIDE.md" for name in SPECIALISTS
            )
            for name in sorted(required):
                if name not in names:
                    errors.append(f"{zip_path.name}: missing {name}")

            nested_skill_files = [
                name
                for name in names
                if name.endswith("/SKILL.md") and name != "superforge/SKILL.md"
            ]
            if nested_skill_files:
                errors.append(
                    f"{zip_path.name}: nested SKILL.md files must be GUIDE.md: {nested_skill_files}"
                )

            forbidden = ("/evals/", "__pycache__", ".pyc", "node_modules", "workflows/")
            for name in names:
                if any(part in name for part in forbidden):
                    errors.append(f"{zip_path.name}: forbidden packaged path {name}")

            if "superforge/SKILL.md" in names:
                router = archive.read("superforge/SKILL.md").decode("utf-8")
                if "Claude.ai bundle fallback" not in router:
                    errors.append(f"{zip_path.name}: router lacks Claude.ai bundle fallback")
                parts = router.split("---\n", 2)
                if len(parts) < 3:
                    errors.append(f"{zip_path.name}: router lacks valid YAML frontmatter")
                else:
                    match = re.search(
                        r"^description:\s*>-?\s*\n((?:^[ \t].*\n?|\n)*)",
                        parts[1],
                        re.M,
                    )
                    description = (
                        " ".join(line.strip() for line in match.group(1).splitlines()).strip()
                        if match
                        else ""
                    )
                    if not description or len(description) > 200:
                        errors.append(
                            f"{zip_path.name}: root description is {len(description)} characters; maximum is 200"
                        )
            if "superforge/PROVENANCE.md" in names:
                provenance = archive.read("superforge/PROVENANCE.md").decode("utf-8")
                if "WORKING TREE WAS DIRTY" in provenance:
                    errors.append(f"{zip_path.name}: provenance was generated from a dirty tree")
                if not re.search(r"Cut from `[0-9a-f]{7,40}` \(\d{4}-\d{2}-\d{2}\)", provenance):
                    errors.append(f"{zip_path.name}: provenance lacks a source commit and date")

            name_set = set(names)
            markdown_link = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
            for name in names:
                if not name.lower().endswith(".md"):
                    continue
                content = archive.read(name).decode("utf-8", errors="replace")
                for target in LEGACY_BUNDLED_RESOURCE_PATTERN.findall(content):
                    errors.append(
                        f"{zip_path.name}: unconverted specialist resource in "
                        f"{name}: {target}"
                    )
                for target in BUNDLED_RESOURCE_PATTERN.findall(content):
                    resolved = posixpath.join("superforge", target)
                    if resolved not in name_set:
                        errors.append(
                            f"{zip_path.name}: missing specialist resource in "
                            f"{name}: {target}"
                        )
                for raw_target in markdown_link.findall(content):
                    target = raw_target.split("#", 1)[0].split("?", 1)[0].strip()
                    if not target or target.startswith(("#", "/", "mailto:")) or "://" in target:
                        continue
                    resolved = posixpath.normpath(
                        posixpath.join(posixpath.dirname(name), target)
                    )
                    if resolved not in name_set and not any(
                        entry.startswith(resolved.rstrip("/") + "/") for entry in names
                    ):
                        errors.append(
                            f"{zip_path.name}: broken relative link in {name}: {raw_target}"
                        )
    except zipfile.BadZipFile:
        errors.append(f"{zip_path.name}: not a valid ZIP archive")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--skip-zip", action="store_true", help="validate sources before building the archive"
    )
    parser.add_argument(
        "--zip",
        type=Path,
        default=ROOT / "dist" / "superforge-claude-web.zip",
        help="archive to validate",
    )
    args = parser.parse_args()

    errors: list[str] = []
    check_readmes(errors)
    check_diagrams(errors)
    check_marketplace(errors)
    check_portfolio(errors)
    if not args.skip_zip:
        check_zip(errors, args.zip.resolve())

    if errors:
        print("FAIL: public release contract", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    suffix = "sources" if args.skip_zip else "sources + Claude.ai bundle"
    print(f"PASS: public release contract ({suffix})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
