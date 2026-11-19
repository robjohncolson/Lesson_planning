"""Read Algebra 2 LaTeX lesson packets, quizzes and Three Reads sheets (stdlib only).

Every record carries a 1-based `line` in the ORIGINAL file. Comments are blanked
with spaces (never removed) so offsets and line numbers never move.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path


# ---------------------------------------------------------------- records


@dataclass
class Block:
    kind: str
    number: int | None
    title: str
    line: int
    end_line: int
    text: str


@dataclass
class PracticeItem:
    label: str
    title: str
    line: int
    stem: str
    choices: dict[str, str]
    answer_letters: list[str]
    answer_text: str
    tnote: str | None
    tnote_line: int | None
    parallels_district: list[int]
    parallels_quiz: list[int]
    ans_values: list[str]


@dataclass
class Ans:
    line: int
    width: str
    content: str
    block_label: str


@dataclass
class Note:
    line: int
    text: str
    block_label: str


@dataclass
class Ixl:
    code: str
    starred: bool
    name: str
    line: int


@dataclass
class Packet:
    path: str
    header: str
    blocks: list[Block]
    examples: list[int]
    tryits: list[int]
    practice_items: list[PracticeItem]
    ans_blanks: list[Ans]
    tnotes: list[Note]
    ixl_rows: list[Ixl]
    quiztarget: tuple[int, str] | None
    topictarget: tuple[int, str, str] | None
    threereads_pointer: tuple[int, str] | None


@dataclass
class QuizItem:
    n: int
    line: int
    stem: str
    choices: dict[str, str]
    select_all: bool


@dataclass
class KeyItem:
    n: int
    line: int
    text: str
    bold_answer: str


@dataclass
class Quiz:
    path: str
    items: list[QuizItem]
    key_items: list[KeyItem]
    left_off: tuple[int, str] | None
    ixl_line: tuple[int, str] | None
    key_start_line: int | None


@dataclass
class ThreeReads:
    text: str
    line_count: int
    has_draft1: bool
    has_draft2: bool
    has_partner_feedback: bool
    has_test_rule: bool
    has_my_rule: bool
    tikz_count: int
    numbers: list = field(default_factory=list)


# ---------------------------------------------------------------- text basics


def read_tex(path) -> str:
    """Read a TeX file as utf-8, replacing bad bytes."""
    return Path(path).read_text(encoding="utf-8", errors="replace")


def line_of(text: str, offset: int) -> int:
    """Return the 1-based line number of a character offset."""
    return text.count("\n", 0, offset) + 1


def _comment_start(line: str) -> int | None:
    """Return the index of the first unescaped % in one line, or None."""
    i = 0
    while i < len(line):
        if line[i] == "\\":
            i += 2
            continue
        if line[i] == "%":
            return i
        i += 1
    return None


def _blank_comment(line: str) -> str:
    """Replace the comment part of one line with spaces."""
    cut = _comment_start(line)
    if cut is None:
        return line
    body = line.rstrip("\r\n")
    return line[:cut] + " " * (len(body) - cut) + line[len(body):]


def strip_comments(text: str) -> str:
    """Blank every %-comment with spaces so offsets and lines stay put."""
    lines = re.findall(r"[^\n]*\n|[^\n]+", text)
    return "".join(_blank_comment(line) for line in lines)


def header_comment(text: str) -> str:
    """Return the leading % comment block that comes before \\input or \\documentclass."""
    kept = []
    for line in text.split("\n"):
        if line.startswith("\\input") or line.startswith("\\documentclass"):
            break
        if line.startswith("%"):
            kept.append(re.sub(r"^%\s?", "", line.rstrip("\r")))
    return "\n".join(kept)


def read_group(text: str, pos: int):
    """Return (content, index after the brace) for the {..} that starts at pos, or None."""
    if pos >= len(text) or text[pos] != "{":
        return None
    depth = 0
    i = pos
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[pos + 1:i], i + 1
        i += 1
    return None


def _skip_space(text: str, pos: int) -> int:
    """Return the index of the next non-space character."""
    while pos < len(text) and text[pos] in " \t\r\n":
        pos += 1
    return pos


def _skip_optional(text: str, pos: int) -> int:
    """Skip a [...] argument if one starts at pos."""
    start = _skip_space(text, pos)
    if start >= len(text) or text[start] != "[":
        return pos
    close = text.find("]", start)
    if close < 0:
        return pos
    return close + 1


def _read_args(text: str, pos: int, nargs: int, optional: bool):
    """Read nargs balanced {..} arguments from pos, or return None."""
    if optional:
        pos = _skip_optional(text, pos)
    args = []
    for _ in range(nargs):
        group = read_group(text, _skip_space(text, pos))
        if group is None:
            return None
        args.append(group[0])
        pos = group[1]
    return args


def macro_args(text: str, name: str, nargs: int, optional: bool = False):
    """Return [(offset, [arg, ...])] for every \\name{..}{..} with balanced braces."""
    pattern = re.compile(r"\\" + re.escape(name) + r"(?![A-Za-z@])")
    found = []
    for match in pattern.finditer(text):
        args = _read_args(text, match.end(), nargs, optional)
        if args is not None:
            found.append((match.start(), args))
    return found


def _document_body(text: str) -> str:
    """Blank everything before \\begin{document} (macro definitions are not content)."""
    start = text.find("\\begin{document}")
    if start < 0:
        return text
    return re.sub(r"[^\n]", " ", text[:start]) + text[start:]


def _squash(text: str) -> str:
    """Collapse runs of whitespace and trim."""
    return re.sub(r"\s+", " ", text).strip()


# ---------------------------------------------------------------- blocks


def _block_kind(label: str):
    """Split a wspart label into (kind, number)."""
    match = re.fullmatch(r"\s*(Example|Try It)\s+(\d+)\s*", label)
    if match:
        return match.group(1), int(match.group(2))
    return label.strip(), None


def _find_blocks(text: str):
    """Return [(Block, start_offset, stop_offset)] for every \\wspart."""
    found = macro_args(text, "wspart", 2)
    end_doc = text.find("\\end{document}")
    if end_doc < 0:
        end_doc = len(text)
    spans = []
    for k, (start, (label, title)) in enumerate(found):
        stop = found[k + 1][0] if k + 1 < len(found) else end_doc
        kind, number = _block_kind(label)
        block = Block(kind, number, _squash(title), line_of(text, start),
                      line_of(text, stop), text[start:stop])
        spans.append((block, start, stop))
    return spans


# ---------------------------------------------------------------- practice items

ITEM_START = re.compile(r"\\textbf\{(\d+[a-z]?)\.\s*([^{}]*)\}")
CHOICE_MARK = re.compile(r"\\textbf\{([A-F])\.\}")
CHOICE_END = re.compile(
    r"&|\\\\|\\q?quad(?![A-Za-z])|\\par(?![A-Za-z])|\\vspace|\\end\{|\\begin\{|\\workbox|\\hfill")
STEM_END = re.compile(r"\\par(?![A-Za-z])|\\begin\{|\\textbf\{[A-F]\.\}")


def _clean_choice(text: str) -> str:
    """Remove checkboxes, dollar signs and TeX spacing from a choice."""
    text = text.replace("\\square", "").replace("$", "")
    text = re.sub(r"\\[ ,;!]", " ", text)
    return _squash(text)


def _choices_in(region: str) -> dict[str, str]:
    """Return {letter: text} for the \\textbf{A.} choices in a region."""
    marks = list(CHOICE_MARK.finditer(region))
    choices = {}
    for k, mark in enumerate(marks):
        stop = marks[k + 1].start() if k + 1 < len(marks) else len(region)
        end = CHOICE_END.search(region, mark.end(), stop)
        if end:
            stop = end.start()
        choices.setdefault(mark.group(1), _clean_choice(region[mark.end():stop]))
    return choices


def _stem_of(region: str) -> str:
    """Return the question text that comes before the choices."""
    end = STEM_END.search(region)
    return _squash(region[:end.start()] if end else region)


def _plain_answer(text: str) -> str:
    """Take text up to the first sentence end."""
    match = re.search(r"[.:;](?:\s|$)", text)
    return text[:match.start()] if match else text


def parse_answer(note: str):
    """Return (letters, answer_text) from a teacher note's 'Answer ...' phrase."""
    match = re.search(r"\bAnswers?\b\s*:?\s*", note)
    if not match:
        return [], ""
    content = _answer_content(note, match.end())
    content = re.sub(r"^\s*[a-z]\.\s*", "", content)
    letters = re.match(r"\s*([A-F](?:\s*(?:,\s*and|,|and|&)\s*[A-F])*)(?![A-Za-z])", content)
    if not letters:
        return [], content.strip()
    rest = content[letters.end():].lstrip(" ,")
    return re.findall(r"[A-F]", letters.group(1)), rest.strip()


