"""Packet lint checks (read-only, no AI): one function per check group.

Every check function takes a `Lesson` and returns a list of `Finding`.
Severities: MUST blocks the author (exit code 1), SHOULD and INFO do not.
See CHECKS_SPEC.md for the rules; the codes (A1, B2, ...) match that file.
"""
from __future__ import annotations

import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

import mathcheck
import sympy
import texparse

SEVERITY_ORDER = {"MUST": 0, "SHOULD": 1, "INFO": 2}


# ---------------------------------------------------------------- records


@dataclass
class Finding:
    severity: str
    code: str
    file: str
    line: int
    message: str


@dataclass
class Lesson:
    """Everything the checks need about one lesson, loaded once."""

    code: str
    root: Path
    packet: texparse.Packet
    packet_path: Path
    packet_body: str
    quiz: texparse.Quiz | None
    quiz_path: Path
    tr_number: int | None
    tr_path: Path | None
    tr_key_path: Path | None
    reads: texparse.ThreeReads | None
    key_reads: texparse.ThreeReads | None
    te_text: str | None
    district: list[dict] | None
    skills: list[dict] | None
    ixl_map: dict[str, str] | None
    budget: dict
    ready_path: Path | None = None

    @property
    def topic(self) -> str:
        return self.code.split("-")[0]

    @property
    def packet_name(self) -> str:
        return self.packet_path.name

    @property
    def quiz_name(self) -> str:
        return self.quiz_path.name

    def lesson_file(self, suffix: str) -> Path:
        return self.root / f"a2_{self.code}_{suffix}"


def must(code, file, line, message) -> Finding:
    return Finding("MUST", code, file, line, message)


def should(code, file, line, message) -> Finding:
    return Finding("SHOULD", code, file, line, message)


def info(code, file, line, message) -> Finding:
    return Finding("INFO", code, file, line, message)


# ---------------------------------------------------------------- number helpers


@dataclass
class Val:
    """A number found in text: its exact value and how it was printed."""

    value: object
    raw: str


def is_trivial(value) -> bool:
    """Integers with |v| <= 2, and 10 and 100, say nothing about reuse."""
    if value.q == 1 and abs(value) <= 2:
        return True
    if value == -16:
        return True  # the gravity coefficient in every projectile item
    return abs(value) in (10, 100)


def is_notable(value) -> bool:
    """Non-integers and numbers of size 10 or more."""
    return value.q != 1 or abs(value) >= 10


def _plain_around(text: str, number) -> bool:
    """True when the only number in text is not part of an expression like 3x or x^2."""
    if "^" in text:
        return False
    after = text[number.offset + len(number.raw):]
    if after[:1].isalpha():
        return False
    before = text[:number.offset]
    return re.fullmatch(r"\s*(?:[A-Za-z]\s*=)?\s*", before) is not None


def value_of(text: str) -> Val | None:
    """The single value a short answer text stands for, or None."""
    clean = text.replace("\\$", "").replace("$", "").strip()
    found = mathcheck.numbers_in(clean)
    if len(found) == 1 and _plain_around(clean, found[0]):
        return Val(found[0].value, found[0].raw)
    expr = mathcheck.to_expr(clean)
    if not isinstance(expr, sympy.Expr) or expr.free_symbols or not expr.is_rational:
        return None
    return Val(sympy.Rational(expr), clean)


def same_value(a: Val, b: Val) -> bool:
    """Exact equality, or one side equals the other's printed rounding (45/7 vs 6.43)."""
    try:
        if a.value == b.value:
            return True
        if "." in b.raw and mathcheck.printed_match(a.value, b.raw):
            return True
        return "." in a.raw and mathcheck.printed_match(b.value, a.raw)
    except Exception:
        return False


def normalize_choice(text: str) -> str:
    """Compare choices ignoring $, spaces, braces and \\dfrac versus \\frac."""
    text = text.replace("$", "").replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac")
    return re.sub(r"[\s{}]", "", text).lower()


def nontrivial_numbers(text: str) -> list:
    """Numbers in text that are not 0, +-1, +-2, 10 or 100."""
    return [n for n in mathcheck.numbers_in(text) if not is_trivial(n.value)]


def shared_values(text_a: str, text_b: str) -> list:
    """Non-trivial values that both texts contain."""
    values_b = {n.value for n in nontrivial_numbers(text_b)}
    shared = {n.value for n in nontrivial_numbers(text_a) if n.value in values_b}
    return sorted(shared)


# ---------------------------------------------------------------- text helpers


def blank_regex(text: str, pattern: str, flags: int = 0) -> str:
    """Replace every match with spaces (newlines kept) so offsets and lines stay put."""
    def blank(match):
        return re.sub(r"[^\n]", " ", match.group(0))
    return re.sub(pattern, blank, text, flags=flags)


def blank_macro_args(text: str, names: list[str]) -> str:
    """Blank \\name{...} calls (the macro and its first group) with spaces."""
    chars = list(text)
    for name in names:
        for offset, _ in texparse.macro_args(text, name, 1):
            end = _macro_end(text, offset, name)
            for i in range(offset, end):
                if chars[i] != "\n":
                    chars[i] = " "
    return "".join(chars)


def _macro_end(text: str, offset: int, name: str) -> int:
    """Index just after the first {group} of the macro starting at offset."""
    pos = offset + len(name) + 1
    while text[pos] in " \t\r\n":
        pos += 1
    group = texparse.read_group(text, pos)
    return group[1]


def line_in(text: str, offset: int, base_line: int = 1) -> int:
    """Line number of an offset inside a text that starts at base_line."""
    return base_line + text.count("\n", 0, offset)


