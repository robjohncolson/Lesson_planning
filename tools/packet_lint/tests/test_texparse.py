"""Tests for texparse: literal strings, synthetic fixtures and (skippable) real files."""
import texparse


# ---------------------------------------------------------------- text basics


def test_strip_comments_keeps_length_and_lines():
    text = "a % hidden\nb \\% kept % gone\n"
    stripped = texparse.strip_comments(text)
    assert len(stripped) == len(text)
    assert stripped.count("\n") == text.count("\n")
    assert "hidden" not in stripped
    assert "\\% kept" in stripped
    assert "gone" not in stripped


def test_header_comment_stops_at_input():
    text = "% first\n%   second\n\\input{x}\n% not header\n"
    assert texparse.header_comment(text) == "first\n  second"


def test_line_of_is_one_based():
    assert texparse.line_of("a\nb\nc", 0) == 1
    assert texparse.line_of("a\nb\nc", 2) == 2
    assert texparse.line_of("a\nb\nc", 4) == 3


def test_macro_args_nested_and_escaped_braces():
    text = r"\ans{1cm}{$\{a\}+\frac{1}{x_{2}}$} tail"
    found = texparse.macro_args(text, "ans", 2)
    assert found == [(0, ["1cm", r"$\{a\}+\frac{1}{x_{2}}$"])]


def test_macro_args_does_not_match_longer_names():
    assert texparse.macro_args(r"\answers{a}{b}", "ans", 2) == []
    assert texparse.macro_args(r"\nans{a}{b}", "ans", 2) == []


def test_macro_args_optional_argument_is_skipped():
    found = texparse.macro_args(r"\blank[2cm]{x}", "blank", 1, optional=True)
    assert found == [(0, ["x"])]


def test_macro_args_skips_calls_without_enough_groups():
    assert texparse.macro_args(r"\ans{only one}", "ans", 2) == []


def test_read_group_unbalanced_returns_none():
    assert texparse.read_group("{abc", 0) is None


def test_parse_answer_variants():
    parse = texparse.parse_answer
    assert parse(r"x Answer \textbf{C, $-\frac59$}: y") == (["C"], r"$-\frac59$")
    assert parse(r"Answer \textbf{B and D}") == (["B", "D"], "")
    assert parse("Answer: A and D. Worked: z") == (["A", "D"], "")
    assert parse(r"Answer \textbf{a. C}: more") == (["C"], "")
    assert parse(r"Answer \textbf{A, D and E}") == (["A", "D", "E"], "")
    assert parse("no such phrase") == ([], "")


def test_parse_parallels_variants():
    note = "Not a TE item (it parallels district Q3, $x$; Q12, and quiz items 2 (D) and 3 (A)). Answer C."
    assert texparse.parse_parallels(note) == ([3, 12], [2, 3])
    assert texparse.parse_parallels("(it parallels quiz item 2, Aaron: 2 h)") == ([], [2])
    assert texparse.parse_parallels("nothing here") == ([], [])


# ---------------------------------------------------------------- synthetic packet


def test_edge_packet_blocks(fixture_path):
    packet = texparse.parse_packet(fixture_path("edge_packet.tex"))
    kinds = [(b.kind, b.number) for b in packet.blocks]
    assert kinds == [("Explore", None), ("Example", 3), ("Try It", 3),
                     ("Practice", None), ("IXL", None)]
    assert packet.examples == [3]
    assert packet.tryits == [3]
    assert "Q99" in packet.header


def test_edge_packet_blanks_ignore_comments_and_longer_names(fixture_path):
    packet = texparse.parse_packet(fixture_path("edge_packet.tex"))
    contents = [a.content for a in packet.ans_blanks]
    assert r"$\frac{1}{x_{2}}+\text{a {b} c}$" in contents
    assert "hidden" not in " ".join(contents)
    assert "ignored" not in " ".join(contents)
    assert r"$\{1,2\}$" in contents
    assert "$\\frac59$" in contents  # the \nans blank


