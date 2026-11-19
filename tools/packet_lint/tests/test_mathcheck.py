"""Tests for mathcheck: LaTeX snippets to exact sympy checks."""
import sympy
from sympy import Rational

import mathcheck


def values(text):
    """Return the exact values numbers_in finds, as strings."""
    return [str(n.value) for n in mathcheck.numbers_in(text)]


# ---------------------------------------------------------------- latex_to_text / to_expr


def test_latex_to_text_fractions_and_roots():
    assert mathcheck.latex_to_text(r"\frac{1}{2}") == "((1)/(2))"
    assert mathcheck.latex_to_text(r"\dfrac9{10}") == "((9)/(10))"
    assert mathcheck.latex_to_text(r"\frac12") == "((1)/(2))"
    assert mathcheck.latex_to_text(r"\sqrt{x+1}") == "sqrt(x+1)"
    assert mathcheck.latex_to_text(r"\sqrt[3]{8}") == "((8)**(1/(3)))"


def test_latex_to_text_cleanup():
    text = mathcheck.latex_to_text(r"$\left(2\,\cdot\,x^{2}\right)\text{ hours}$")
    assert "text" not in text and "hours" not in text
    assert "**(2)" in text and "*" in text and "$" not in text


def test_latex_to_text_unknown_control_word_is_none():
    assert mathcheck.latex_to_text(r"\pm 3") is None
    assert mathcheck.latex_to_text(r"x \neq 2") is None


def test_latex_to_text_thousands_commas_and_pi():
    assert mathcheck.latex_to_text("8,570.38") == "8570.38"
    assert mathcheck.latex_to_text(r"2\pi") == "2pi"


def test_to_expr_values():
    assert mathcheck.to_expr(r"\frac1{24}") == Rational(1, 24)
    assert mathcheck.to_expr(r"\dfrac59+\frac12") == Rational(19, 18)
    assert mathcheck.to_expr(r"3\cdot4") == 12
    assert mathcheck.to_expr(r"\sqrt[3]{8}") == 2
    assert mathcheck.to_expr("8,570.38") == Rational("8570.38")
    assert mathcheck.to_expr(r"0.1+0.2") == Rational(3, 10)


def test_to_expr_symbols_and_never_raises():
    expr = mathcheck.to_expr("x(x-4)")
    assert expr.free_symbols == {sympy.Symbol("x")}
    assert mathcheck.to_expr(r"\pm 3") is None
    assert mathcheck.to_expr("") is None
    assert mathcheck.to_expr("((") is None


# ---------------------------------------------------------------- numbers_in


def test_numbers_in_plain_and_negative():
    assert values("x=-5 and 3.25") == ["-5", "13/4"]
    assert values("$-6.5$") == ["-13/2"]


def test_numbers_in_subtraction_is_not_negative():
    assert values("x-4 and 4-1") == ["4", "4", "1"]


def test_numbers_in_fractions():
    assert values(r"$-\dfrac59$") == ["-5/9"]
    assert values(r"\frac{3}{4}+\frac1{24}+\dfrac9{10}") == ["3/4", "1/24", "9/10"]
    assert values(r"\frac{x}{2}") == ["2"]


def test_numbers_in_thousands_commas():
    numbers = mathcheck.numbers_in("cost 8,570.38 total")
    assert numbers[0].value == Rational("8570.38")
    assert numbers[0].raw == "8,570.38"
    assert numbers[0].offset == 5


def test_numbers_in_ignores_lengths_and_layout():
    layout = (r"\vspace{6pt} \rule{0pt}{14pt} \\[2pt] p{0.25\textwidth} "
              r"\fcolorbox{red!70!black}{blue!4}{x} \renewcommand{\arraystretch}{1.7} "
              r"\hspace*{1.5em} \workbox{\linewidth}{1.45in} 1.6cm 0.4pt 5mm 8\baselineskip")
    assert values(layout) == []


