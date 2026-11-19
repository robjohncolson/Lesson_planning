"""Exact-arithmetic checks on small LaTeX math snippets (stdlib + sympy, no AI)."""
from __future__ import annotations

import re
import string
from dataclasses import dataclass

import sympy
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

TRANSFORMS = standard_transformations + (implicit_multiplication_application,)
LOCAL_NAMES = {c: sympy.Symbol(c) for c in string.ascii_letters}
LOCAL_NAMES.update({"pi": sympy.pi, "Rational": sympy.Rational, "sqrt": sympy.sqrt})


@dataclass
class Number:
    value: sympy.Rational
    raw: str
    offset: int


@dataclass
class ChainResult:
    lhs: str
    rhs: str
    ok: bool | None


# ---------------------------------------------------------------- LaTeX to text


def _read_braced(s: str, pos: int):
    """Return (content, index after the closing brace) for the {..} at pos, or None."""
    if pos >= len(s) or s[pos] != "{":
        return None
    depth = 0
    for i in range(pos, len(s)):
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return s[pos + 1:i], i + 1
    return None


def _read_arg(s: str, pos: int):
    """Read a {group} or a single token (digit, letter, control word) at pos."""
    while pos < len(s) and s[pos] == " ":
        pos += 1
    if pos >= len(s):
        return None
    if s[pos] == "{":
        return _read_braced(s, pos)
    word = re.match(r"\\[A-Za-z]+", s[pos:])
    if word:
        return word.group(0), pos + len(word.group(0))
    return s[pos], pos + 1


def _replace_one(s: str, pattern: re.Pattern, build) -> str | None:
    """Replace the first match of pattern using build(s, match_end) -> (text, end), or None."""
    match = pattern.search(s)
    if not match:
        return None
    built = build(s, match)
    if built is None:
        return s[:match.start()] + " " + s[match.end():]
    text, end = built
    return s[:match.start()] + text + s[end:]


FRAC = re.compile(r"\\[dt]?frac(?![A-Za-z])")
SQRT = re.compile(r"\\sqrt(?![A-Za-z])")


def _build_frac(s: str, match):
    """Turn the \\frac at match into ((a)/(b))."""
    top = _read_arg(s, match.end())
    if top is None:
        return None
    bottom = _read_arg(s, top[1])
    if bottom is None:
        return None
    return f"(({top[0]})/({bottom[0]}))", bottom[1]


def _build_sqrt(s: str, match):
    """Turn \\sqrt{a} into sqrt(a) and \\sqrt[n]{a} into (a)**(1/(n))."""
    pos = match.end()
    index = None
    if s[pos:pos + 1] == "[":
        close = s.find("]", pos)
        if close < 0:
            return None
        index = s[pos + 1:close]
        pos = close + 1
    radicand = _read_arg(s, pos)
    if radicand is None:
        return None
    if index is None:
        return f"sqrt({radicand[0]})", radicand[1]
    return f"(({radicand[0]})**(1/({index})))", radicand[1]


def _expand_all(s: str, pattern: re.Pattern, build) -> str:
    """Keep replacing the first match until none are left."""
    for _ in range(200):
        replaced = _replace_one(s, pattern, build)
        if replaced is None:
            return s
        s = replaced
    return s


def _drop_text_macros(s: str) -> str:
    """Remove \\text{...} (units and words) and friends, contents included."""
    pattern = re.compile(r"\\(?:text|textbf|textit|mathrm|mbox)(?![A-Za-z])")
    return _expand_all(s, pattern, lambda t, m: _skip_group(t, m.end()))


def _skip_group(s: str, pos: int):
    """Return ('', end) for the group at pos, so the caller deletes it."""
    group = _read_braced(s, pos)
    if group is None:
        return None
    return "", group[1]


def latex_to_text(s: str):
    """Convert a small LaTeX math snippet to a sympy-parsable string, or None."""
    s = s.replace("$", "")
    s = re.sub(r"\\(?:left|right|displaystyle)(?![A-Za-z])\s*", "", s)
    s = re.sub(r"\\(?:q?quad)(?![A-Za-z])|\\[ ,;!:]", " ", s)
    s = _drop_text_macros(s)
    s = _expand_all(s, FRAC, _build_frac)
    s = _expand_all(s, SQRT, _build_sqrt)
    s = _replace_symbols(s)
    if "\\" in s:
        return None
    return s.strip()


def _replace_symbols(s: str) -> str:
    """Swap operators, powers, braces and thousands commas for sympy syntax."""
    s = re.sub(r"\\(?:cdot|times)(?![A-Za-z])", "*", s)
    s = re.sub(r"\\div(?![A-Za-z])", "/", s)
    s = re.sub(r"\\pi(?![A-Za-z])", "pi", s)
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    return re.sub(r"\b\d{1,3}(?:,\d{3})+\b", lambda m: m.group(0).replace(",", ""), s)


