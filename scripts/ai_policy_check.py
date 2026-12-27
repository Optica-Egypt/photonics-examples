"""Automated AI Usage Policy screening for Optica Egypt repositories.

This tool supports human maintainers in upholding educational integrity and
scientific rigour. Automated checks are not infallible: hard violations flag
explicit AI markers or missing human-authorship attestations on prohibited
small/starter tasks, while heuristic signals flag submissions for a polite
human review and walkthrough.

Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

POLICY_URL = "https://github.com/Optica-Egypt/.github/blob/main/AI_USAGE_POLICY.md"
STRICT_LABELS = {"good first issue", "no-ai", "small-problem", "photonics-example"}
REVIEW_SCORE_THRESHOLD = 4

AI_COMMIT_PATTERNS = [
    re.compile(r"\bco-authored-by\s*:[^\n]*\b(claude|anthropic|chatgpt|openai|copilot|cursoragent|cursor\.sh|windsurf|codeium|aider|devin|swe-agent|gemini)\b", re.IGNORECASE),
    re.compile(r"\bgenerated-(?:by|with)\s*:[^\n]*\b(claude|anthropic|chatgpt|openai|copilot|cursor|windsurf|codeium|aider|devin|gemini|ai|llm)\b", re.IGNORECASE),
    re.compile(r"\b(generated\s+(?:with|by)\s+(?:claude(?:\s+code)?|chatgpt|github\s+copilot|copilot|gemini|cursor|windsurf|aider|ai)|copilot@github\.com|noreply@anthropic\.com|gemini-code-assist)\b", re.IGNORECASE),
]

AI_CONFIG_PATHS = (
    ".cursorrules",
    ".cursorignore",
    ".windsurfrules",
    ".clinerules",
    "claude.md",
    "prompt.md",
    ".github/copilot-instructions.md",
)

AI_CONFIG_PREFIXES = (
    ".cursor/",
    ".claude/",
    ".aider",
)

EXPLICIT_AI_MARKERS = [
    re.compile(r"\bgenerated\s+by\s+(?:chatgpt|claude|copilot|github\s+copilot|gemini|an?\s+ai|openai)\b", re.IGNORECASE),
    re.compile(r"\bwritten\s+by\s+(?:chatgpt|claude|copilot|github\s+copilot|gemini|an?\s+ai)\b", re.IGNORECASE),
    re.compile(r"\bas\s+an\s+ai(?:\s+language)?\s+model\b", re.IGNORECASE),
    re.compile(r"\bhere\s+is\s+the\s+(?:complete|full)\s+python\s+script\b", re.IGNORECASE),
]

AI_DISCLOSURE_PATTERNS = [
    re.compile(r"\bi\s+used\s+(?:chatgpt|claude|copilot|github\s+copilot|gemini|cursor|windsurf|an?\s+llm|generative\s+ai|ai)\b", re.IGNORECASE),
    re.compile(r"\bused\s+(?:chatgpt|claude|copilot|github\s+copilot|gemini|cursor|windsurf)\s+to\b", re.IGNORECASE),
    re.compile(r"\bwith\s+the\s+help\s+of\s+(?:chatgpt|claude|copilot|gemini|ai|an?\s+llm)\b", re.IGNORECASE),
    re.compile(r"\bassisted\s+by\s+(?:chatgpt|claude|copilot|gemini|cursor|windsurf|generative\s+ai|an?\s+llm)\b", re.IGNORECASE),
]

LLM_PROSE_CLICHES = [
    "delve into",
    "in the realm of",
    "tapestry of",
    "leveraging the power of",
    "seamless integration",
    "comprehensive overview",
    "it is important to note that",
    "it's worth noting that",
    "certainly! here",
    "sure! here is",
    "let's dive into",
    "in summary, this implementation",
    "hope this helps",
    "happy coding",
]

OBVIOUS_COMMENT_PATTERNS = [
    re.compile(r"^\s*#\s*import\s+(?:necessary|required)\s+(?:libraries|modules|packages)\b", re.IGNORECASE),
    re.compile(r"^\s*#\s*define\s+(?:the\s+)?(?:constants|parameters)\b", re.IGNORECASE),
    re.compile(r"^\s*#\s*main\s+execution\s+block\b", re.IGNORECASE),
    re.compile(r"^\s*#\s*run\s+the\s+main\s+function\b", re.IGNORECASE),
    re.compile(r"^\s*#\s*print\s+the\s+results?\b", re.IGNORECASE),
    re.compile(r"^\s*#\s*calculate\s+the\b", re.IGNORECASE),
    re.compile(r"^\s*#\s*check\s+if\s+the\s+script\s+is\s+run\s+directly\b", re.IGNORECASE),
]

GENERIC_COMMIT_MESSAGES = {
    "add code",
    "add file",
    "add files",
    "add example",
    "initial commit",
    "update",
    "updates",
    "fix",
    "fixes",
    "submit",
    "submission",
}

ATTESTATION_CHECK_RE = re.compile(
    r"-\s*\[[xX]\]\s*[^\n]*written\s+and\s+verified\s+by\s+me\s+without\s+generative\s+ai",
    re.IGNORECASE,
)

DERIVATION_SECTION_RE = re.compile(
    r"##\s*Derivation\s+and\s+Verification\s+in\s+Your\s+Own\s+Words\s*\n(.*?)(?=\n##\s|\Z)",
    re.IGNORECASE | re.DOTALL,
)

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")

PLACEHOLDER_WORDS = {
    "governing",
    "equation",
    "physical",
    "principle",
    "or",
    "approximation",
    "used",
    "units",
    "parameter",
    "ranges",
    "and",
    "limiting",
    "case",
    "checked",
    "how",
    "you",
    "ran",
    "tested",
    "debugged",
    "the",
    "submission",
    "briefly",
    "explain",
    "physics",
    "implementation",
    "without",
    "copying",
    "boilerplate",
    "one",
}


def _norm_rel(rel_path: str) -> str:
    norm = rel_path.replace("\\", "/")
    while norm.startswith("./"):
        norm = norm[2:]
    return norm


def _is_ai_config_path(rel_path: str) -> bool:
    norm = _norm_rel(rel_path).lower()
    if norm in AI_CONFIG_PATHS:
        return True
    base = Path(norm).name
    if base in (".cursorrules", ".cursorignore", ".windsurfrules", ".clinerules", "claude.md", "prompt.md"):
        return True
    return any(norm.startswith(prefix) or f"/{prefix}" in norm for prefix in AI_CONFIG_PREFIXES)


def _count_derivation_words(body: str) -> int:
    match = DERIVATION_SECTION_RE.search(body or "")
    if not match:
        return 0
    raw = match.group(1)
    cleaned_lines = []
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("- ") and stripped.endswith(":"):
            continue
        if stripped.lower().startswith("briefly explain the physics"):
            continue
        cleaned_lines.append(stripped)
    words = re.findall(r"[A-Za-z0-9_]+", " ".join(cleaned_lines))
    meaningful = [w for w in words if w.lower() not in PLACEHOLDER_WORDS or len(words) >= 35]
    return len(meaningful)


def _count_llm_cliches(text: str) -> list[str]:
    lower = (text or "").lower()
    return [phrase for phrase in LLM_PROSE_CLICHES if phrase in lower]


def _has_verification_check(content: str) -> bool:
    return bool(re.search(r"\b(assert|isclose|unittest|pytest)\b", content))


def _has_placeholder_marker(content: str) -> bool:
    return bool(re.search(r"\b(TODO|FIXME|placeholder)\b", content, re.IGNORECASE))


def _build_markdown_report(result: dict[str, Any]) -> str:
    status = result["status"]
    score = result["score"]
    strict = result["strict_small_issue"]
    if status == "fail":
        heading = "AI Policy Check: Violation Detected"
        summary = (
            "This submission triggered a hard rule under the Optica Egypt AI Usage and "
            "Academic Integrity Policy. Automated checks assist human maintainers; please "
            "review the findings below and address them before requesting re-review."
        )
    elif status == "review":
        heading = "AI Policy Check: Needs Human Verification"
        summary = (
            "No hard AI marker was found, but heuristic patterns flagged this submission "
            "for closer human review and an author walkthrough. Automated screening is not "
            "an infallible detector; maintainers make the final scientific decision."
        )
    else:
        heading = "AI Policy Check: Passed"
        summary = (
            "No prohibited AI markers or review flags were detected. Maintainers may still "
            "ask brief physics or verification questions during normal review."
        )

    lines = [f"### {heading}", "", summary, ""]
    lines.append(f"- **Status**: `{status}`")
    lines.append(f"- **Strict small/starter mode**: `{'yes' if strict else 'no'}`")
    lines.append(f"- **Heuristic risk score**: `{score}` (review threshold: `{REVIEW_SCORE_THRESHOLD}`)")
    if result["recommended_labels"]:
        labels_str = ", ".join(f"`{lbl}`" for lbl in result["recommended_labels"])
        lines.append(f"- **Suggested labels**: {labels_str}")
    lines.append(f"- **Policy**: [AI Usage and Academic Integrity Policy]({POLICY_URL})")
    lines.append("")

    if result["hard_violations"]:
        lines.append("#### Hard Policy Violations")
        for item in result["hard_violations"]:
            lines.append(f"- **`{item['rule']}`**: {item['detail']}")
        lines.append("")

    if result["heuristic_flags"]:
        lines.append("#### Heuristic Review Signals")
        for item in result["heuristic_flags"]:
            lines.append(f"- **`{item['rule']}`** (+{item['weight']}): {item['detail']}")
        lines.append("")

    if status in ("fail", "review"):
        lines.append("#### Maintainer Walkthrough Questions")
        lines.append("1. What governing physical equation, sign convention, or approximation did you use?")
        lines.append("2. What are the units, parameter ranges, and one analytic limit or benchmark check?")
        lines.append("3. What bug, convergence test, or edge case did you encounter and fix while writing this?")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def _finalize_result(
    mode: str,
    strict_small_issue: bool,
    hard_violations: list[dict[str, Any]],
    heuristic_flags: list[dict[str, Any]],
) -> dict[str, Any]:
    score = sum(item["weight"] for item in heuristic_flags)
    labels: list[str] = []
    if hard_violations:
        status = "fail"
        labels.append("ai-policy-violation")
    elif score >= REVIEW_SCORE_THRESHOLD:
        status = "review"
        labels.append("needs-human-verification")
    else:
        status = "pass"

    result: dict[str, Any] = {
        "mode": mode,
        "status": status,
        "strict_small_issue": strict_small_issue,
        "score": score,
        "hard_violations": hard_violations,
        "heuristic_flags": heuristic_flags,
        "recommended_labels": labels,
    }
    result["markdown"] = _build_markdown_report(result)
    return result


def analyze_pr(data: dict[str, Any]) -> dict[str, Any]:
    """Pure analyzer for a pull request payload.

    Expected keys (all optional):
      title, body, labels (list[str]), commits (list[str]),
      changed_files (list[str]), added_lines_by_file (dict[str, list[str]]),
      strict_small_issue (bool).
    """
    title = str(data.get("title") or "")
    body = str(data.get("body") or "")
    labels = {str(lbl).strip().lower() for lbl in (data.get("labels") or [])}
    commits = [str(msg) for msg in (data.get("commits") or [])]
    changed_files = [str(p) for p in (data.get("changed_files") or [])]
    added_lines_by_file: dict[str, list[str]] = {
        str(k): [str(line) for line in v]
        for k, v in (data.get("added_lines_by_file") or {}).items()
    }

    touches_examples = any(
        _norm_rel(p).startswith("examples/")
        for p in changed_files
    )
    strict = bool(
        data.get("strict_small_issue")
        or touches_examples
        or bool(labels.intersection(STRICT_LABELS))
    )

    hard: list[dict[str, Any]] = []
    heur: list[dict[str, Any]] = []

    # 1. AI commit trailers and messages
    for msg in commits:
        for pat in AI_COMMIT_PATTERNS:
            m = pat.search(msg)
            if m:
                hard.append({
                    "rule": "ai-commit-trailer",
                    "detail": f"Commit message references an AI tool or co-author (`{m.group(0).strip()[:80]}`).",
                })
                break

    # 2. AI tool configuration or prompt files
    flagged_configs = [p for p in changed_files if _is_ai_config_path(p)]
    if flagged_configs:
        hard.append({
            "rule": "ai-config-artifact",
            "detail": "PR adds or modifies AI tool config/prompt file(s): " + ", ".join(f"`{p}`" for p in flagged_configs) + ".",
        })

    # 3. Explicit AI generation markers in PR text or added code/doc lines
    marker_hits: list[str] = []
    for source_label, text in [("PR title/body", f"{title}\n{body}")]:
        for pat in EXPLICIT_AI_MARKERS:
            m = pat.search(text)
            if m:
                marker_hits.append(f"{source_label}: `{m.group(0).strip()[:80]}`")
                break
    for fpath, lines in added_lines_by_file.items():
        if Path(fpath).name in ("ai_policy_check.py", "test_ai_policy_check.py", "AI_USAGE_POLICY.md"):
            continue
        joined = "\n".join(lines)
        for pat in EXPLICIT_AI_MARKERS:
            m = pat.search(joined)
            if m:
                marker_hits.append(f"`{fpath}`: `{m.group(0).strip()[:80]}`")
                break
    if marker_hits:
        hard.append({
            "rule": "explicit-ai-code-marker",
            "detail": "Explicit AI-generation marker found in " + "; ".join(marker_hits) + ".",
        })

    # 4. Strict small/starter issue rules
    if strict:
        has_attestation = bool(ATTESTATION_CHECK_RE.search(body))
        deriv_words = _count_derivation_words(body)
        if not has_attestation or deriv_words < 20:
            missing = []
            if not has_attestation:
                missing.append("checked human-authorship attestation (`- [x] This submission was written and verified by me without generative AI tools...`)")
            if deriv_words < 20:
                missing.append(f"`## Derivation and Verification in Your Own Words` section with at least 20 real words (found {deriv_words})")
            hard.append({
                "rule": "missing-human-attestation",
                "detail": "Missing required Tier 1 evidence: " + " and ".join(missing) + ".",
            })

        disclosed_hits = []
        for pat in AI_DISCLOSURE_PATTERNS:
            m = pat.search(body)
            if m:
                disclosed_hits.append(m.group(0).strip()[:80])
        if disclosed_hits:
            hard.append({
                "rule": "ai-disclosed-on-prohibited-task",
                "detail": f"PR discloses generative AI use on a prohibited small/starter task (`{disclosed_hits[0]}`).",
            })

    # 5. Heuristic: LLM prose cliches in PR text and added markdown/code comments
    prose_corpus = "\n".join([title, body])
    cliches = _count_llm_cliches(prose_corpus)
    if cliches:
        weight = min(len(cliches) * 2, 6)
        heur.append({
            "rule": "llm-prose-cliches",
            "weight": weight,
            "detail": "Repetitive boilerplate phrasing found: " + ", ".join(f"`{c}`" for c in cliches[:4]) + ".",
        })

    # 6. Heuristic: Decorative emojis in added Python lines
    emoji_count = 0
    for fpath, lines in added_lines_by_file.items():
        if not fpath.endswith(".py") or Path(fpath).name in ("ai_policy_check.py", "test_ai_policy_check.py"):
            continue
        for line in lines:
            emoji_count += len(EMOJI_RE.findall(line))
    if emoji_count >= 2:
        heur.append({
            "rule": "emoji-in-scientific-code",
            "weight": 3,
            "detail": f"Found {emoji_count} decorative emoji character(s) in added Python code.",
        })

    # 7. Heuristic: Comments trivially restating Python syntax
    obvious_count = 0
    for fpath, lines in added_lines_by_file.items():
        if not fpath.endswith(".py") or Path(fpath).name in ("ai_policy_check.py", "test_ai_policy_check.py"):
            continue
        for line in lines:
            if any(pat.search(line) for pat in OBVIOUS_COMMENT_PATTERNS):
                obvious_count += 1
    if obvious_count >= 3:
        heur.append({
            "rule": "restate-obvious-comments",
            "weight": 2,
            "detail": f"Found {obvious_count} comments that trivially restate Python syntax.",
        })

    # 8. Heuristic: Missing numerical verification check in added examples/*.py
    missing_check_files = []
    for fpath, lines in added_lines_by_file.items():
        norm = _norm_rel(fpath)
        if norm.startswith("examples/") and norm.endswith(".py"):
            content = "\n".join(lines)
            if not _has_verification_check(content) or _has_placeholder_marker(content):
                missing_check_files.append(norm)
    if missing_check_files:
        heur.append({
            "rule": "missing-verification-check",
            "weight": 2,
            "detail": "Example Python file lacks verification (`assert`/`isclose`/`unittest`) or contains TODO/placeholder: " + ", ".join(f"`{f}`" for f in missing_check_files) + ".",
        })

    # 9. Heuristic: Suspicious single-commit burst dump on examples/
    total_example_lines = sum(
        len(lines)
        for fpath, lines in added_lines_by_file.items()
        if _norm_rel(fpath).startswith("examples/")
    )
    if len(commits) == 1 and total_example_lines >= 220:
        first_line = commits[0].splitlines()[0].strip().lower()
        word_count = len(first_line.split())
        if word_count <= 3 or first_line in GENERIC_COMMIT_MESSAGES:
            heur.append({
                "rule": "suspicious-burst-submission",
                "weight": 2,
                "detail": f"Single commit adds {total_example_lines} lines under `examples/` with generic message `{first_line}`.",
            })

    return _finalize_result("pr", strict, hard, heur)


def analyze_issue(data: dict[str, Any]) -> dict[str, Any]:
    """Pure analyzer for an issue payload."""
    title = str(data.get("title") or "")
    body = str(data.get("body") or "")
    labels = {str(lbl).strip().lower() for lbl in (data.get("labels") or [])}
    strict = bool(data.get("strict_small_issue") or bool(labels.intersection(STRICT_LABELS)))

    hard: list[dict[str, Any]] = []
    heur: list[dict[str, Any]] = []

    text = f"{title}\n{body}"
    for pat in EXPLICIT_AI_MARKERS:
        m = pat.search(text)
        if m:
            hard.append({
                "rule": "explicit-ai-code-marker",
                "detail": f"Explicit AI-generation marker found in issue text (`{m.group(0).strip()[:80]}`).",
            })
            break

    cliches = _count_llm_cliches(text)
    if cliches:
        heur.append({
            "rule": "llm-prose-cliches",
            "weight": min(len(cliches) * 2, 6),
            "detail": "Repetitive boilerplate phrasing found: " + ", ".join(f"`{c}`" for c in cliches[:4]) + ".",
        })

    return _finalize_result("issue", strict, hard, heur)


def _git_lines(args: list[str]) -> list[str]:
    proc = subprocess.run(["git", *args], capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return []
    return [line for line in proc.stdout.splitlines() if line.strip()]


def _collect_git_pr_data(base_sha: str, head_sha: str) -> dict[str, Any]:
    commits_raw = subprocess.run(
        ["git", "log", "--format=%B%x1e", f"{base_sha}..{head_sha}"],
        capture_output=True,
        text=True,
        check=False,
    )
    commits = [chunk.strip() for chunk in commits_raw.stdout.split("\x1e") if chunk.strip()] if commits_raw.returncode == 0 else []
    changed_files = _git_lines(["diff", "--name-only", f"{base_sha}...{head_sha}"])

    diff_raw = subprocess.run(
        ["git", "diff", "-U0", f"{base_sha}...{head_sha}"],
        capture_output=True,
        text=True,
        check=False,
    )
    added_by_file: dict[str, list[str]] = {}
    current_file = ""
    if diff_raw.returncode == 0:
        for line in diff_raw.stdout.splitlines():
            if line.startswith("+++ b/"):
                current_file = line[6:].strip()
                added_by_file.setdefault(current_file, [])
            elif line.startswith("+") and not line.startswith("+++") and current_file:
                added_by_file[current_file].append(line[1:])

    return {
        "commits": commits,
        "changed_files": changed_files,
        "added_lines_by_file": added_by_file,
    }


def _load_event(event_path: str | None) -> dict[str, Any]:
    if not event_path or not os.path.isfile(event_path):
        return {}
    return json.loads(Path(event_path).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Screen PRs and issues against Optica Egypt AI Usage Policy.")
    parser.add_argument("--mode", choices=["pr", "issue"], required=True)
    parser.add_argument("--event-path", default=os.environ.get("GITHUB_EVENT_PATH"))
    parser.add_argument("--base-sha", default="")
    parser.add_argument("--head-sha", default="")
    parser.add_argument("--strict-small-issue", action="store_true")
    parser.add_argument("--report-json", default="")
    parser.add_argument("--report-md", default="")
    args = parser.parse_args(argv)

    event = _load_event(args.event_path)
    if args.mode == "pr":
        pr = event.get("pull_request") or {}
        base_sha = args.base_sha or (pr.get("base") or {}).get("sha") or ""
        head_sha = args.head_sha or (pr.get("head") or {}).get("sha") or ""
        git_data = _collect_git_pr_data(base_sha, head_sha) if base_sha and head_sha else {}
        payload = {
            "title": pr.get("title") or "",
            "body": pr.get("body") or "",
            "labels": [lbl.get("name", "") for lbl in (pr.get("labels") or [])],
            "strict_small_issue": args.strict_small_issue,
            "commits": git_data.get("commits", []),
            "changed_files": git_data.get("changed_files", []),
            "added_lines_by_file": git_data.get("added_lines_by_file", {}),
        }
        result = analyze_pr(payload)
    else:
        issue = event.get("issue") or {}
        payload = {
            "title": issue.get("title") or "",
            "body": issue.get("body") or "",
            "labels": [lbl.get("name", "") for lbl in (issue.get("labels") or [])],
            "strict_small_issue": args.strict_small_issue,
        }
        result = analyze_issue(payload)

    if args.report_json:
        Path(args.report_json).write_text(json.dumps(result, indent=2), encoding="utf-8")
    if args.report_md:
        Path(args.report_md).write_text(result["markdown"], encoding="utf-8")

    print(result["markdown"])
    return 1 if result["status"] == "fail" else 0


if __name__ == "__main__":
    sys.exit(main())
