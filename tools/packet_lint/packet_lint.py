"""Read-only lint for Algebra 2 lesson packets (no AI, never compiles, never writes).

    python -I tools/packet_lint/packet_lint.py 4-5 [--json] [--ready handoff/a2_4-5-ready.md]

Exit code: 0 no MUST findings, 1 at least one MUST, 2 usage error (unknown lesson).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL_DIR))  # python -I does not add the script folder

import checks  # noqa: E402
import texparse  # noqa: E402

DEFAULT_ROOT = TOOL_DIR.parent.parent
DEFAULT_BUDGET = {"fast": 4, "fast_teacher": 7, "threereads": 2, "threereads_key": 1,
                  "quiz_max": 2}


class UnknownLesson(Exception):
    """Raised when a2_<L>_fast.tex does not exist."""


# ---------------------------------------------------------------- loading


def read_json(path: Path):
    """Parse a JSON file, or None when it is missing or broken."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def load_budget(code: str, budget_path: Path) -> dict:
    """Default page budget with this lesson's overrides applied."""
    raw = read_json(budget_path) or {}
    budget = dict(DEFAULT_BUDGET)
    budget.update(raw.get("default", {}))
    budget.update(raw.get("lessons", {}).get(code, {}))
    return budget


def three_reads_number(body: str) -> int | None:
    """Problem number in the packet's Three Reads pointer ('Problem 13: Three Reads' -> 13).

    Teacher boxes are ignored: their notes mention Three Reads in other contexts.
    """
    visible = checks.blank_macro_args(body, checks.TEACHER_ARGS)
    match = re.search(r"Problem\s+(\d+)\s*:\s*Three Reads", visible)
    if match:
        return int(match.group(1))
    for line in visible.splitlines():
        number = re.search(r"\d+", line) if "Three Reads" in line else None
        if number:
            return int(number.group(0))
    return None


def load_reads(path: Path | None):
    if path is None or not path.exists():
        return None
    return texparse.parse_threereads(path)


def load_district(path: Path, topic: str):
    data = read_json(path)
    if data is None:
        return None
    return data.get("topics", {}).get(topic, {}).get("items")


def load_ixl_map(a2: Path):
    data = read_json(a2 / "data" / "ixl-algebra2-skills.json")
    if data is None:
        return None
    return {s["code"]: s.get("skill", s.get("name", "")) for s in data["skills"]}


def load_skills(a2: Path, code: str):
    data = read_json(a2 / "data" / "a2-lesson-skills.json")
    if data is None:
        return None
    return data.get("lessons", {}).get(code)


def load_lesson(code: str, root: Path, a2: Path, district_path: Path | None = None,
                budget_path: Path | None = None, ready: Path | None = None) -> checks.Lesson:
    """Read every file the checks need, once."""
    packet_path = root / f"a2_{code}_fast.tex"
    if not packet_path.exists():
        raise UnknownLesson(f"no {packet_path.name} in {root}")
    packet = texparse.parse_packet(packet_path)
    quiz_path = root / f"a2_{code}_quiz_fast.tex"
    body = texparse.document_body(texparse.strip_comments(texparse.read_tex(packet_path)))
    number = three_reads_number(body)
    tr_path = root / f"a2_{code}_threereads_p{number}.tex" if number else None
    key_path = root / f"a2_{code}_threereads_p{number}_key.tex" if number else None
    te_path = root / f"a2_{code}_TE.tex"
    return checks.Lesson(
        code=code,
        root=root,
        packet=packet,
        packet_path=packet_path,
        packet_body=body,
        quiz=texparse.parse_quiz(quiz_path) if quiz_path.exists() else None,
        quiz_path=quiz_path,
        tr_number=number,
        tr_path=tr_path,
        tr_key_path=key_path,
        reads=load_reads(tr_path),
        key_reads=load_reads(key_path),
        te_text=_te_text(te_path),
        district=load_district(district_path or TOOL_DIR / "district_items.json",
                               code.split("-")[0]),
        skills=load_skills(a2, code),
        ixl_map=load_ixl_map(a2),
        budget=load_budget(code, budget_path or TOOL_DIR / "page_budget.json"),
        ready_path=ready,
    )


def _te_text(path: Path):
    if not path.exists():
        return None
    return texparse.document_body(texparse.strip_comments(texparse.read_tex(path)))


# ---------------------------------------------------------------- printing


def format_finding(f: checks.Finding) -> str:
    message = re.sub(r"\s+", " ", f.message)
    return f"{f.severity:<8}{f.code:<4}{f.file}:{f.line}  {message}"


def summary_line(code: str, findings) -> str:
    counts = Counter(f.severity for f in findings)
    return (f"packet_lint {code}: {counts['MUST']} MUST, {counts['SHOULD']} SHOULD, "
            f"{counts['INFO']} INFO")


def print_text(code: str, findings) -> None:
    for finding in findings:
        print(format_finding(finding))
    print(summary_line(code, findings))


def print_json(findings) -> None:
    rows = [{"severity": f.severity, "code": f.code, "file": f.file, "line": f.line,
             "message": f.message} for f in findings]
    print(json.dumps(rows, indent=2))


# ---------------------------------------------------------------- main


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Lint an Algebra 2 lesson packet (read-only).")
    parser.add_argument("lesson", help="lesson code such as 4-5")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--a2", type=Path, default=None,
                        help="algebra2-live-worksheet folder (default: next to --root)")
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    parser.add_argument("--ready", type=Path, default=None, help="handoff READY report to compare")
    parser.add_argument("--district", type=Path, default=None, help="district items JSON")
    return parser.parse_args(argv)


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    args = parse_args(argv)
    root = args.root.resolve()
    a2 = (args.a2 or root.parent / "algebra2-live-worksheet").resolve()
    ready = args.ready if args.ready is None or args.ready.is_absolute() else root / args.ready
    try:
        lesson = load_lesson(args.lesson, root, a2, args.district, ready=ready)
    except UnknownLesson as error:
        print(f"packet_lint: {error}", file=sys.stderr)
        return 2
    findings = checks.run_all(lesson)
    if args.json:
        print_json(findings)
    else:
        print_text(args.lesson, findings)
    return 1 if any(f.severity == "MUST" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