def _answer_content(note: str, pos: int) -> str:
    """Return the bold group after 'Answer' or else the plain words."""
    if note.startswith("\\textbf", pos):
        group = read_group(note, pos + len("\\textbf"))
        if group:
            return group[0]
    return _plain_answer(note[pos:])


def _parallels_segment(note: str) -> str:
    """Return the 'parallels ...' phrase (to its closing parenthesis, else sentence end)."""
    start = note.find("parallel")
    if start < 0:
        return ""
    depth = 1
    for i in range(start, len(note)):
        if note[i] == "(":
            depth += 1
        elif note[i] == ")":
            depth -= 1
            if depth == 0:
                return note[start:i]
    return _plain_answer(note[start:])


def parse_parallels(note: str):
    """Return (district_numbers, quiz_numbers) named in the 'parallels' phrase."""
    segment = _parallels_segment(note)
    district = [int(n) for n in re.findall(r"\bQ(\d+)", segment)]
    quiz = []
    quiz_phrase = r"quiz items?\s+((?:\d+(?:\s*\([A-Z]\))?(?:\s*(?:,|and|&)\s*)?)+)"
    for group in re.findall(quiz_phrase, segment):
        quiz.extend(int(n) for n in re.findall(r"\d+", group))
    return district, quiz


def _build_item(text: str, match, start: int, stop: int) -> PracticeItem:
    """Build one PracticeItem from its region of the body text."""
    region = text[start:stop]
    notes = macro_args(region, "tnote", 1)
    note_offset, note_text = (notes[0][0], notes[0][1][0]) if notes else (None, None)
    before = region[:note_offset] if notes else region
    header_end = match.end() - match.start()
    letters, answer_text = parse_answer(note_text or "")
    district, quiz = parse_parallels(note_text or "")
    return PracticeItem(
        label=match.group(1),
        title=_squash(match.group(2)).rstrip("."),
        line=line_of(text, start),
        stem=_stem_of(before[header_end:]),
        choices=_choices_in(before[header_end:]),
        answer_letters=letters,
        answer_text=answer_text,
        tnote=note_text,
        tnote_line=line_of(text, start + note_offset) if notes else None,
        parallels_district=district,
        parallels_quiz=quiz,
        ans_values=[args[1] for _, args in _blank_macros(region)],
    )