def test_edge_packet_block_labels(fixture_path):
    packet = texparse.parse_packet(fixture_path("edge_packet.tex"))
    labels = {a.content: a.block_label for a in packet.ans_blanks}
    assert labels["$7$"] == "Try It 3"
    assert labels["$\\frac15$"] == "Practice 1"
    assert packet.tnotes[0].block_label == "Example 3"
    assert "bold {nested}" in packet.tnotes[0].text


def test_edge_packet_practice_items(fixture_path):
    items = texparse.parse_packet(fixture_path("edge_packet.tex")).practice_items
    assert [i.label for i in items] == ["1", "2a", "3"]
    first, second, third = items
    assert first.choices == {"A": "4", "B": r"\dfrac{25}{8}", "C": "-5", "D": "11"}
    assert first.answer_letters == ["D"]
    assert first.answer_text == "11 apples"
    assert first.parallels_district == [3, 12]
    assert first.parallels_quiz == [2, 3]
    assert first.ans_values == [r"$\frac15$", r"$\frac1{20}$"]
    assert second.choices == {"A": "one", "B": "two", "C": "three", "D": "four"}
    assert second.answer_letters == ["A", "D"]
    assert second.parallels_quiz == [4]
    assert second.parallels_district == [7]
    assert third.choices == {"A": "alpha", "B": "beta", "C": "gamma"}
    assert third.answer_letters == ["C"]
    assert third.stem.startswith("Part answer.")


def test_edge_packet_ixl_rows(fixture_path):
    rows = texparse.parse_packet(fixture_path("edge_packet.tex")).ixl_rows
    summary = [(r.code, r.starred, r.name) for r in rows]
    assert summary == [
        ("CHP", True, "Solve rational equations"),
        ("7JJ", False, r"Asymptotes \& holes"),
        ("FEX", False, "Add rational expressions"),
        ("ZZZ", True, "Last skill"),
        ("OLD", True, "Old macro skill"),
    ]


def test_edge_packet_targets_and_pointer(fixture_path):
    packet = texparse.parse_packet(fixture_path("edge_packet.tex"))
    assert packet.quiztarget[1] == "Quiz box text."
    assert packet.topictarget[1:] == ("9", "Topic box text.")
    assert packet.threereads_pointer[1].startswith("The Three Reads sheet")


def test_preamble_macro_definitions_are_not_blanks(fixture_path):
    packet = texparse.parse_packet(fixture_path("edge_packet.tex"))
    assert all("#" not in a.content for a in packet.ans_blanks)


# ---------------------------------------------------------------- synthetic quiz and sheet


def test_edge_quiz(fixture_path):
    quiz = texparse.parse_quiz(fixture_path("edge_quiz.tex"))
    first, second = quiz.items
    assert first.stem == "Pick the right one."
    assert first.choices == {"A": "x=4", "B": "x=-4", "C": "none of these"}
    assert not first.select_all
    assert second.select_all
    assert second.choices == {"A": "1-5n", "B": "1+5n"}
    assert [(k.n, k.bold_answer) for k in quiz.key_items] == [
        (1, "A, $x=4$."), (2, "Part A B; Part B none.")]
    assert quiz.left_off[1].startswith("\\textbf{Items left off")
    assert "ABC" in quiz.ixl_line[1]
    assert quiz.key_start_line == 21
    assert not quiz.ixl_line[1].endswith("document}")


def test_edge_threereads(fixture_path):
    sheet = texparse.parse_threereads(fixture_path("edge_threereads.tex"))
    assert sheet.has_draft1 and sheet.has_partner_feedback and sheet.has_test_rule
    assert not sheet.has_draft2 and not sheet.has_my_rule
    assert sheet.tikz_count == 1
    values = [str(n.value) for n in sheet.numbers]
    assert "12" in values and "-3/4" in values
    assert "14" not in values


# ---------------------------------------------------------------- real files