def _exact_decimals(s: str) -> str:
    """Write decimals as Rational('x') so arithmetic stays exact."""
    return re.sub(r"(?<![\w.])(\d*\.\d+)", r"Rational('\1')", s)


def to_expr(s: str):
    """Parse a LaTeX snippet to a sympy expression, or None (never raises)."""
    try:
        text = latex_to_text(s)
        if not text:
            return None
        return parse_expr(_exact_decimals(text), local_dict=dict(LOCAL_NAMES),
                          transformations=TRANSFORMS)
    except Exception:
        return None


# ---------------------------------------------------------------- numbers_in

TOKEN = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
FRAC_NUMBER = re.compile(
    r"(-?)\\[dt]?frac\s*(?:\{\s*(-?\d+)\s*\}|(\d))\s*(?:\{\s*(\d+)\s*\}|(\d))")
SKIP_SPANS = re.compile(
    r"\\texttt\{[^}]*\}"
    r"|\\(?:re)?newcommand\*?\{[^}]*\}\s*\[\d\]"
    r"|\\arraystretch\}\s*\{[^}]*\}"
    r"|\\fontsize\{[^}]*\}\s*\{[^}]*\}"
    r"|compat=[\d.]+")
UNIT_AFTER = re.compile(r"(?:cm|pt|in|em|ex|mm|bp)(?![A-Za-z])")
LENGTH_AFTER = re.compile(
    r"\\(?:textwidth|linewidth|columnwidth|textheight|baselineskip|tabcolsep|"
    r"fboxsep|fboxrule|arraystretch|hsize|parindent|parskip|paperwidth)(?![A-Za-z])")


def _mask(text: str, spans: list[tuple[int, int]]) -> str:
    """Blank the given spans with spaces (offsets stay the same)."""
    chars = list(text)
    for start, stop in spans:
        for i in range(start, stop):
            chars[i] = " "
    return "".join(chars)


def _after_control_word(text: str, pos: int) -> bool:
    """True when the characters before pos end a control word like \\sqrt."""
    return re.search(r"\\[A-Za-z]+$", text[:pos]) is not None


def _is_negative(text: str, pos: int) -> bool:
    """True when the '-' at pos is a sign, not a subtraction."""
    before = text[:pos].rstrip()
    if not before:
        return True
    return not (before[-1].isalnum() or before[-1] in ")}]-")


def _is_layout_number(text: str, start: int, end: int) -> bool:
    """True for numbers that are lengths, colors, codes or part of a word."""
    prev = text[start - 1] if start > 0 else ""
    rest = text[end:]
    if prev.isalpha() and not _after_control_word(text, start):
        return True
    if prev in ("_", "#", "!", "."):
        return True
    if rest[:1] == "!" or rest[:1].isupper():
        return True
    return bool(UNIT_AFTER.match(rest) or LENGTH_AFTER.match(rest))


def _frac_numbers(text: str, masked: str):
    """Find integer fractions; return (Number list, spans to blank)."""
    found = []
    spans = []
    for m in FRAC_NUMBER.finditer(masked):
        top = int(m.group(2) or m.group(3))
        bottom = int(m.group(4) or m.group(5))
        if bottom == 0:
            continue
        negative = m.group(1) == "-" and _is_negative(masked, m.start())
        value = sympy.Rational(top, bottom) * (-1 if negative else 1)
        start = m.start() if negative else m.end(1)
        found.append(Number(value, text[start:m.end()], start))
        spans.append((m.start(), m.end()))
    return found, spans


def numbers_in(text: str) -> list[Number]:
    """Return every numeric literal in a TeX snippet as an exact rational."""
    spans = [(m.start(), m.end()) for m in SKIP_SPANS.finditer(text)]
    masked = _mask(text, spans)
    found, frac_spans = _frac_numbers(text, masked)
    masked = _mask(masked, frac_spans)
    for m in TOKEN.finditer(masked):
        if _is_layout_number(masked, m.start(), m.end()):
            continue
        found.append(_plain_number(text, masked, m))
    return sorted(found, key=lambda n: n.offset)


def _plain_number(text: str, masked: str, m) -> Number:
    """Build a Number from a digit token, taking a directly preceding '-' as its sign."""
    value = sympy.Rational(m.group(0).replace(",", ""))
    start = m.start()
    if start > 0 and masked[start - 1] == "-" and _is_negative(masked, start - 1):
        return Number(-value, text[start - 1:m.end()], start - 1)
    return Number(value, text[start:m.end()], start)


# ---------------------------------------------------------------- printed_match


