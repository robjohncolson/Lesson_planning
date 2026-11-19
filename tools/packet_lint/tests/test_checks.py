"""Tests for the packet_lint check groups, on a synthetic lesson 9-9 (no real files, no pdflatex)."""
import json
import os
import shutil
import sys
import time
from pathlib import Path

import pytest

TOOL_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOL_DIR))

import checks  # noqa: E402
import packet_lint  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"
PACKET = "a2_9-9_fast.tex"
QUIZ = "a2_9-9_quiz_fast.tex"
SHEET = "a2_9-9_threereads_p5.tex"
KEY = "a2_9-9_threereads_p5_key.tex"
TE = "a2_9-9_TE.tex"

PAGES = {"a2_9-9_fast.pdf": 4, "a2_9-9_fast_teacher.pdf": 7, "a2_9-9_threereads_p5.pdf": 2,
         "a2_9-9_threereads_p5_key.pdf": 1, "a2_9-9_quiz_fast.pdf": 2}
CLEAN_PDF_TEXT = "A tub holds 60 liters. 40 minutes. 90 liters. 30 45 60 80. sum of 6 and 8. 14 48 68."


# ---------------------------------------------------------------- helpers


@pytest.fixture
def pdf_tools(monkeypatch):
    """Replace pdfinfo and pdftotext so tests never need the real tools or real PDFs."""
    state = {"pages": dict(PAGES), "text": CLEAN_PDF_TEXT}
    monkeypatch.setattr(checks, "pdf_pages", lambda path: state["pages"].get(Path(path).name))
    monkeypatch.setattr(checks, "pdf_text", lambda path: state["text"])
    return state


@pytest.fixture
def build(tmp_path):
    """Return build(edits=None, district=None) -> Lesson, a fresh copy of the fixture lesson."""
    root = tmp_path / "root"
    a2 = tmp_path / "a2"
    shutil.copytree(FIXTURES / "lesson_root", root)
    shutil.copytree(FIXTURES / "a2", a2)
    district_file = tmp_path / "district_items.json"
    shutil.copy(FIXTURES / "district_items.json", district_file)

    def make(edits=None, district=None, remove=(), pdfs=False):
        shutil.rmtree(root)
        shutil.copytree(FIXTURES / "lesson_root", root)
        for name, pairs in (edits or {}).items():
            edit_file(root / name, pairs)
        for name in remove:
            (root / name).unlink()
        if district is not None:
            district_file.write_text(json.dumps(district), encoding="utf-8")
        if pdfs:
            make_pdfs(root)
        return packet_lint.load_lesson("9-9", root, a2, district_file)

    make.root = root
    make.a2 = a2
    make.district_file = district_file
    return make


def edit_file(path, pairs):
    """Apply (old, new) text replacements; fail loudly when old is not in the file."""
    text = path.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in text, f"{old!r} not in {path.name}"
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")


def make_pdfs(root, age_seconds=-100):
    """Create tiny PDF stand-ins, newer than every .tex file (age_seconds is the offset)."""
    now = time.time()
    for name in PAGES:
        path = root / name
        path.write_bytes(b"%PDF-1.4\n")
        os.utime(path, (now - age_seconds, now - age_seconds))
    for tex in root.glob("*.tex"):
        os.utime(tex, (now - 1000, now - 1000))


def hits(findings, code, severity=None):
    """Findings with this code (and severity, when given)."""
    return [f for f in findings if f.code == code and (severity is None or f.severity == severity)]


def must_codes(findings):
    return sorted({f.code for f in findings if f.severity == "MUST"})


# ---------------------------------------------------------------- clean lesson


def test_clean_lesson_has_no_must(build, pdf_tools):
    lesson = build(pdfs=True)
    findings = checks.run_all(lesson)
    assert must_codes(findings) == [], [f for f in findings if f.severity == "MUST"]


def test_clean_lesson_has_sympy_summary(build, pdf_tools):
    lesson = build(pdfs=True)
    summary = hits(checks.check_answers(lesson), "E3", "INFO")
    assert len(summary) == 1
    assert "sympy checked" in summary[0].message