def delatex(text: str) -> str:
    """Rough plain text: no commands, dollars or braces."""
    text = re.sub(r"\\[A-Za-z]+\*?", " ", text)
    text = text.replace("\\_", "_")
    text = re.sub(r"[${}\\]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def squeeze(text: str) -> str:
    """Lowercase letters and digits only: robust against quotes, ligatures and spacing."""
    return re.sub(r"[^a-z0-9]", "", text.lower())


def first_line_with(text: str, pattern: str):
    """(line, match) of the first regex hit in text, or None."""
    match = re.search(pattern, text)
    if not match:
        return None
    return line_in(text, match.start()), match


# ---------------------------------------------------------------- reference items


@dataclass
class RefItem:
    """A district item or a quiz item the packet can be compared with."""

    name: str
    stems: list[str]
    choices: dict[str, str]
    key_texts: list[str]
    slots: list[str]
    kind: str  # "mc", "select_all" or "other"


def district_refs(lesson: Lesson) -> dict[int, RefItem]:
    """District items of this topic, by question number."""
    refs = {}
    for item in lesson.district or []:
        kind = item["type"] if item["type"] in ("mc", "select_all") else "other"
        refs[item["q"]] = RefItem(
            name=f"district Q{item['q']}",
            stems=[item.get("stem", ""), item.get("formB_stem", "")],
            choices=item.get("choices", {}),
            key_texts=[item.get("key", "")],
            slots=item.get("slots", []),
            kind=kind,
        )
    return refs


def _quiz_key_letter(bold_answer: str) -> str | None:
    """The key letter of a quiz MC item: 'D, 5 mi/h' or 'D.' -> 'D'."""
    match = re.match(r"([A-E])(?:[,.]|$)", bold_answer.strip())
    return match.group(1) if match else None


def _strip_key_letter(bold_answer: str) -> str:
    return re.sub(r"^[A-E](?:[,.]\s*|$)", "", bold_answer.strip())


def quiz_refs(lesson: Lesson) -> dict[int, RefItem]:
    """Quiz items by number, with the key letter as a slot when it is single-answer MC."""
    refs = {}
    if lesson.quiz is None:
        return refs
    keys = {k.n: k for k in lesson.quiz.key_items}
    for item in lesson.quiz.items:
        key = keys.get(item.n)
        bold = key.bold_answer if key else ""
        letter = _quiz_key_letter(bold)
        single = letter is not None and not item.select_all
        refs[item.n] = RefItem(
            name=f"quiz item {item.n}",
            stems=[item.stem],
            choices=item.choices,
            key_texts=[_strip_key_letter(bold)] if bold else [],
            slots=[letter] if single else [],
            kind="mc" if single else "other",
        )
    return refs


def ref_values(ref: RefItem) -> list[tuple[str, Val]]:
    """(label, value) for every choice and key of a reference item that has a value."""
    pairs = [(f"choice {letter}", text) for letter, text in ref.choices.items()]
    pairs += [("key", text) for text in ref.key_texts]
    found = []
    for label, text in pairs:
        val = value_of(text)
        if val is not None:
            found.append((label, val))
    return found


def packet_item_values(item) -> list[tuple[str, Val]]:
    """(label, value) for each choice of a Practice item, or each blank when it has none."""
    pairs = [(f"choice {letter}", text) for letter, text in item.choices.items()]
    if not pairs:
        pairs = [("answer", text) for text in item.ans_values]
    found = []
    for label, text in pairs:
        val = value_of(text)
        if val is not None and not is_trivial(val.value):
            found.append((label, val))
    return found


def answer_letters(item) -> list[str]:
    """The answer letters of a Practice item, with the \\textbf{C and F} fallback."""
    if item.answer_letters:
        return item.answer_letters
    return _bold_letters(item.tnote or "")


BOLD_LETTERS = re.compile(r"[A-G](?:(?:\s*,\s*and\s+|\s*,\s*|\s+and\s+|\s+)[A-G])*")


def _bold_letters(note: str) -> list[str]:
    """Letters of the first \\textbf{...} whose content is only letters A-G."""
    for _, args in texparse.macro_args(note, "textbf", 1):
        content = args[0].strip().rstrip(".")
        if BOLD_LETTERS.fullmatch(content):
            return re.findall(r"\b[A-G]\b", content)
    return []


def paralleled_refs(lesson: Lesson, item, district, quiz) -> list[RefItem]:
    """Reference items named in the Practice item's 'parallels' phrase."""
    refs = [district[q] for q in item.parallels_district if q in district]
    refs += [quiz[n] for n in item.parallels_quiz if n in quiz]
    return refs


# ---------------------------------------------------------------- A. number reuse


def check_number_reuse(lesson: Lesson) -> list[Finding]:
    """A1-A6: Practice, Try It and Three Reads numbers versus district and quiz items."""
    findings = []
    district = district_refs(lesson)
    quiz = quiz_refs(lesson)
    if lesson.district is None:
        findings.append(info("A0", lesson.packet_name, 1,
                             f"no district data for topic {lesson.topic}"))
    for item in lesson.packet.practice_items:
        refs = paralleled_refs(lesson, item, district, quiz)
        findings += _practice_reuse(lesson, item, refs)
    findings += _stem_overlap(lesson, district, quiz)
    findings += _three_reads_reuse(lesson, district, quiz)
    findings += _example_value_reuse(lesson, district)
    return findings


def _practice_reuse(lesson, item, refs) -> list[Finding]:
    """A0-A3 for one Practice item."""
    if not refs:
        return []
    findings = _value_reuse(lesson, item, refs)
    letters = answer_letters(item)
    if not letters and item.choices:
        findings.append(info("A0", lesson.packet_name, item.line,
                             f"Practice {item.label}: answer letter not found in tnote"))
        return findings
    findings += _slot_reuse(lesson, item, letters, refs)
    findings += _same_letter_choices(lesson, item, refs)
    return findings


def _value_reuse(lesson, item, refs) -> list[Finding]:
    """A1: a Practice choice has the same value as a choice or key of a paralleled item."""
    findings = []
    for label, val in packet_item_values(item):
        for ref in refs:
            for ref_label, ref_val in ref_values(ref):
                if not same_value(val, ref_val):
                    continue
                findings.append(should(
                    "A1", lesson.packet_name, item.line,
                    f"Practice {item.label} {label} ({val.raw}) has the same value as "
                    f"{ref.name} {ref_label} ({ref_val.raw})"))
    return findings


def _slot_reuse(lesson, item, letters, refs) -> list[Finding]:
    """A2: the Practice answer sits in the answer slot of a paralleled item."""
    findings = []
    for ref in refs:
        if ref.kind == "mc" and len(letters) == 1 and letters == ref.slots:
            findings.append(must(
                "A2", lesson.packet_name, item.line,
                f"Practice {item.label} answer {letters[0]} is {ref.name}'s answer slot "
                f"({ref.slots[0]}); move the answer to another letter"))
        if ref.kind == "select_all" and len(letters) > 1 and set(letters) == set(ref.slots):
            findings.append(must(
                "A2", lesson.packet_name, item.line,
                f"Practice {item.label} answers {', '.join(letters)} are {ref.name}'s "
                f"answer slots ({', '.join(ref.slots)})"))
    return findings


def _same_letter_choices(lesson, item, refs) -> list[Finding]:
    """A3: a Practice choice repeats a paralleled item's choice under the same letter."""
    findings = []
    for ref in refs:
        for letter, text in item.choices.items():
            other = ref.choices.get(letter)
            if other is None or not _choices_equal(text, other):
                continue
            findings.append(should(
                "A3", lesson.packet_name, item.line,
                f"Practice {item.label} choice {letter} ({text}) repeats {ref.name} "
                f"choice {letter} ({other})"))
    return findings


def _choices_equal(a: str, b: str) -> bool:
    if normalize_choice(a) == normalize_choice(b):
        return True
    val_a, val_b = value_of(a), value_of(b)
    return val_a is not None and val_b is not None and same_value(val_a, val_b)


# ---- A4: stems sharing numbers


def _try_it_stem(block) -> str:
    """Try It text up to its first \\ans, without the heading line."""
    text = re.sub(r"\A\\wspart\{[^{}]*\}\{[^{}]*\}", "", block.text)
    cut = re.search(r"\\n?ans(?![A-Za-z])|\\blank(?![A-Za-z])|\\tnote(?![A-Za-z])"
                    r"|\\begin\{minipage\}", text)
    return text[:cut.start()] if cut else text


def _stem_targets(lesson, district, quiz):
    """(file, line, label, stem, expected refs) for every Practice item and Try It."""
    targets = []
    for item in lesson.packet.practice_items:
        refs = paralleled_refs(lesson, item, district, quiz)
        targets.append((item.line, f"Practice {item.label}", item.stem, refs))
    owned = [r for q, r in district.items() if _owned_by(lesson, q)]
    for block in lesson.packet.blocks:
        if block.kind == "Try It":
            targets.append((block.line, f"Try It {block.number}", _try_it_stem(block), owned))
    return targets


def _owned_by(lesson, q: int) -> bool:
    for item in lesson.district or []:
        if item["q"] == q:
            return item.get("lesson") == lesson.code
    return False


def _stem_overlap(lesson, district, quiz) -> list[Finding]:
    findings = []
    everyone = list(district.values()) + list(quiz.values())
    for line, label, stem, expected in _stem_targets(lesson, district, quiz):
        named = {id(r) for r in expected}
        for ref in everyone:
            findings += _compare_stem(lesson, line, label, stem, ref, id(ref) in named)
    return findings


def _compare_stem(lesson, line, label, stem, ref, expected) -> list[Finding]:
    """SHOULD for >= 2 shared numbers with an expected ref, INFO for >= 3 with any other."""
    best = []
    for ref_stem in ref.stems:
        shared = shared_values(stem, ref_stem)
        if len(shared) > len(best):
            best = shared
    numbers = ", ".join(str(v) for v in best)
    notable = [v for v in best if is_notable(v)]
    if expected and (len(notable) >= 2 or len(best) >= 4):
        return [should("A4", lesson.packet_name, line,
                       f"{label} stem shares numbers {numbers} with {ref.name}'s stem")]
    if expected and len(best) >= 2:
        return [info("A4", lesson.packet_name, line,
                     f"{label} stem shares small numbers {numbers} with {ref.name}'s stem")]
    if not expected and len(best) >= 3:
        return [info("A4", lesson.packet_name, line,
                     f"{label} stem shares numbers {numbers} with {ref.name}'s stem")]
    return []


# ---- A5: Three Reads numbers


def visible_numbers(reads: texparse.ThreeReads) -> list:
    """Numbers a student reads on a sheet: pictures and layout commands are blanked."""
    text = blank_regex(reads.text, r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", re.S)
    layout = (r"\\(?:setlength|addtolength|geometry|fontsize|vspace\*?|hspace\*?|rule|blank|"
              r"parbox|renewcommand|newcommand)(?![A-Za-z])(?:\[[^\]]*\]|\{[^{}]*\})*")
    text = blank_regex(text, layout)
    return [(n, line_in(text, n.offset)) for n in mathcheck.numbers_in(text)]


def _te_values(lesson: Lesson) -> list[Val]:
    if lesson.te_text is None:
        return []
    return [Val(n.value, n.raw) for n in mathcheck.numbers_in(lesson.te_text)]


def _all_ref_values(district, quiz) -> list[tuple[str, str, Val]]:
    found = []
    for ref in list(district.values()) + list(quiz.values()):
        for label, val in ref_values(ref):
            found.append((ref.name, label, val))
    return found


def _three_reads_reuse(lesson, district, quiz) -> list[Finding]:
    """A5: Three Reads sheet and key reuse a district or quiz choice value."""
    findings = []
    pool = _all_ref_values(district, quiz)
    te_values = _te_values(lesson)
    sheets = [(lesson.tr_path, lesson.reads), (lesson.tr_key_path, lesson.key_reads)]
    for path, reads in sheets:
        if reads is None:
            continue
        seen = set()
        for number, line in visible_numbers(reads):
            if not is_notable(number.value):
                continue
            val = Val(number.value, number.raw)
            findings += _reads_number(path.name, line, val, pool, te_values, seen)
    return findings


def _reads_number(file, line, val, pool, te_values, seen) -> list[Finding]:
    findings = []
    forced = any(same_value(val, t) for t in te_values)
    for ref_name, label, ref_val in pool:
        key = (str(val.value), ref_name)
        if key in seen or not same_value(val, ref_val):
            continue
        seen.add(key)
        make = info if forced else should
        why = " (the TE's own number)" if forced else ""
        findings.append(make("A5", file, line,
                             f"number {val.raw} equals {ref_name} {label} ({ref_val.raw}){why}"))
    return findings


# ---- A6: Example and Try It answers


def _example_value_reuse(lesson, district) -> list[Finding]:
    findings = []
    pool = [(r.name, label, val) for r in district.values() for label, val in ref_values(r)]
    for blank in lesson.packet.ans_blanks:
        if not blank.block_label.startswith(("Example", "Try It")):
            continue
        val = value_of(blank.content)
        if val is None or not is_notable(val.value):
            continue
        for ref_name, label, ref_val in pool:
            if same_value(val, ref_val):
                findings.append(info(
                    "A6", lesson.packet_name, blank.line,
                    f"{blank.block_label} answer {val.raw} equals {ref_name} {label} "
                    f"({ref_val.raw})"))
    return findings


# ---------------------------------------------------------------- B. stale cross-references

EXAMPLE_LIST = re.compile(
    r"\bExamples?\s+(\d+[A-Za-z]?(?:\s*(?:,|and|&|--|-|\u2013)\s*\d+[A-Za-z]?)*)")
RANGE = re.compile(r"(\d+)[A-Za-z]?\s*(?:--|-|\u2013)\s*(\d+)[A-Za-z]?")
CUT_WORDS = re.compile(r"(?<!not )(?<!never )\b(?:cuts?|left out|not in the packet)\b", re.I)
KEPT_WORD = re.compile(r"(?<!not )\bkept\b", re.I)
TAUGHT_BY = re.compile(r"taught by\s+Examples?\s+(\d+[A-Za-z]?(?:\s*(?:,|and|&)\s*\d+[A-Za-z]?)*)",
                       re.I)
MAX_GAP = 30


def example_numbers(group: str) -> list[int]:
    """'2, 3 and 4' -> [2, 3, 4]; '2-4' -> [2, 3, 4]; '4A' -> [4]."""
    ranged = RANGE.fullmatch(group.strip())
    if ranged:
        return list(range(int(ranged.group(1)), int(ranged.group(2)) + 1))
    return [int(n) for n in re.findall(r"\d+", group)]


def example_mentions(sentence: str) -> list[tuple[int, int, list[int]]]:
    """(start, end, numbers) for every 'Example N' mention in a sentence."""
    return [(m.start(), m.end(), example_numbers(m.group(1)))
            for m in EXAMPLE_LIST.finditer(sentence)]


def mention_before(mentions, position: int):
    """The Example mention that ends nearest before position (within MAX_GAP), or None."""
    best = None
    for start, end, numbers in mentions:
        if end <= position and position - end <= MAX_GAP:
            if best is None or end > best[1]:
                best = (start, end, numbers)
    return best


def split_sentences(text: str) -> list[str]:
    return [s for s in re.split(r"\.\s+|;|\n", text) if s.strip()]


def sentence_claims(sentence: str):
    """Return (cut numbers, kept numbers) a sentence claims about Examples.

    A word like 'cut' belongs to the Example mention nearest before it (within 30
    characters, same sentence); 'kept' and 'taught by' work the same way, and a
    number that the sentence also calls cut is never reported as kept or taught.
    """
    mentions = example_mentions(sentence)
    cut, kept = set(), set()
    for match in CUT_WORDS.finditer(sentence):
        found = mention_before(mentions, match.start())
        if found:
            cut.update(found[2])
    for match in KEPT_WORD.finditer(sentence):
        found = mention_before(mentions, match.start())
        if found:
            kept.update(found[2])
    for match in TAUGHT_BY.finditer(sentence):
        kept.update(example_numbers(match.group(1)))
    return cut, kept - cut


def cross_ref_sources(lesson: Lesson):
    """(file, line, text) for every text that talks about Examples, Practice or Try It."""
    sources = []
    if lesson.quiz is not None:
        sources += [(lesson.quiz_name, k.line, k.text) for k in lesson.quiz.key_items]
        if lesson.quiz.left_off:
            sources.append((lesson.quiz_name, *lesson.quiz.left_off))
        header = texparse.header_comment(texparse.read_tex(lesson.quiz_path))
        sources.append((lesson.quiz_name, 1, header))
    packet = lesson.packet
    if packet.quiztarget:
        sources.append((lesson.packet_name, *packet.quiztarget))
    if packet.topictarget:
        sources.append((lesson.packet_name, packet.topictarget[0], packet.topictarget[2]))
    sources += [(lesson.packet_name, n.line, n.text) for n in packet.tnotes]
    return sources


def check_cross_references(lesson: Lesson) -> list[Finding]:
    """B1-B5: stale mentions of cut or kept Examples, Practice numbers, district slots."""
    findings = []
    findings += _kept_and_cut(lesson)
    findings += _practice_and_tryit_cites(lesson)
    findings += _practice_te_cites(lesson)
    findings += _district_slot_cites(lesson)
    findings += _quiz_existence(lesson)
    return findings


def packet_says_no_quiz(lesson: Lesson) -> bool:
    """True when the packet says the teacher gives no quiz (Topic 2 from 2-3 on)."""
    packet = lesson.packet
    texts = [n.text for n in packet.tnotes]
    if packet.quiztarget:
        texts.append(packet.quiztarget[1])
    return any(NO_QUIZ.search(t) for t in texts)


def _quiz_unused(finding: Finding, lesson: Lesson) -> Finding:
    """A stale quiz-key citation is only INFO when the packet says that quiz is not given."""
    if finding.file != lesson.quiz_name or finding.severity == "INFO":
        return finding
    return info(finding.code, finding.file, finding.line,
                finding.message + " (the packet says this quiz is not given)")


def _kept_and_cut(lesson) -> list[Finding]:
    """B1: text calls an Example cut that the packet has, or kept that it lacks."""
    findings = []
    have = set(lesson.packet.examples)
    for file, line, text in cross_ref_sources(lesson):
        for sentence in split_sentences(text):
            cut, kept = sentence_claims(sentence)
            for n in sorted(cut & have):
                findings.append(must("B1", file, line,
                                     f"says Example {n} is cut but the packet has Example {n}: "
                                     f"{_snip(sentence)}"))
            for n in sorted(kept - have):
                findings.append(must("B1", file, line,
                                     f"says Example {n} is kept/taught but the packet has no "
                                     f"Example {n}: {_snip(sentence)}"))
    return findings


def _snip(text: str, size: int = 90) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= size else text[:size] + "..."


PRACTICE_CITE = re.compile(r"(?<!TE )(?<!TE's )\bPractice\s+(\d+)")
TRYIT_CITE = re.compile(r"(?<!TE )(?<!TE's )\bTry It\s+(\d+)")
TRYIT_OF_EXAMPLE = re.compile(r"\s*of (?:the )?(?:cut )?Example", re.I)
ABSENT_WORDS = re.compile(r"out of the packet|not in the packet|\bcut\b|left off|left out|no Practice",
                          re.I)


def _quiz_cite_sources(lesson):
    """Quiz key items, 'left off' text and \\quiztarget: where the quiz names packet items."""
    sources = []
    if lesson.quiz is not None:
        sources += [(lesson.quiz_name, k.line, k.text) for k in lesson.quiz.key_items]
        if lesson.quiz.left_off:
            sources.append((lesson.quiz_name, *lesson.quiz.left_off))
    if lesson.packet.quiztarget:
        sources.append((lesson.packet_name, *lesson.packet.quiztarget))
    return sources


def _practice_and_tryit_cites(lesson) -> list[Finding]:
    """B2: a cited Practice or Try It number the packet does not have.

    A sentence that says the item is out of the packet ("stays out of the packet",
    "left off", "cut") or "Try It 3 of the cut Example 3" is not a stale citation.
    """
    findings = []
    for file, line, text in _quiz_cite_sources(lesson):
        for sentence in split_sentences(text):
            if ABSENT_WORDS.search(sentence):
                continue
            findings += _missing_cites(lesson, file, line, sentence)
    return findings


def _missing_cites(lesson, file, line, sentence) -> list[Finding]:
    findings = []
    count = len(lesson.packet.practice_items)
    tryits = set(lesson.packet.tryits)
    for match in PRACTICE_CITE.finditer(sentence):
        if int(match.group(1)) > count:
            findings.append(must("B2", file, line,
                                 f"cites Practice {match.group(1)} but the packet has "
                                 f"{count} Practice items"))
    for match in TRYIT_CITE.finditer(sentence):
        if TRYIT_OF_EXAMPLE.match(sentence, match.end()):
            continue
        if int(match.group(1)) not in tryits:
            findings.append(must("B2", file, line,
                                 f"cites Try It {match.group(1)} but the packet has none"))
    return findings


TE_PAIR = re.compile(r"Practice\s+(\d+)\s*\(TE Practice\s+(\d+)")


def _practice_te_cites(lesson) -> list[Finding]:
    """B3: 'Practice N (TE Practice M' but the packet's Practice N tnote disagrees."""
    findings = []
    items = {i.label: i for i in lesson.packet.practice_items}
    for file, line, text in _quiz_cite_sources(lesson):
        for match in TE_PAIR.finditer(text):
            item = items.get(match.group(1))
            if item is None:
                continue
            note = item.tnote or ""
            mentioned = re.search(rf"TE\s+Practice\s+{match.group(2)}\b", note)
            if mentioned and "Not a TE item" not in note:
                continue
            findings.append(should("B3", file, line,
                                   f"cites Practice {match.group(1)} (TE Practice "
                                   f"{match.group(2)}) but the packet's tnote does not"))
    return findings


QUESTION_HEAD = re.compile(r"Question\s+(\d+)[^:()]*\(Savvas\s+(\d+)\)")
SLOT_AFTER_COLON = re.compile(r":\s+([A-G])(?=[,.;)])")
TNOTE_DISTRICT = re.compile(r"district\s+Q(\d+)(?:(?!\.\s)[^:;)])*?:\s+([A-G])(?=[,.;)])")


def _district_slot_cites(lesson) -> list[Finding]:
    """B4: \\topictarget and tnote lines name the wrong Savvas number or answer slot."""
    if lesson.district is None:
        return []
    by_q = {item["q"]: item for item in lesson.district}
    findings = []
    packet = lesson.packet
    if packet.topictarget:
        line, _topic, text = packet.topictarget
        findings += _topictarget_cites(lesson, by_q, line, text)
    for note in packet.tnotes:
        for match in TNOTE_DISTRICT.finditer(note.text):
            findings += _slot_cite(lesson, by_q, note.line, int(match.group(1)), match.group(2))
    return findings


def _topictarget_cites(lesson, by_q, line, text) -> list[Finding]:
    findings = []
    heads = list(QUESTION_HEAD.finditer(text))
    for k, head in enumerate(heads):
        stop = heads[k + 1].start() if k + 1 < len(heads) else len(text)
        q, savvas = int(head.group(1)), int(head.group(2))
        item = by_q.get(q)
        if item is None:
            findings.append(should("B4", lesson.packet_name, line,
                                   f"topictarget names Question {q}, not in the district data"))
            continue
        if item["savvas"] != savvas:
            findings.append(must("B4", lesson.packet_name, line,
                                 f"Question {q} is Savvas {item['savvas']} in the district "
                                 f"data, not Savvas {savvas}"))
        slot = SLOT_AFTER_COLON.search(text[head.end():stop])
        if slot:
            findings += _slot_cite(lesson, by_q, line, q, slot.group(1))
    return findings


def _slot_cite(lesson, by_q, line, q: int, letter: str) -> list[Finding]:
    item = by_q.get(q)
    if item is None:
        return [should("B4", lesson.packet_name, line,
                       f"names district Q{q}, not in the district data")]
    if not item["slots"] or letter in item["slots"]:
        return []
    return [must("B4", lesson.packet_name, line,
                 f"says district Q{q} is {letter} but its answer slot is "
                 f"{', '.join(item['slots'])}")]


NO_QUIZ = re.compile(
    r"(?i:\bno (?:teacher|short-form) quiz\b)|(?:\A|[.;]\s+)No quiz\b(?!\s+(?:item|or)\b)(?!,)")


def _quiz_existence(lesson) -> list[Finding]:
    """B5: 'no quiz' text while a quiz file exists, or a missing quiz that nothing explains."""
    packet = lesson.packet
    texts = [(n.line, n.text) for n in packet.tnotes]
    if packet.quiztarget:
        texts.append(packet.quiztarget)
    says_none = [(line, t) for line, t in texts if NO_QUIZ.search(t)]
    if lesson.quiz is not None:
        return [should("B5", lesson.packet_name, line,
                       "says there is no teacher quiz but a2_%s_quiz_fast.tex exists: "
                       "confirm with the teacher which is true" % lesson.code)
                for line, _ in says_none]
    if says_none:
        return []
    return [info("B5", lesson.packet_name, 1,
                 f"no a2_{lesson.code}_quiz_fast.tex and nothing in the packet says so")]


# ---------------------------------------------------------------- C. skills and IXL


def normalize_name(name: str) -> str:
    name = name.replace("\\&", "&")
    return re.sub(r"[^a-z0-9]", "", name.lower())


def check_ixl(lesson: Lesson) -> list[Finding]:
    """C1-C5: IXL codes, names, starred skills and the quiz replacement line."""
    findings = []
    rows = lesson.packet.ixl_rows
    starred = [r for r in rows if r.starred]
    findings += _ixl_map_checks(lesson, rows)
    findings += _skills_file_checks(lesson, starred)
    findings += _quiz_replacement(lesson, starred)
    findings += _starred_count(lesson, rows, starred)
    return findings


def _ixl_map_checks(lesson, rows) -> list[Finding]:
    """C1 and C2."""
    if lesson.ixl_map is None:
        return [info("C1", lesson.packet_name, 1, "no IXL skill map found; code checks skipped")]
    findings = []
    for row in rows:
        mapped = lesson.ixl_map.get(row.code)
        if mapped is None:
            findings.append(must("C1", lesson.packet_name, row.line,
                                 f"IXL code {row.code} is not in the IXL skill map"))
        elif normalize_name(row.name) != normalize_name(mapped):
            findings.append(should("C2", lesson.packet_name, row.line,
                                   f"IXL {row.code} is printed as '{row.name}', "
                                   f"the map says '{mapped}'"))
    return findings


def _skills_file_checks(lesson, starred) -> list[Finding]:
    """C3."""
    if lesson.skills is None:
        return [info("C3", lesson.packet_name, 1,
                     f"no a2-lesson-skills.json entry for lesson {lesson.code}")]
    known = {s["code"] for s in lesson.skills}
    return [info("C3", lesson.packet_name, row.line,
                 f"starred {row.code} is not in a2-lesson-skills.json for {lesson.code}")
            for row in starred if row.code not in known]


def quiz_replacement_codes(lesson) -> set[str] | None:
    """IXL codes named on the quiz's 'IXL replacement' line, or None without a line."""
    if lesson.quiz is None or lesson.quiz.ixl_line is None:
        return None
    text = lesson.quiz.ixl_line[1]
    codes = set(re.findall(r"\b[A-Z0-9]{3}\b", text))
    known = set(lesson.ixl_map or {})
    return {c for c in codes if c in known} if known else codes


def _quiz_replacement(lesson, starred) -> list[Finding]:
    """C4."""
    codes = quiz_replacement_codes(lesson)
    if codes is None:
        return []
    packet_codes = {r.code for r in starred}
    if codes == packet_codes:
        return []
    line = lesson.quiz.ixl_line[0]
    return [should("C4", lesson.quiz_name, line,
                   f"quiz IXL replacement names {sorted(codes)} but the packet stars "
                   f"{sorted(packet_codes)}")]


def _starred_count(lesson, rows, starred) -> list[Finding]:
    """C5."""
    if not starred:
        return [must("C5", lesson.packet_name, rows[0].line if rows else 1,
                     "no starred IXL skill in the packet")]
    if len(starred) > 3:
        return [should("C5", lesson.packet_name, starred[0].line,
                       f"{len(starred)} starred IXL skills (3 is the most)")]
    return []


# ---------------------------------------------------------------- D. PDFs and pages


def run_tool(args: list[str]) -> bytes | None:
    """Run a poppler tool read-only; None when it is missing, slow or fails."""
    if shutil.which(args[0]) is None:
        return None
    try:
        done = subprocess.run(args, capture_output=True, timeout=20)
    except (subprocess.TimeoutExpired, OSError):
        return None
    return done.stdout if done.returncode == 0 else None


def pdf_pages(path: Path) -> int | None:
    """Page count from pdfinfo, or None."""
    out = run_tool(["pdfinfo", str(path)])
    if out is None:
        return None
    match = re.search(r"^Pages:\s+(\d+)", out.decode("utf-8", "replace"), re.M)
    return int(match.group(1)) if match else None


def pdf_text(path: Path) -> str | None:
    """Plain text from pdftotext, or None."""
    out = run_tool(["pdftotext", "-enc", "UTF-8", str(path), "-"])
    if out is None:
        return None
    return out.decode("utf-8", "replace").replace("\u2212", "-").replace("\u2013", "-")


def _pdf_entries(lesson: Lesson):
    """(label, pdf, tex, budget key) for each PDF the lesson should have."""
    entries = [
        ("student packet", lesson.lesson_file("fast.pdf"), lesson.packet_path, "fast"),
        ("teacher packet", lesson.lesson_file("fast_teacher.pdf"), lesson.packet_path,
         "fast_teacher"),
    ]
    if lesson.tr_path is not None:
        entries.append(("Three Reads", lesson.tr_path.with_suffix(".pdf"), lesson.tr_path,
                        "threereads"))
        entries.append(("Three Reads key", lesson.tr_key_path.with_suffix(".pdf"),
                        lesson.tr_key_path, "threereads_key"))
    if lesson.quiz is not None:
        entries.append(("quiz", lesson.quiz_path.with_suffix(".pdf"), lesson.quiz_path,
                        "quiz_max"))
    return entries


def check_pdfs(lesson: Lesson) -> list[Finding]:
    """D1-D7: PDFs exist, have the right page count, are fresh, and match the source."""
    findings = []
    findings += _pdf_files(lesson)
    student = lesson.lesson_file("fast.pdf")
    if student.exists():
        findings += _student_pdf_text(lesson, student)
    findings += _ready_pages(lesson)
    return findings


def _pdf_files(lesson) -> list[Finding]:
    findings = []
    tool_note_given = False
    for label, pdf, tex, key in _pdf_entries(lesson):
        if not pdf.exists():
            findings.append(must("D1", pdf.name, 1, f"{label} PDF is missing"))
            continue
        pages = pdf_pages(pdf)
        if pages is None and not tool_note_given:
            tool_note_given = True
            findings.append(info("D2", pdf.name, 1, "pdfinfo is unavailable; page counts skipped"))
        findings += _page_count(lesson, label, pdf, key, pages)
        findings += _freshness(label, pdf, tex)
    return findings


def _page_count(lesson, label, pdf, key, pages) -> list[Finding]:
    """D2."""
    if pages is None:
        return []
    limit = lesson.budget[key]
    if key == "quiz_max":
        if pages > limit:
            return [must("D2", pdf.name, 1, f"{label} has {pages} pages, the limit is {limit}")]
        return []
    if pages != limit:
        return [must("D2", pdf.name, 1, f"{label} has {pages} pages, the budget is {limit}")]
    return []


def _freshness(label, pdf, tex) -> list[Finding]:
    """D3 and D4."""
    if pdf.stat().st_mtime >= tex.stat().st_mtime:
        return []
    if label == "student packet":
        return [should("D4", pdf.name, 1,
                       f"{pdf.name} is older than {tex.name}: rebuild unless the edit was "
                       "teacher-only")]
    return [must("D3", pdf.name, 1, f"{label} PDF is older than {tex.name}: rebuild it")]


def _student_pdf_text(lesson, pdf) -> list[Finding]:
    text = pdf_text(pdf)
    if text is None:
        return [info("D5", pdf.name, 1, "pdftotext is unavailable; PDF text checks skipped")]
    return _practice_numbers_printed(lesson, pdf, text) + _teacher_words_in_student(lesson, pdf, text)


def _number_tokens(raw: str) -> list[str]:
    """Digit strings to look for in the PDF: '\\frac15' gives ['1', '5']."""
    frac = mathcheck.FRAC_NUMBER.fullmatch(raw)
    if frac:
        tokens = [frac.group(2) or frac.group(3), frac.group(4) or frac.group(5)]
        tokens = [t.lstrip("-") for t in tokens]
    else:
        tokens = re.findall(r"\d+(?:[.,]\d+)*", raw)
    return [t for t in tokens if not is_trivial(sympy.Rational(t.replace(",", "")))]


def _in_text(token: str, text: str) -> bool:
    return re.search(rf"(?<!\d){re.escape(token)}(?!\d)", text) is not None


def _practice_numbers_printed(lesson, pdf, text) -> list[Finding]:
    """D5: every non-trivial Practice number must appear in the student PDF."""
    findings = []
    for item in lesson.packet.practice_items:
        source = item.stem + " " + " ".join(item.choices.values())
        missing = []
        for number in mathcheck.numbers_in(source):
            for token in _number_tokens(number.raw):
                if not _in_text(token, text) and token not in missing:
                    missing.append(token)
        if missing:
            findings.append(must(
                "D5", pdf.name, 1,
                f"Practice {item.label} number(s) {', '.join(missing)} are in {lesson.packet_name} "
                "but not in the PDF: the PDF predates a student-visible edit"))
    return findings


def _teacher_words_in_student(lesson, pdf, text) -> list[Finding]:
    """D6: teacher-appendix words show up in the student PDF."""
    findings = []
    if re.search(r"\bTE answer", text):
        findings.append(must("D6", pdf.name, 1, "student PDF contains 'TE answer'"))
    flat = squeeze(text)
    for label, box in _appendix_boxes(lesson):
        words = squeeze(delatex(box))[:30]
        if len(words) >= 20 and words in flat:
            findings.append(must("D6", pdf.name, 1,
                                 f"student PDF contains the start of the {label} box"))
    return findings


def _appendix_boxes(lesson):
    boxes = []
    if lesson.packet.quiztarget:
        boxes.append(("quiztarget", lesson.packet.quiztarget[1]))
    if lesson.packet.topictarget:
        boxes.append(("topictarget", lesson.packet.topictarget[2]))
    return boxes


READY_ROW = re.compile(r"^\|\s*(a2_[^\s|]+\.pdf)[^|]*\|\s*(\d+)\s*\|", re.M)


def _ready_pages(lesson) -> list[Finding]:
    """D7: the READY report's page counts match the PDFs."""
    if lesson.ready_path is None:
        return []
    if not lesson.ready_path.exists():
        return [info("D7", lesson.ready_path.name, 1, "--ready file not found")]
    text = texparse.read_tex(lesson.ready_path)
    findings = []
    for match in READY_ROW.finditer(text):
        pdf = lesson.root / match.group(1)
        if not match.group(1).startswith(f"a2_{lesson.code}_") or not pdf.exists():
            continue
        pages = pdf_pages(pdf)
        if pages is not None and pages != int(match.group(2)):
            findings.append(should("D7", lesson.ready_path.name, line_in(text, match.start()),
                                   f"READY says {match.group(1)} has {match.group(2)} pages, "
                                   f"pdfinfo says {pages}"))
    return findings


# ---------------------------------------------------------------- E. answers (sympy)


def _math_spans(text: str) -> list[tuple[int, str]]:
    """(offset, content) of every $...$ span; \\$ is a dollar sign, not math."""
    hidden = text.replace("\\$", "  ")
    return [(m.start(1), m.group(1)) for m in re.finditer(r"\$([^$]+)\$", hidden)]


UNIT_MACROS = ("\\text", "\\mbox", "\\mathrm")
ROUNDED_INPUT = re.compile(r"\d\.\d.*\\approx")  # rounded inputs: the printed value may differ
MIXED_NUMBER = re.compile(r"\d\s*\\[dt]?frac")  # 16\tfrac{25}{28} is a mixed number
FUNCTION_CALL = re.compile(r"[A-Za-z]\s*(?:\\left)?\s*\(")  # f(0) is a function, not f times 0


def _unsafe_span(span: str) -> bool:
    """True for math that sympy would misread (units, mixed numbers, f(0), rounded inputs)."""
    if any(macro in span for macro in UNIT_MACROS):
        return True
    patterns = (MIXED_NUMBER, FUNCTION_CALL, ROUNDED_INPUT)
    return any(pattern.search(span) for pattern in patterns)


@dataclass
class ChainCount:
    checked: int = 0
    skipped: int = 0


def _chain_sources(lesson):
    """(file, base line, text) for every text whose equalities are checked."""
    sources = [(lesson.packet_name, a.line, a.content) for a in lesson.packet.ans_blanks]
    sources += [(lesson.packet_name, n.line, n.text) for n in lesson.packet.tnotes]
    if lesson.quiz is not None:
        sources += [(lesson.quiz_name, k.line, k.text) for k in lesson.quiz.key_items]
    if lesson.key_reads is not None:
        sources.append((lesson.tr_key_path.name, 1, lesson.key_reads.text))
    return sources


def check_answers(lesson: Lesson) -> list[Finding]:
    """E1-E3: false equalities in the text, and Practice answer text versus its choice."""
    findings = []
    count = ChainCount()
    for file, base, text in _chain_sources(lesson):
        for offset, span in _math_spans(text):
            findings += _check_span(file, line_in(text, offset, base), span, count)
    findings += _answer_text_vs_choice(lesson)
    findings.append(info("E3", lesson.packet_name, 1,
                         f"sympy checked {count.checked} equalities "
                         f"({count.skipped} skipped as unparseable)"))
    return findings


def _check_span(file, line, span, count: ChainCount) -> list[Finding]:
    """E1 for one $...$ span; only equalities between variable-free numbers can fail."""
    if _unsafe_span(span):
        count.skipped += 1
        return []
    try:
        results = mathcheck.check_chain(span)
    except Exception:
        count.skipped += 1
        return []
    findings = []
    for result in results:
        if result.ok is None:
            count.skipped += 1
            continue
        count.checked += 1
        if not result.ok:
            findings.append(must("E1", file, line,
                                 f"false equality: {result.lhs} = {result.rhs}"))
    return findings


def _answer_text_vs_choice(lesson) -> list[Finding]:
    """E2: the tnote's answer text and the lettered choice have different values."""
    findings = []
    for item in lesson.packet.practice_items:
        letters = answer_letters(item)
        if len(letters) != 1 or letters[0] not in item.choices or not item.answer_text:
            continue
        said = value_of(item.answer_text)
        printed = value_of(item.choices[letters[0]])
        if said is None or printed is None or same_value(said, printed):
            continue
        findings.append(must(
            "E2", lesson.packet_name, item.tnote_line or item.line,
            f"Practice {item.label} tnote says {letters[0]}, {item.answer_text} but choice "
            f"{letters[0]} is {item.choices[letters[0]]}"))
    return findings


# ---------------------------------------------------------------- F. house format


def check_house_format(lesson: Lesson) -> list[Finding]:
    """F1-F7: required parts, Example/Try It pairs, Three Reads form, hygiene."""
    findings = []
    findings += _required_parts(lesson)
    findings += _example_pairs(lesson)
    findings += _three_reads_form(lesson)
    findings += _encoding_problems(lesson)
    findings += _color_meaning(lesson)
    findings += _overfull_boxes(lesson)
    findings += _sign_collisions(lesson)
    return findings


def _required_parts(lesson) -> list[Finding]:
    """F1."""
    packet = lesson.packet
    body = blank_macro_args(lesson.packet_body, TEACHER_ARGS).lower()
    kinds = {b.kind for b in packet.blocks}
    wanted = [
        (packet.topictarget is not None, "\\topictarget"),
        (packet.quiztarget is not None or lesson.quiz is None, "\\quiztarget"),
        ("essential question" in body, "Essential question"),
        ("Explore" in kinds, "\\wspart{Explore}"),
        ("notice" in body, "Notice"),
        ("wonder" in body, "Wonder"),
        ("IXL" in kinds, "\\wspart{IXL}"),
        (re.search(r"smartscore\s+(?:of\s+)?70", body) is not None, "SmartScore 70"),
        (lesson.tr_number is not None, "a Three Reads pointer"),
    ]
    return [must("F1", lesson.packet_name, 1, f"packet lacks {name}")
            for present, name in wanted if not present]


TE_EXAMPLE = re.compile(r"\\begin\{example\}\{(\d+)\}")
TE_TRYIT = re.compile(r"\\begin\{tryit\}\{(\d+)\}")


def _example_pairs(lesson) -> list[Finding]:
    """F2."""
    packet = lesson.packet
    findings = []
    for number in packet.examples:
        if number not in packet.tryits:
            findings.append(should("F2", lesson.packet_name,
                                   _block_line(packet, "Example", number),
                                   f"Example {number} has no Try It {number}"))
    if lesson.te_text is None:
        return findings + [info("F2", lesson.packet_name, 1,
                                f"a2_{lesson.code}_TE.tex is missing; TE numbers not checked")]
    te_examples = {int(n) for n in TE_EXAMPLE.findall(lesson.te_text)}
    te_tryits = {int(n) for n in TE_TRYIT.findall(lesson.te_text)}
    findings += _not_in_te(lesson, "Example", packet.examples, te_examples)
    findings += _not_in_te(lesson, "Try It", packet.tryits, te_tryits)
    return findings


def _block_line(packet, kind: str, number: int) -> int:
    for block in packet.blocks:
        if block.kind == kind and block.number == number:
            return block.line
    return 1


def _not_in_te(lesson, kind, numbers, in_te) -> list[Finding]:
    return [must("F2", lesson.packet_name, _block_line(lesson.packet, kind, n),
                 f"{kind} {n} is not in a2_{lesson.code}_TE.tex")
            for n in numbers if n not in in_te]


def _three_reads_form(lesson) -> list[Finding]:
    """F3."""
    if lesson.tr_number is None:
        return []
    sheet = f"a2_{lesson.code}_threereads_p{lesson.tr_number}.tex"
    if lesson.reads is None:
        return [must("F3", lesson.packet_name, 1, f"Three Reads sheet {sheet} is missing")]
    findings = _sheet_parts(lesson, sheet)
    findings += _key_parts(lesson, sheet)
    return findings


def _sheet_parts(lesson, sheet) -> list[Finding]:
    reads = lesson.reads
    required = [(reads.has_draft1, "Draft 1"), (reads.has_draft2, "Draft 2"),
                (reads.has_partner_feedback, "partner feedback"),
                (reads.has_test_rule, "Test your rule"), (reads.has_my_rule, "My rule")]
    findings = [must("F3", sheet, 1, f"Three Reads sheet lacks {name}")
                for present, name in required if not present]
    if reads.tikz_count == 0:
        findings.append(should("F3", sheet, 1, "Three Reads sheet has no tikzpicture"))
    findings += _draft2_words(reads, sheet)
    return findings


def _draft2_words(reads, sheet) -> list[Finding]:
    lowered = reads.text.lower()
    start = lowered.find("draft 2")
    if start < 0:
        return []
    after = lowered[start:]
    return [should("F3", sheet, 1, f"Draft 2 lacks '{word.capitalize()}'")
            for word in ("claim", "evidence", "reasoning") if word not in after]


def _key_parts(lesson, sheet) -> list[Finding]:
    key_name = f"a2_{lesson.code}_threereads_p{lesson.tr_number}_key.tex"
    if lesson.key_reads is None:
        return [must("F3", key_name, 1, f"Three Reads key {key_name} is missing")]
    if not re.search(r"\bgrad(?:e|ing)\b", lesson.key_reads.text, re.I):
        return [should("F3", key_name, 1, "Three Reads key has no grading line "
                                           "('Grade the rule, not the side')")]
    return []


def lesson_tex_files(lesson: Lesson) -> list[Path]:
    """The lesson's .tex files that exist."""
    paths = [lesson.packet_path, lesson.quiz_path, lesson.tr_path, lesson.tr_key_path,
             lesson.lesson_file("TE.tex")]
    return [p for p in paths if p is not None and p.exists()]


def _encoding_problems(lesson) -> list[Finding]:
    """F4."""
    findings = []
    for path in lesson_tex_files(lesson):
        text = texparse.read_tex(path)
        found = first_line_with(text, "\x0c")
        if found:
            findings.append(should("F4", path.name, found[0], "form feed character (^L)"))
        found = first_line_with(text, "\u00c3|\u00e2\u20ac")
        if found:
            findings.append(should("F4", path.name, found[0],
                                   "mojibake (text saved with the wrong encoding)"))
    return findings


COLOR_MEANING = re.compile(r"\b(?:in|drawn in|the) (?:blue|red|green|orange|purple)\b", re.I)
GRAY_STYLE = re.compile(r"\[gray\]|gray!")
TEACHER_ARGS = ["tnote", "quiztarget", "topictarget", "teacheronly"]


def student_text(lesson) -> list[tuple[str, str]]:
    """(file, text) a student sees: packet without teacher boxes, and the Three Reads sheet."""
    body = blank_macro_args(lesson.packet_body, TEACHER_ARGS)
    texts = [(lesson.packet_name, body)]
    if lesson.reads is not None:
        texts.append((lesson.tr_path.name, lesson.reads.text))
    return texts


def _color_meaning(lesson) -> list[Finding]:
    """F5."""
    findings = []
    for file, text in student_text(lesson):
        for match in COLOR_MEANING.finditer(text):
            findings.append(should("F5", file, line_in(text, match.start()),
                                   f"color as meaning ('{match.group(0)}') fails on grayscale "
                                   "copies"))
        for pic in re.finditer(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", text, re.S):
            hit = GRAY_STYLE.search(pic.group(0))
            if hit:
                line = line_in(text, pic.start() + hit.start())
                findings.append(info("F5", file, line,
                                     "gray style in a picture: check it still reads on a "
                                     "grayscale copy"))
    return findings


OVERFULL = re.compile(r"Overfull \\hbox \((\d+(?:\.\d+)?)pt too wide")


def _overfull_boxes(lesson) -> list[Finding]:
    """F6: wide overfull boxes in a build log that is newer than the packet."""
    findings = []
    for log in (lesson.lesson_file("fast.log"), lesson.root / "build" / f"a2_{lesson.code}_fast.log"):
        if not log.exists() or log.stat().st_mtime <= lesson.packet_path.stat().st_mtime:
            continue
        for number, line in enumerate(texparse.read_tex(log).split("\n"), start=1):
            match = OVERFULL.search(line)
            if match and float(match.group(1)) > 10:
                findings.append(should("F6", log.name, number,
                                       f"overfull box {match.group(1)}pt too wide"))
    return findings


SIGN_COLLISION = re.compile(r"\+\s*-|\+\\,\s*-")


def _sign_collisions(lesson) -> list[Finding]:
    """F7."""
    findings = []
    for blank in lesson.packet.ans_blanks:
        if SIGN_COLLISION.search(blank.content):
            findings.append(info("F7", lesson.packet_name, blank.line,
                                 f"'+ -' sign collision in answer: {_snip(blank.content, 50)}"))
    return findings


# ---------------------------------------------------------------- run everything

CHECK_GROUPS = [
    check_number_reuse,
    check_cross_references,
    check_ixl,
    check_pdfs,
    check_answers,
    check_house_format,
]


def run_all(lesson: Lesson) -> list[Finding]:
    """Every check group, sorted MUST, SHOULD, INFO, then file and line."""
    findings = []
    for group in CHECK_GROUPS:
        findings += group(lesson)
    if packet_says_no_quiz(lesson):
        findings = [_quiz_unused(f, lesson) for f in findings]
    return sorted(findings, key=lambda f: (SEVERITY_ORDER[f.severity], f.file, f.line, f.code))