def _to_rational(exact):
    """Return exact as a sympy Rational, or None if it is not rational."""
    if isinstance(exact, float):
        return sympy.Rational(repr(exact))
    try:
        value = sympy.sympify(exact)
    except Exception:
        return None
    return value if value.is_rational else None


def _is_terminating(value: sympy.Rational) -> bool:
    """True when the decimal expansion of value ends (denominator has only 2s and 5s)."""
    denominator = value.q
    for factor in (2, 5):
        while denominator % factor == 0:
            denominator //= factor
    return denominator == 1


def _round_half_up(value, places: int):
    """Round a sympy number to places decimals, halves away from zero."""
    scale = sympy.Integer(10) ** places
    scaled = value * scale
    shifted = sympy.floor(abs(scaled) + sympy.Rational(1, 2))
    return sympy.Integer(sympy.sign(scaled) * shifted) / scale


def printed_match(exact, printed_raw: str) -> bool:
    """True when exact equals the printed number, or rounds to it at its precision."""
    cleaned = printed_raw.replace("$", "").replace(",", "").strip()
    try:
        printed = sympy.Rational(cleaned)
    except Exception:
        return False
    places = len(cleaned.split(".")[1]) if "." in cleaned else 0
    rational = _to_rational(exact)
    if rational is not None:
        if rational == printed:
            return True
        if _is_terminating(rational):
            return False
        return _round_half_up(rational, places) == printed
    approx = sympy.N(sympy.sympify(exact), 40)
    return _round_half_up(approx, places) == printed


# ---------------------------------------------------------------- check_chain


def _split_top_level(s: str):
    """Split on '=' and \\approx outside braces; return (pieces, separators)."""
    pieces = []
    seps = []
    depth = 0
    last = 0
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and s.startswith("\\approx", i) and depth == 0:
            pieces.append(s[last:i])
            seps.append("approx")
            i += len("\\approx")
            last = i
            continue
        if ch == "\\":
            i += 2
            continue
        depth += _brace_step(ch)
        if ch == "=" and depth == 0:
            pieces.append(s[last:i])
            seps.append("=")
            last = i + 1
        i += 1
    pieces.append(s[last:])
    return pieces, seps


def _brace_step(ch: str) -> int:
    """Return +1 for an opening brace, -1 for a closing one, else 0."""
    if ch == "{":
        return 1
    if ch == "}":
        return -1
    return 0


def _clean_piece(piece: str) -> str:
    """Trim spaces and trailing punctuation from one side of an equation."""
    return piece.strip().rstrip(".,;").strip()


def _is_zero(difference) -> bool:
    """Exact zero test with a numeric backup for hard radicals."""
    if sympy.simplify(difference) == 0:
        return True
    return abs(sympy.N(difference, 30)) < sympy.Float("1e-20")


def _equal_pair(left: str, right: str):
    """True/False for two number sides, None when an equation is not an identity."""
    a = to_expr(left)
    b = to_expr(right)
    if a is None or b is None:
        return None
    if a.free_symbols or b.free_symbols:
        return None
    return _is_zero(a - b)


def _approx_pair(left: str, right: str):
    """Check lhs against a printed rounding on the right."""
    a = to_expr(left)
    printed = numbers_in(right)
    if a is None or a.free_symbols or not printed:
        return None
    return printed_match(a, printed[0].raw)


def check_chain(s: str) -> list[ChainResult]:
    """Check each adjacent pair in a chain a = b = c (and a \\approx 6.43)."""
    pieces, seps = _split_top_level(s)
    pieces = [_clean_piece(p) for p in pieces]
    results = []
    for k, sep in enumerate(seps):
        left, right = pieces[k], pieces[k + 1]
        check = _equal_pair if sep == "=" else _approx_pair
        results.append(ChainResult(left, right, check(left, right) if left and right else None))
    return results


# ---------------------------------------------------------------- substitute_check


def substitute_check(equation_tex: str, var: str, value):
    """Put value in for var in 'L = R'; True if both sides agree, None if unparseable."""
    pieces, seps = _split_top_level(equation_tex)
    if seps != ["="]:
        return None
    left = to_expr(_clean_piece(pieces[0]))
    right = to_expr(_clean_piece(pieces[1]))
    number = to_expr(value) if isinstance(value, str) else sympy.sympify(value)
    if left is None or right is None or number is None:
        return None
    return _agree(left, right, sympy.Symbol(var), number)


def _agree(left, right, symbol, number):
    """Substitute and compare; an undefined side means the value is not a solution."""
    try:
        a = left.subs(symbol, number)
        b = right.subs(symbol, number)
        if a.has(sympy.zoo, sympy.nan, sympy.oo) or b.has(sympy.zoo, sympy.nan, sympy.oo):
            return False
        if a.free_symbols or b.free_symbols:
            return None
        return bool(_is_zero(a - b))
    except Exception:
        return None