def test_numbers_in_ignores_codes_and_words():
    assert values(r"\texttt{7JJ} 79Q UB5 P13") == []


def test_numbers_in_keeps_real_values_next_to_layout():
    assert values(r"\ans{1.6cm}{$12$} \vspace{6pt} x=7") == ["12", "7"]


# ---------------------------------------------------------------- printed_match


def test_printed_match_rounding():
    assert mathcheck.printed_match(Rational(45, 7), "6.43")
    assert not mathcheck.printed_match(Rational(45, 7), "6.44")
    assert mathcheck.printed_match(Rational(45, 7), "6.4286")
    assert mathcheck.printed_match(Rational(2, 3), "0.67")


def test_printed_match_equal_values():
    assert mathcheck.printed_match(1.2, "1.2")
    assert mathcheck.printed_match(Rational(6, 5), "1.20")
    assert mathcheck.printed_match(2, "2")
    assert mathcheck.printed_match(Rational(1, 2), "0.5")


def test_printed_match_less_precise_print_of_a_terminating_value_fails():
    assert not mathcheck.printed_match(6.43, "6.4")
    assert mathcheck.printed_match(6.4, "6.4")


def test_printed_match_irrational_and_junk():
    assert mathcheck.printed_match(sympy.sqrt(2), "1.41")
    assert not mathcheck.printed_match(sympy.sqrt(2), "1.42")
    assert not mathcheck.printed_match(1, "abc")


# ---------------------------------------------------------------- check_chain


def test_check_chain_true_chain():
    results = mathcheck.check_chain(r"\frac16+\frac13=\frac36=\frac12")
    assert [r.ok for r in results] == [True, True]
    assert results[0].lhs == r"\frac16+\frac13"
    assert results[1].rhs == r"\frac12"


def test_check_chain_false_step_is_flagged():
    results = mathcheck.check_chain(r"\frac15+\frac1{20}=\frac14=\frac15")
    assert [r.ok for r in results] == [True, False]


def test_check_chain_equation_to_solve_is_none():
    results = mathcheck.check_chain(r"\frac1x+\frac2x=\frac1{24}")
    assert [r.ok for r in results] == [None]


def test_check_chain_unparseable_is_none():
    assert [r.ok for r in mathcheck.check_chain(r"x \pm 2 = 3")] == [None]


def test_check_chain_ignores_inequality_symbols_and_braces():
    results = mathcheck.check_chain(r"x \neq 2")
    assert results == []
    results = mathcheck.check_chain(r"\text{a=b} = 3")
    assert len(results) == 1


def test_check_chain_approx_uses_printed_precision():
    good = mathcheck.check_chain(r"\frac{45}{7}\approx 6.43")
    bad = mathcheck.check_chain(r"\frac{45}{7}\approx 6.5")
    assert [r.ok for r in good] == [True]
    assert [r.ok for r in bad] == [False]


def test_check_chain_decimals_stay_exact():
    results = mathcheck.check_chain(r"\frac{3}{-7.5}=-0.4")
    assert [r.ok for r in results] == [True]


def test_check_chain_trailing_period_is_ignored():
    assert [r.ok for r in mathcheck.check_chain("2+2=4.")] == [True]


# ---------------------------------------------------------------- substitute_check


def test_substitute_check_solution_and_non_solution():
    equation = r"\frac{3}{x-1}=\frac{4}{2x+3}"
    assert mathcheck.substitute_check(equation, "x", Rational(-13, 2)) is True
    assert mathcheck.substitute_check(equation, "x", 2) is False


def test_substitute_check_excluded_value_is_false():
    assert mathcheck.substitute_check(r"\frac{1}{x-2}=1", "x", 2) is False


def test_substitute_check_accepts_text_value_and_junk():
    assert mathcheck.substitute_check("x^2-2x-15=0", "x", "5") is True
    assert mathcheck.substitute_check(r"x \pm 1 = 0", "x", 1) is None
    assert mathcheck.substitute_check("x+1", "x", 1) is None