def _blank_macros(text: str):
    """Return every \\ans and \\nans call as (offset, [width, content]), in order."""
    found = macro_args(text, "ans", 2) + macro_args(text, "nans", 2)
    return sorted(found, key=lambda pair: pair[0])


def _practice_items(text: str, spans):
    """Return (items, item_spans) for every Practice block."""
    items = []
    item_spans = []
    for block, start, stop in spans:
        if block.kind != "Practice":
            continue
        matches = list(ITEM_START.finditer(text, start, stop))
        for k, match in enumerate(matches):
            item_stop = matches[k + 1].start() if k + 1 < len(matches) else stop
            item = _build_item(text, match, match.start(), item_stop)
            items.append(item)
            item_spans.append((match.start(), item_stop, item.label))
    return items, item_spans


def _label_at(offset: int, spans, item_spans) -> str:
    """Name the block (or Practice item) that holds an offset."""
    for start, stop, label in item_spans:
        if start <= offset < stop:
            return f"Practice {label}"
    for block, start, stop in spans:
        if not start <= offset < stop:
            continue
        if block.number is not None:
            return f"{block.kind} {block.number}"
        return block.kind
    return ""


# ---------------------------------------------------------------- IXL and targets


def _ixl_cells(line: str, line_no: int):
    """Read one tabularx row (two skills per row) into Ixl records."""
    cells = re.split(r"(?<!\\)&", line.replace("\\\\", ""))
    rows = []
    for i, cell in enumerate(cells):
        match = re.fullmatch(r"\s*\\texttt\{([^}]*)\}\s*", cell)
        if not match:
            continue
        star_cell = cells[i + 1] if i + 1 < len(cells) else ""
        name = cells[i + 2].strip() if i + 2 < len(cells) else ""
        starred = "\\bigstar" in star_cell or "\\star" in star_cell
        rows.append(Ixl(match.group(1), starred, name, line_no))
    return rows