def test_findings_are_sorted_must_first(build, pdf_tools):
    lesson = build(edits={PACKET: [("\\quiztarget{Fixture", "\\quiztarget{No teacher quiz. Fixture")]},
                   pdfs=True)
    severities = [f.severity for f in checks.run_all(lesson)]
    assert severities == sorted(severities, key=checks.SEVERITY_ORDER.get)


# ---------------------------------------------------------------- A. number reuse

A1_EDIT = {PACKET: [("\\textbf{D.} 80", "\\textbf{D.} 16")]}


def test_a1_choice_with_district_value(build):
    findings = checks.check_number_reuse(build(edits=A1_EDIT))
    found = hits(findings, "A1", "SHOULD")
    assert found and "district Q1" in found[0].message and "16" in found[0].message


def test_a2_answer_in_district_slot(build):
    edits = {PACKET: [("Answer \\textbf{C, 60 min}", "Answer \\textbf{B, 45 min}")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A2", "MUST")
    assert len(found) == 1 and "district Q1" in found[0].message


def test_a2_answer_in_quiz_key_slot(build):
    edits = {PACKET: [("Answer \\textbf{C, 60 min}", "Answer \\textbf{D, 80 min}")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A2", "MUST")
    assert len(found) == 1 and "quiz item 1" in found[0].message


def test_a2_select_all_needs_the_same_letter_set(build):
    note = "(it parallels district Q3, evens: A and C; and quiz item 1, tank: D, 7 min). Answer \\textbf{A and C}"
    old = "(it parallels district Q1, apples: B, 16; and quiz item 1, tank: D, 7 min). Answer \\textbf{C, 60 min}"
    findings = checks.check_number_reuse(build(edits={PACKET: [(old, note)]}))
    assert len(hits(findings, "A2", "MUST")) == 1
    other = note.replace("A and C}", "A and B}")
    findings = checks.check_number_reuse(build(edits={PACKET: [(old, other)]}))
    assert hits(findings, "A2") == []


def test_a2_fallback_reads_bold_letters_without_answer_word(build):
    edits = {PACKET: [("Answer \\textbf{C, 60 min}", "so \\textbf{B}")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A2", "MUST")
    assert len(found) == 1


def test_a0_when_no_letter_can_be_found(build):
    edits = {PACKET: [("Answer \\textbf{C, 60 min}", "Answer is sixty")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A0", "INFO")
    assert any("answer letter not found" in f.message for f in found)


def test_a3_same_letter_same_choice(build):
    edits = {PACKET: [("\\textbf{B.} 45", "\\textbf{B.} 16")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A3", "SHOULD")
    assert len(found) == 1 and "choice B" in found[0].message


def test_a4_practice_stem_shares_two_numbers(build):
    edits = {PACKET: [("A tub holds 60 liters.", "A tub holds 12 liters and 7 pears.")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A4", "INFO")
    assert len(found) == 1 and "Practice 1" in found[0].message


def test_a4_one_shared_number_is_quiet(build):
    edits = {PACKET: [("A tub holds 60 liters.", "A tub holds 12 liters.")]}
    assert hits(checks.check_number_reuse(build(edits=edits)), "A4") == []


def test_a4_try_it_shares_two_numbers_with_owned_item(build):
    edits = {PACKET: [("Add 5 and 6.", "Add 12 and 7.")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A4", "INFO")
    assert any("Try It 1" in f.message for f in found)


def test_a4_info_for_three_shared_with_other_item(build):
    edits = {PACKET: [("Pick the sum of 6 and 8.", "Pick the sum of 64, 8 and 24.")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A4", "INFO")
    assert len(found) == 1 and "district Q2" in found[0].message


def test_a5_three_reads_number_equals_a_choice(build):
    edits = {SHEET: [("Count the 4 mugs.", "Count the 18 mugs.")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A5", "SHOULD")
    assert len(found) == 1 and "district Q1" in found[0].message


def test_a5_is_info_when_the_te_forces_the_number(build):
    edits = {SHEET: [("Count the 4 mugs.", "Count the 18 mugs.")],
             TE: [("Add two numbers.", "Add 18 mugs.")]}
    findings = checks.check_number_reuse(build(edits=edits))
    assert hits(findings, "A5", "SHOULD") == []
    assert len(hits(findings, "A5", "INFO")) == 1


def test_a5_ignores_numbers_inside_pictures(build):
    edits = {SHEET: [("\\draw (0,0) -- (1,0);", "\\draw (0,0) -- (18,0);")]}
    assert hits(checks.check_number_reuse(build(edits=edits)), "A5") == []


def test_a6_example_answer_equals_district_value(build):
    edits = {PACKET: [("\\ans{1cm}{$7$}", "\\ans{1cm}{$16$}")]}
    found = hits(checks.check_number_reuse(build(edits=edits)), "A6", "INFO")
    assert found and "Example 1" in found[0].message


def test_a0_when_district_topic_is_missing(build):
    findings = checks.check_number_reuse(build(district={"topics": {}}))
    assert any(f.code == "A0" and "no district data" in f.message for f in findings)


# ---------------------------------------------------------------- B. cross-references


def test_b1_calls_a_present_example_cut(build):
    edits = {QUIZ: [("Taught by Example 1 (kept)", "Example 1 (cut in the fast packet)")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B1", "MUST")
    assert len(found) == 1 and "Example 1" in found[0].message


def test_b1_says_a_missing_example_is_kept(build):
    edits = {QUIZ: [("Taught by Example 1 (kept)", "Taught by Example 2 (kept)")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B1", "MUST")
    assert len(found) == 1 and "Example 2" in found[0].message


def test_b1_cut_example_that_is_absent_is_fine(build):
    # the clean fixture says "Example 3 (cut; not used)" and has no Example 3
    assert hits(checks.check_cross_references(build()), "B1") == []


def test_b1_cut_belongs_to_the_nearest_example(build):
    edits = {QUIZ: [("Taught by Example 1 (kept)", "Example 3 and Example 1 kept, Example 4 cut")]}
    assert hits(checks.check_cross_references(build(edits=edits)), "B1") == []


def test_b1_expands_ranges_and_lists(build):
    assert checks.example_numbers("2-4") == [2, 3, 4]
    assert checks.example_numbers("2, 3 and 4A") == [2, 3, 4]
    edits = {QUIZ: [("Taught by Example 1 (kept)", "Examples 1 and 2 cut")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B1", "MUST")
    assert len(found) == 1


def test_b2_cites_a_practice_the_packet_lacks(build):
    edits = {QUIZ: [("rehearsed by Try It 1 and Practice 1", "rehearsed by Practice 7")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B2", "MUST")
    assert len(found) == 1 and "Practice 7" in found[0].message


def test_b2_te_practice_is_the_textbook(build):
    edits = {QUIZ: [("rehearsed by Try It 1 and Practice 1", "rehearsed by TE Practice 26")]}
    assert hits(checks.check_cross_references(build(edits=edits)), "B2") == []


def test_b2_cites_a_try_it_the_packet_lacks(build):
    edits = {QUIZ: [("rehearsed by Try It 1", "rehearsed by Try It 4")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B2", "MUST")
    assert len(found) == 1 and "Try It 4" in found[0].message


def test_b2_a_practice_called_out_of_the_packet_is_fine(build):
    edits = {QUIZ: [("rehearsed by Try It 1 and Practice 1", "Practice 8 stays out of the packet")]}
    assert hits(checks.check_cross_references(build(edits=edits)), "B2") == []


def test_b3_te_practice_not_in_the_tnote(build):
    edits = {QUIZ: [("and Practice 1.", "and Practice 1 (TE Practice 4).")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B3", "SHOULD")
    assert len(found) == 1


def test_b4_wrong_savvas_number(build):
    edits = {PACKET: [("Question 1 (Savvas 2)", "Question 1 (Savvas 5)")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B4", "MUST")
    assert len(found) == 1 and "Savvas 2" in found[0].message


def test_b4_wrong_slot_in_topictarget(build):
    edits = {PACKET: [("Ann buys apples: B, 16", "Ann buys apples: C, 16")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B4", "MUST")
    assert len(found) == 1 and "Q1" in found[0].message


def test_b4_wrong_slot_in_tnote(build):
    edits = {PACKET: [("district Q1, apples: B, 16;", "district Q1, apples: C, 16;")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B4", "MUST")
    assert len(found) == 1


def test_b4_question_not_in_data_is_should(build):
    edits = {PACKET: [("Question 1 (Savvas 2)", "Question 8 (Savvas 2)")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B4", "SHOULD")
    assert len(found) == 1


def test_b5_no_quiz_text_while_quiz_exists(build):
    edits = {PACKET: [("\\quiztarget{Fixture", "\\quiztarget{No teacher quiz for 9-9. Fixture")]}
    found = hits(checks.check_cross_references(build(edits=edits)), "B5", "SHOULD")
    assert len(found) == 1


def test_b5_no_quiz_inside_a_longer_phrase_is_fine(build):
    edits = {PACKET: [("Example 3 (cut; not used)", "Its zeros match no quiz, district or Practice item")]}
    assert hits(checks.check_cross_references(build(edits=edits)), "B5") == []


def test_b5_missing_quiz_file_is_info(build):
    lesson = build(remove=[QUIZ])
    found = hits(checks.check_cross_references(lesson), "B5", "INFO")
    assert len(found) == 1


# ---------------------------------------------------------------- C. skills and IXL


def test_c1_code_not_in_the_map(build):
    edits = {PACKET: [("\\texttt{DDD}", "\\texttt{ZZZ}")]}
    found = hits(checks.check_ixl(build(edits=edits)), "C1", "MUST")
    assert len(found) == 1 and "ZZZ" in found[0].message


def test_c2_printed_name_differs(build):
    edits = {PACKET: [("Divide numbers", "Split numbers")]}
    found = hits(checks.check_ixl(build(edits=edits)), "C2", "SHOULD")
    assert len(found) == 1


def test_c2_ignores_case_and_punctuation(build):
    edits = {PACKET: [("Divide numbers", "divide  Numbers!")]}
    assert hits(checks.check_ixl(build(edits=edits)), "C2") == []


def test_c3_starred_code_missing_from_skills_file(build):
    lesson = build()
    lesson.skills = [{"code": "BBB", "level": "core"}]
    found = hits(checks.check_ixl(lesson), "C3", "INFO")
    assert len(found) == 1 and "AAA" in found[0].message


def test_c4_quiz_replacement_differs_from_stars(build):
    edits = {QUIZ: [("on AAA replaces", "on AAA and BBB replaces")]}
    found = hits(checks.check_ixl(build(edits=edits)), "C4", "SHOULD")
    assert len(found) == 1


def test_c5_no_starred_skill(build):
    edits = {PACKET: [("& $\\bigstar$ &", "& &")]}
    found = hits(checks.check_ixl(build(edits=edits)), "C5", "MUST")
    assert len(found) == 1


def test_c5_more_than_three_starred(build):
    edits = {PACKET: [("\\texttt{BBB} & &", "\\texttt{BBB} & $\\bigstar$ &"),
                      ("\\texttt{CCC} & &", "\\texttt{CCC} & $\\bigstar$ &"),
                      ("\\texttt{DDD} & &", "\\texttt{DDD} & $\\bigstar$ &")]}
    found = hits(checks.check_ixl(build(edits=edits)), "C5", "SHOULD")
    assert len(found) == 1


# ---------------------------------------------------------------- D. PDFs and pages


def test_d1_missing_pdf(build, pdf_tools):
    lesson = build(pdfs=True)
    (build.root / "a2_9-9_fast_teacher.pdf").unlink()
    found = hits(checks.check_pdfs(lesson), "D1", "MUST")
    assert len(found) == 1 and "teacher" in found[0].message


def test_d1_pdfs_for_three_reads_and_quiz(build, pdf_tools):
    lesson = build(pdfs=False)
    names = {f.file for f in hits(checks.check_pdfs(lesson), "D1", "MUST")}
    assert names == set(PAGES)


def test_d2_wrong_page_count(build, pdf_tools):
    lesson = build(pdfs=True)
    pdf_tools["pages"]["a2_9-9_fast.pdf"] = 6
    found = hits(checks.check_pdfs(lesson), "D2", "MUST")
    assert len(found) == 1 and "6 pages" in found[0].message


def test_d2_quiz_may_be_shorter_but_not_longer(build, pdf_tools):
    lesson = build(pdfs=True)
    pdf_tools["pages"]["a2_9-9_quiz_fast.pdf"] = 1
    assert hits(checks.check_pdfs(lesson), "D2") == []
    pdf_tools["pages"]["a2_9-9_quiz_fast.pdf"] = 3
    assert len(hits(checks.check_pdfs(lesson), "D2", "MUST")) == 1


def test_d2_lesson_budget_overrides_default(build, pdf_tools):
    lesson = build(pdfs=True)
    lesson.budget["fast"] = 7
    pdf_tools["pages"]["a2_9-9_fast.pdf"] = 7
    assert hits(checks.check_pdfs(lesson), "D2") == []


def test_d3_teacher_pdf_older_than_tex(build, pdf_tools):
    lesson = build(pdfs=True)
    old = time.time() - 5000
    os.utime(build.root / "a2_9-9_fast_teacher.pdf", (old, old))
    found = hits(checks.check_pdfs(lesson), "D3", "MUST")
    assert len(found) == 1


def test_d4_student_pdf_older_than_tex_is_should(build, pdf_tools):
    lesson = build(pdfs=True)
    old = time.time() - 5000
    os.utime(build.root / "a2_9-9_fast.pdf", (old, old))
    findings = checks.check_pdfs(lesson)
    assert len(hits(findings, "D4", "SHOULD")) == 1
    assert hits(findings, "D3") == []


def test_d5_number_missing_from_the_pdf(build, pdf_tools):
    lesson = build(pdfs=True)
    pdf_tools["text"] = CLEAN_PDF_TEXT.replace("60 ", "")
    found = hits(checks.check_pdfs(lesson), "D5", "MUST")
    assert any("Practice 1" in f.message and "60" in f.message for f in found)


def test_d5_checks_fraction_parts_separately(build, pdf_tools):
    edits = {PACKET: [("A tub holds 60 liters.", "A tub holds $\\frac{7}{9}$ liters.")]}
    lesson = build(edits=edits, pdfs=True)
    pdf_tools["text"] = CLEAN_PDF_TEXT + " 7 9"
    assert hits(checks.check_pdfs(lesson), "D5") == []
    pdf_tools["text"] = CLEAN_PDF_TEXT + " 7"
    assert len(hits(checks.check_pdfs(lesson), "D5", "MUST")) == 1


def test_d5_minus_sign_in_the_pdf_is_not_a_problem(build, pdf_tools):
    lesson = build(pdfs=True)
    assert hits(checks.check_pdfs(lesson), "D5") == []


def test_d6_teacher_words_in_the_student_pdf(build, pdf_tools):
    lesson = build(pdfs=True)
    pdf_tools["text"] = CLEAN_PDF_TEXT + " TE answer: 5"
    assert len(hits(checks.check_pdfs(lesson), "D6", "MUST")) == 1


def test_d6_quiztarget_text_in_the_student_pdf(build, pdf_tools):
    lesson = build(pdfs=True)
    pdf_tools["text"] = CLEAN_PDF_TEXT + " Fixture quiz item 1, the tank and pump: D, 7 min"
    assert len(hits(checks.check_pdfs(lesson), "D6", "MUST")) == 1


def test_d7_ready_report_page_mismatch(build, pdf_tools):
    lesson = build(pdfs=True)
    ready = build.root / "ready.md"
    ready.write_text("| File | Pages |\n|---|---|\n| a2_9-9_fast.pdf (student) | 5 |\n"
                     "| a2_9-9_fast_teacher.pdf | 7 |\n", encoding="utf-8")
    lesson.ready_path = ready
    found = hits(checks.check_pdfs(lesson), "D7", "SHOULD")
    assert len(found) == 1 and "5 pages" in found[0].message


def test_missing_pdf_tools_are_info_not_a_crash(build, monkeypatch):
    monkeypatch.setattr(checks, "pdf_pages", lambda path: None)
    monkeypatch.setattr(checks, "pdf_text", lambda path: None)
    lesson = build(pdfs=True)
    findings = checks.check_pdfs(lesson)
    assert must_codes(findings) == []
    assert any(f.severity == "INFO" for f in findings)


def test_run_tool_returns_none_for_a_missing_program():
    assert checks.run_tool(["no-such-program-xyz", "file.pdf"]) is None


# ---------------------------------------------------------------- E. answers


def test_e1_false_equality_in_a_tnote(build):
    edits = {PACKET: [("Worked: $3+4=7$.", "Worked: $3+4=8$.")]}
    found = hits(checks.check_answers(build(edits=edits)), "E1", "MUST")
    assert len(found) == 1 and "3+4" in found[0].message


def test_e1_false_equality_in_a_quiz_key(build):
    edits = {QUIZ: [("$21\\div3=7$", "$21\\div3=8$")]}
    assert len(hits(checks.check_answers(build(edits=edits)), "E1", "MUST")) == 1


def test_e1_false_equality_in_the_three_reads_key(build):
    edits = {KEY: [("$2+2=4$", "$2+2=5$")]}
    found = hits(checks.check_answers(build(edits=edits)), "E1", "MUST")
    assert len(found) == 1 and found[0].file == KEY


def test_e1_false_equality_in_an_ans_blank(build):
    edits = {PACKET: [("\\ans{1cm}{$7$}", "\\ans{1cm}{$3+4=9$}")]}
    assert len(hits(checks.check_answers(build(edits=edits)), "E1", "MUST")) == 1


def test_e1_variables_and_units_are_never_reported(build):
    edits = {PACKET: [("Worked: $3+4=7$.", "Worked: $x=5$, $5\\text{ min}=\\frac1{12}$ h, $16\\tfrac{25}{28}=16.89$, $f(0)=6$.")]}
    assert hits(checks.check_answers(build(edits=edits)), "E1") == []


def test_e1_rounded_inputs_may_print_a_rounded_result(build):
    edits = {PACKET: [("Worked: $3+4=7$.", "Worked: $\\frac{4.19-0.52}{0.5}\\approx7.33$.")]}
    assert hits(checks.check_answers(build(edits=edits)), "E1") == []


def test_e2_answer_text_differs_from_the_chosen_choice(build):
    edits = {PACKET: [("Answer \\textbf{C, 60 min}", "Answer \\textbf{C, 45 min}")]}
    found = hits(checks.check_answers(build(edits=edits)), "E2", "MUST")
    assert len(found) == 1 and "choice C" in found[0].message


def test_e2_matching_answer_is_quiet(build):
    assert hits(checks.check_answers(build()), "E2") == []


# ---------------------------------------------------------------- F. house format


def test_f1_missing_topictarget(build):
    lesson = build(edits={PACKET: [("\\topictarget{9}{", "\\oldbox{9}{")]})
    found = hits(checks.check_house_format(lesson), "F1", "MUST")
    assert any("topictarget" in f.message for f in found)


@pytest.mark.parametrize("old,new,word", [
    ("Essential question", "Big idea", "Essential question"),
    ("\\wspart{Explore}", "\\wspart{Warm}", "Explore"),
    ("\\textbf{Notice:}", "\\textbf{Look:}", "Notice"),
    ("\\textbf{Wonder:}", "\\textbf{Ask:}", "Wonder"),
    ("\\wspart{IXL}", "\\wspart{Skills}", "IXL"),
    ("SmartScore 70", "SmartScore 80", "SmartScore 70"),
    ("\\vfill\\noindent\\textbf{Problem 5: Three Reads.} This lesson's Three Reads problem is on its own sheet.", "", "Three Reads pointer"),
])
def test_f1_missing_required_part(build, old, new, word):
    found = hits(checks.check_house_format(build(edits={PACKET: [(old, new)]})), "F1", "MUST")
    assert any(word in f.message for f in found), found


def test_f1_missing_quiztarget_only_matters_when_a_quiz_exists(build):
    edits = {PACKET: [("\\quiztarget{", "\\oldbox{")]}
    found = hits(checks.check_house_format(build(edits=edits)), "F1", "MUST")
    assert any("quiztarget" in f.message for f in found)
    found = hits(checks.check_house_format(build(edits=edits, remove=[QUIZ])), "F1", "MUST")
    assert not any("quiztarget" in f.message for f in found)


def test_f2_example_without_try_it(build):
    edits = {PACKET: [("\\wspart{Try It 1}", "\\wspart{Check it}")]}
    found = hits(checks.check_house_format(build(edits=edits)), "F2", "SHOULD")
    assert any("no Try It 1" in f.message for f in found)


def test_f2_example_not_in_the_te(build):
    edits = {TE: [("\\begin{example}{1}", "\\begin{example}{2}")]}
    found = hits(checks.check_house_format(build(edits=edits)), "F2", "MUST")
    assert any("Example 1 is not in" in f.message for f in found)


def test_f2_missing_te_is_info(build):
    lesson = build(remove=[TE])
    findings = checks.check_house_format(lesson)
    assert hits(findings, "F2", "MUST") == []
    assert len(hits(findings, "F2", "INFO")) == 1


@pytest.mark.parametrize("old,new", [
    ("Draft 1", "Draft one"), ("Draft 2", "Second draft"), ("Partner feedback", "Peer note"),
    ("Test your rule", "Try it"), ("My rule", "Our idea"),
])
def test_f3_sheet_missing_a_part(build, old, new):
    found = hits(checks.check_house_format(build(edits={SHEET: [(old, new)]})), "F3", "MUST")
    assert len(found) >= 1


def test_f3_missing_key_file(build):
    found = hits(checks.check_house_format(build(remove=[KEY])), "F3", "MUST")
    assert len(found) == 1 and "key" in found[0].message


def test_f3_missing_sheet_file(build):
    found = hits(checks.check_house_format(build(remove=[SHEET])), "F3", "MUST")
    assert len(found) == 1


def test_f3_should_findings(build):
    edits = {SHEET: [("\\begin{tikzpicture}\\draw (0,0) -- (1,0);\\end{tikzpicture}", ""),
                     ("Claim, Evidence, Reasoning.", "Write.")],
             KEY: [("Grading: 4 points.", "4 points.")]}
    found = hits(checks.check_house_format(build(edits=edits)), "F3", "SHOULD")
    messages = " ".join(f.message for f in found)
    assert "tikzpicture" in messages and "Claim" in messages and "grading" in messages


def test_f4_form_feed_and_mojibake(build):
    edits = {PACKET: [("Look at the two methods.", "Look \x0c at the two mÃ©thods.")]}
    found = hits(checks.check_house_format(build(edits=edits)), "F4", "SHOULD")
    assert len(found) == 2


def test_f5_color_as_meaning_in_student_text(build):
    edits = {PACKET: [("Look at the two methods.", "The graph is drawn in blue.")]}
    found = hits(checks.check_house_format(build(edits=edits)), "F5", "SHOULD")
    assert len(found) == 1


def test_f5_ignores_teacher_boxes(build):
    edits = {PACKET: [("Notice and Wonder sample responses.", "Sample: the line in blue.")]}
    assert hits(checks.check_house_format(build(edits=edits)), "F5") == []


def test_f5_gray_style_in_a_picture(build):
    edits = {SHEET: [("\\draw (0,0)", "\\draw[gray] (0,0)")]}
    found = hits(checks.check_house_format(build(edits=edits)), "F5", "INFO")
    assert len(found) == 1


def test_f6_overfull_box_in_a_newer_log(build):
    lesson = build()
    log = build.root / "a2_9-9_fast.log"
    log.write_text("ok\nOverfull \\hbox (30.5pt too wide) in paragraph\nOverfull \\hbox (3pt too wide)\n",
                   encoding="utf-8")
    now = time.time()
    os.utime(lesson.packet_path, (now - 100, now - 100))
    os.utime(log, (now, now))
    found = hits(checks.check_house_format(lesson), "F6", "SHOULD")
    assert len(found) == 1 and found[0].line == 2


def test_f6_older_log_is_skipped(build):
    lesson = build()
    log = build.root / "a2_9-9_fast.log"
    log.write_text("Overfull \\hbox (30.5pt too wide)\n", encoding="utf-8")
    now = time.time()
    os.utime(log, (now - 100, now - 100))
    os.utime(lesson.packet_path, (now, now))
    assert hits(checks.check_house_format(lesson), "F6") == []


def test_f7_sign_collision_in_an_answer(build):
    edits = {PACKET: [("\\ans{1cm}{$7$}", "\\ans{1cm}{$x+-3$}")]}
    found = hits(checks.check_house_format(build(edits=edits)), "F7", "INFO")
    assert len(found) == 1


# ---------------------------------------------------------------- loading and CLI


def test_three_reads_number_comes_from_the_pointer_not_a_tnote():
    body = "\\tnote{see the Three Reads, Practice 9}\n\\noindent\\textbf{Problem 13: Three Reads.} Sheet."
    assert packet_lint.three_reads_number(body) == 13


def test_three_reads_number_falls_back_to_the_first_number():
    assert packet_lint.three_reads_number("The Three Reads is item 26 on its own page.") == 26


def test_unknown_lesson_exits_2(tmp_path, capsys):
    code = packet_lint.main(["8-8", "--root", str(tmp_path)])
    assert code == 2
    assert "a2_8-8_fast.tex" in capsys.readouterr().err


def run_cli(build, capsys, *extra):
    argv = ["9-9", "--root", str(build.root), "--a2", str(build.a2),
            "--district", str(build.district_file), *extra]
    code = packet_lint.main(argv)
    return code, capsys.readouterr().out


def test_cli_exit_0_without_must(build, pdf_tools, capsys):
    build(pdfs=True)
    code, out = run_cli(build, capsys)
    assert code == 0
    assert out.strip().splitlines()[-1].startswith("packet_lint 9-9: 0 MUST")


def test_cli_exit_1_with_must_and_line_format(build, pdf_tools, capsys):
    build(edits={PACKET: [("Worked: $3+4=7$.", "Worked: $3+4=8$.")]}, pdfs=True)
    code, out = run_cli(build, capsys)
    assert code == 1
    first = out.splitlines()[0]
    assert first.startswith("MUST    E1  a2_9-9_fast.tex:")
    assert "1 MUST" in out.splitlines()[-1]


def test_cli_json_output(build, pdf_tools, capsys):
    build(edits={PACKET: [("Worked: $3+4=7$.", "Worked: $3+4=8$.")]}, pdfs=True)
    code, out = run_cli(build, capsys, "--json")
    rows = json.loads(out)
    assert code == 1
    assert {"severity", "code", "file", "line", "message"} == set(rows[0])
    assert rows[0]["severity"] == "MUST"


def test_cli_never_writes_files(build, pdf_tools, capsys):
    build(pdfs=True)
    before = sorted((p.name, p.stat().st_mtime) for p in build.root.iterdir())
    run_cli(build, capsys)
    after = sorted((p.name, p.stat().st_mtime) for p in build.root.iterdir())
    assert before == after