def test_real_4_5_packet(real_path):
    packet = texparse.parse_packet(real_path("a2_4-5_fast.tex"))
    # the live packet is rebuilt from time to time; pin only what has stayed stable
    assert 2 in packet.examples and 4 in packet.examples
    assert 2 in packet.tryits and 4 in packet.tryits
    assert len(packet.practice_items) >= 3
    second = packet.practice_items[1]
    assert second.choices == {"A": "3.6", "B": "14", "C": "2", "D": "9"}
    assert second.answer_letters == ["D"]
    assert second.parallels_district == [7]
    assert [r.code for r in packet.ixl_rows] == ["CHP", "7JJ", "CJC", "FEX"]
    assert [r.starred for r in packet.ixl_rows] == [True, False, True, False]
    assert packet.topictarget[1] == "4"
    assert packet.quiztarget is not None
    assert "Three Reads" in packet.threereads_pointer[1]


def test_real_4_5_blank_labels(real_path):
    packet = texparse.parse_packet(real_path("a2_4-5_fast.tex"))
    labels = {a.block_label for a in packet.ans_blanks}
    assert {"Example 2", "Try It 4", "Practice 1", "Practice 3"} <= labels
    assert "Explore" not in labels


def test_real_4_2_packet_has_six_practice_items(real_path):
    packet = texparse.parse_packet(real_path("a2_4-2_fast.tex"))
    assert [i.label for i in packet.practice_items] == ["1", "2", "3", "4", "5", "6"]
    select_all = packet.practice_items[2]
    assert select_all.answer_letters == ["A", "D", "E"]
    assert sorted(select_all.choices) == ["A", "B", "C", "D", "E"]
    assert packet.practice_items[1].answer_letters == ["C"]
    assert packet.practice_items[1].parallels_quiz == [2, 3]


def test_real_3_3_select_all_choices_a_to_f(real_path):
    packet = texparse.parse_packet(real_path("a2_3-3_fast.tex"))
    assert sorted(packet.practice_items[1].choices) == list("ABCDEF")
    assert packet.practice_items[0].answer_letters == ["B"]


def test_real_2_6_answer_with_colon(real_path):
    packet = texparse.parse_packet(real_path("a2_2-6_fast.tex"))
    assert packet.practice_items[0].answer_letters == ["A", "D"]


def test_real_other_packets_parse(real_path):
    for name in ("a2_3-1_fast.tex", "a2_2-2_fast.tex"):
        packet = texparse.parse_packet(real_path(name))
        assert packet.blocks
        assert packet.ixl_rows


def test_real_quizzes(real_path):
    no_mc = texparse.parse_quiz(real_path("a2_4-5_quiz_fast.tex"))
    assert [i.n for i in no_mc.items] == [2, 3, 4]
    assert all(not i.choices for i in no_mc.items)
    assert [k.n for k in no_mc.key_items] == [2, 3, 4]
    assert no_mc.left_off is not None and no_mc.ixl_line is not None
    for name in ("a2_4-2_quiz_fast.tex", "a2_4-4_quiz_fast.tex"):
        quiz = texparse.parse_quiz(real_path(name))
        assert quiz.items
        assert all(sorted(i.choices) == list("ABCD") for i in quiz.items[:2])
    select_all = texparse.parse_quiz(real_path("a2_3-3_quiz_fast.tex")).items[1]
    assert select_all.select_all and sorted(select_all.choices) == list("ABCDEF")


def test_real_threereads(real_path):
    sheet = texparse.parse_threereads(real_path("a2_4-5_threereads_p13.tex"))
    assert sheet.has_draft1 and sheet.has_draft2 and sheet.has_my_rule
    assert sheet.tikz_count >= 1
    key = texparse.parse_threereads(real_path("a2_4-5_threereads_p13_key.tex"))
    assert key.line_count < sheet.line_count
    other = texparse.parse_threereads(real_path("a2_4-1_threereads_p26.tex"))
    assert other.has_test_rule
    texparse.parse_threereads(real_path("a2_4-1_threereads_p26_key.tex"))