def _ixlrow_macros(text: str, first_line: int):
    """Read the old \\ixlrow{code}{skill}{feeds} macro."""
    rows = []
    for offset, (code, name, _feeds) in macro_args(text, "ixlrow", 3):
        word = re.match(r"\s*(\w+)", code)
        starred = "\\bigstar" in code or "\\star" in code
        rows.append(Ixl(word.group(1) if word else "", starred, _squash(name),
                        first_line + text.count("\n", 0, offset)))
    return rows


def _ixl_rows(text: str, spans):
    """Return every IXL skill row found in the IXL block (or the whole body)."""
    regions = [(b.line, text[s:e]) for b, s, e in spans if b.kind == "IXL"]
    if not regions:
        regions = [(1, text)]
    rows = []
    for first_line, region in regions:
        for i, line in enumerate(region.split("\n")):
            rows.extend(_ixl_cells(line, first_line + i))
        rows.extend(_ixlrow_macros(region, first_line))
    return rows


def _quiztarget(text: str):
    """Return (line, text) of the first \\quiztarget, or None."""
    found = macro_args(text, "quiztarget", 1)
    if not found:
        return None
    offset, args = found[0]
    return line_of(text, offset), args[0]


def _topictarget(text: str):
    """Return (line, topic, text) of the first \\topictarget, or None."""
    found = macro_args(text, "topictarget", 2)
    if not found:
        return None
    offset, args = found[0]
    return line_of(text, offset), args[0].strip(), args[1]


def _threereads_pointer(text: str):
    """Return (line, text) of the first line that mentions Three Reads, or None."""
    for i, line in enumerate(text.split("\n")):
        if "Three Reads" in line:
            return i + 1, line.strip()
    return None


# ---------------------------------------------------------------- parse_packet


def parse_packet(path) -> Packet:
    """Parse one fast packet into blocks, practice items, blanks, notes and IXL rows."""
    raw = read_tex(path)
    text = _document_body(strip_comments(raw))
    spans = _find_blocks(text)
    items, item_spans = _practice_items(text, spans)
    blocks = [block for block, _, _ in spans]
    return Packet(
        path=str(path),
        header=header_comment(raw),
        blocks=blocks,
        examples=[b.number for b in blocks if b.kind == "Example"],
        tryits=[b.number for b in blocks if b.kind == "Try It"],
        practice_items=items,
        ans_blanks=_ans_blanks(text, spans, item_spans),
        tnotes=_tnotes(text, spans, item_spans),
        ixl_rows=_ixl_rows(text, spans),
        quiztarget=_quiztarget(text),
        topictarget=_topictarget(text),
        threereads_pointer=_threereads_pointer(text),
    )


def _ans_blanks(text: str, spans, item_spans):
    """Return an Ans record for every \\ans and \\nans."""
    return [Ans(line_of(text, offset), args[0], args[1],
                _label_at(offset, spans, item_spans))
            for offset, args in _blank_macros(text)]


def _tnotes(text: str, spans, item_spans):
    """Return a Note record for every \\tnote."""
    return [Note(line_of(text, offset), args[0], _label_at(offset, spans, item_spans))
            for offset, args in macro_args(text, "tnote", 1)]


# ---------------------------------------------------------------- quizzes

QUIZ_ITEM = re.compile(r"\\textbf\{(\d+)\.\}")
QUIZ_STEM_END = re.compile(
    r"\n\s*\n|\\vspace|\\begin\{|\\choice|\\checkbox|\\end\{|\\item")
QUIZ_MARK = re.compile(r"\\choice\{([A-F])\}|\\checkbox\s*([A-F])\.")
QUIZ_CHOICE_END = re.compile(
    r"\\choice\{|\\checkbox|\\item|\\\\|\n\s*\n|\\end\{|\\q?quad(?![A-Za-z])|&|\\vspace")
# \item[\textbf{2.}] (most keys) or \item[2.] (3-7 and a few others)
KEY_ITEM = re.compile(r"\\item\[(?:\\textbf\{(\d+)\.\}|(\d+)\.)\]\s*")


def _quiz_choices(region: str) -> dict[str, str]:
    """Return {letter: text} from \\choice{A} and \\checkbox A. choices (first wins)."""
    marks = list(QUIZ_MARK.finditer(region))
    choices = {}
    for k, mark in enumerate(marks):
        stop = marks[k + 1].start() if k + 1 < len(marks) else len(region)
        end = QUIZ_CHOICE_END.search(region, mark.end(), stop)
        if end:
            stop = end.start()
        letter = mark.group(1) or mark.group(2)
        choices.setdefault(letter, _clean_choice(region[mark.end():stop]))
    return choices


def _quiz_stem(region: str) -> str:
    """Return the question text up to the first blank line or choice."""
    end = QUIZ_STEM_END.search(region)
    return _squash(region[:end.start()] if end else region)


def _quiz_items(text: str, key_offset: int) -> list[QuizItem]:
    """Return the question items that come before the answer key."""
    marks = list(QUIZ_ITEM.finditer(text, 0, key_offset))
    items = []
    for k, mark in enumerate(marks):
        stop = marks[k + 1].start() if k + 1 < len(marks) else key_offset
        region = text[mark.end():stop]
        scoring = region.find("\\textbf{Scoring")
        if scoring >= 0:
            region = region[:scoring]
        select_all = bool(re.search(r"select\s+all|\\checkbox", region, re.I))
        items.append(QuizItem(int(mark.group(1)), line_of(text, mark.start()),
                              _quiz_stem(region), _quiz_choices(region), select_all))
    return items


def _key_items(text: str, key_offset: int) -> list[KeyItem]:
    """Return the answer-key items (after the 'answer key' heading)."""
    marks = list(KEY_ITEM.finditer(text, key_offset))
    items = []
    for k, mark in enumerate(marks):
        stop = marks[k + 1].start() if k + 1 < len(marks) else len(text)
        body = text[mark.end():stop]
        end = body.find("\\end{enumerate}")
        if end >= 0:
            body = body[:end]
        number = mark.group(1) or mark.group(2)
        items.append(KeyItem(int(number), line_of(text, mark.start()),
                             _squash(body), _bold_start(body)))
    return items


def _bold_start(body: str) -> str:
    """Return the text of a leading \\textbf{...}, or an empty string."""
    if not body.startswith("\\textbf"):
        return ""
    group = read_group(body, len("\\textbf"))
    return _squash(group[0]) if group else ""


def _paragraph_with(text: str, phrase: str, start: int):
    """Return (line, paragraph) for the paragraph that holds phrase, or None."""
    pos = text.find(phrase, start)
    if pos < 0:
        return None
    first = text.rfind("\n", 0, pos) + 1
    blank = re.search(r"\n\s*\n|\\end\{document\}", text[pos:])
    last = pos + blank.start() if blank else len(text)
    return line_of(text, first), _squash(text[first:last])


def parse_quiz(path) -> Quiz:
    """Parse a short-form quiz: question items, answer-key items and the closing notes."""
    text = _document_body(strip_comments(read_tex(path)))
    heading = re.search(r"answer\s+key", text, re.I)
    key_offset = heading.start() if heading else len(text)
    return Quiz(
        path=str(path),
        items=_quiz_items(text, key_offset),
        key_items=_key_items(text, key_offset) if heading else [],
        left_off=_paragraph_with(text, "Items left off", key_offset),
        ixl_line=_paragraph_with(text, "IXL replacement", key_offset),
        key_start_line=line_of(text, key_offset) if heading else None,
    )


# ---------------------------------------------------------------- Three Reads


def parse_threereads(path) -> ThreeReads:
    """Summarize a Three Reads sheet: required boxes present, picture count, numbers."""
    raw = read_tex(path)
    text = _document_body(strip_comments(raw))
    lowered = text.lower()
    return ThreeReads(
        text=text,
        line_count=raw.count("\n") + 1,
        has_draft1="draft 1" in lowered,
        has_draft2="draft 2" in lowered,
        has_partner_feedback="partner feedback" in lowered,
        has_test_rule="test your rule" in lowered,
        has_my_rule="my rule" in lowered,
        tikz_count=text.count("\\begin{tikzpicture}"),
        numbers=_numbers_of(text),
    )


def _numbers_of(text: str) -> list:
    """List the numeric literals in a sheet (needs mathcheck beside this file)."""
    import mathcheck

    return mathcheck.numbers_in(text)


# Public name for callers that need the body text without macro definitions.
document_body = _document_body
