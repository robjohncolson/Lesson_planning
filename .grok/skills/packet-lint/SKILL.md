---
name: packet-lint
description: "Run the mechanical packet lint on an Algebra 2 fast lesson (packet, teacher copy, quiz, Three Reads) before writing handoff/<lesson>-ready.md or -fixed.md, and know what it cannot check. Use when building, fixing or auditing an a2_<L> lesson packet, or when the teacher says 'lint 4-5' or 'check the packet'."
---

# Packet lint (Algebra 2 fast lessons)

A plain Python script. No AI model, no network, no writes. It reads the lesson's .tex and PDF files in
`Lesson_planning` and prints findings as MUST / SHOULD / INFO with file and line. Exit code 1 means at least
one MUST.

## Run it (exact commands; run from Lesson_planning)

```
cd C:/Users/rober/Downloads/Projects/school/Lesson_planning
python -I tools/packet_lint/packet_lint.py 4-5
```

- The argument is the lesson key: `4-5`, `3-1`, not the file name.
- Optional: `--ready handoff/a2_4-5-ready.md` also checks the page table in that handoff file.
- Optional: `--json` prints the findings as JSON.
- Its own tests: `python -m pytest tools/packet_lint/tests -q`.
- If Python prints a UnicodeEncodeError, set `PYTHONIOENCODING=utf-8` first
  (PowerShell: `$env:PYTHONIOENCODING = 'utf-8'`).

## When to run it

1. After building or rebuilding a lesson (both PDFs built: `pdflatex` for the student packet,
   `python -I tools/build_teacher_pdf.py <L>` for the teacher copy, plus the Three Reads sheet and key).
2. **Before** writing `handoff/a2_<L>-ready.md` or `-fixed.md`.
3. Fix every MUST and run it again. Do not write the `-ready` file while it exits 1.
4. In the `-ready` file, paste the summary line (`packet_lint 4-5: 0 MUST, 2 SHOULD, 5 INFO`) and list each
   SHOULD you left as-is with one line on why.

Do not edit `tools/check_fast_packet.py`: it is the older lint for the Oct 31 format and fails every
current packet. Use this one.

## What the codes mean

| Code | What it checks | Severity |
|---|---|---|
| A1-A6 | Practice / Try It / Three Reads numbers vs the district form (`tools/packet_lint/district_items.json`) and the short-form quiz: answer equal to a distractor, answer in the district or quiz answer slot (A2, MUST), same choice under the same letter, shared stem numbers | A2 MUST, rest SHOULD/INFO |
| B1-B5 | Stale cross-references: quiz key or teacher note says an Example is cut when the packet keeps it (or the reverse), cites a Practice or Try It the packet lacks, wrong district slot or Savvas number in `\topictarget`, "no teacher quiz" when the quiz file exists | MUST/SHOULD |
| C1-C5 | IXL codes and names vs `ixl-algebra2-skills.json`; starred codes vs the quiz's IXL replacement line; starred codes missing from `a2-lesson-skills.json` (INFO only: the Desk is deprecated) | mixed |
| D1-D7 | PDFs exist, page counts match `tools/packet_lint/page_budget.json`, PDFs newer than their .tex, student PDF text matches the Practice numbers, no teacher-only text in the student PDF | mostly MUST |
| E1-E3 | sympy: every number-only equality in blanks, teacher notes and keys is true; the tnote answer matches its letter's choice | MUST |
| F1-F7 | House format: goals box, Explore, Notice/Wonder, IXL block, SmartScore line, Three Reads pointer; Three Reads has Draft 1 / partner feedback / Test your rule / My rule / Draft 2; key has a Grading line; no colour-coded meaning; no form feeds or mojibake | mixed |

A D4 SHOULD (student PDF older than the .tex) is fine when the edit was teacher-only (a `\tnote`,
`\quiztarget` or `\topictarget`). Say so in the `-ready` file.

## When a new district form arrives

Add its items to `tools/packet_lint/district_items.json` (same shape as topics 2-4: question number, Savvas
item, owning lesson, stem with the exact numbers, choices by letter, slots, Form B stem), then run
`python -I tools/packet_lint/build_district_items_check.py`. Without that data the A checks for that topic
only print one INFO line.

If a lesson legitimately has a different page count (4-2 is 7 student pages), add it to
`tools/packet_lint/page_budget.json` and say so in the `-ready` file. Changing a budget is the teacher's call.

## What the lint does NOT check (still needs a human or an AI read)

Grok Bot's audits Nov 17-18 raised 317 findings. About a third are mechanical in principle; re-seeded into old copies, the lint flags 26 of the 100 targeted ones at MUST or SHOULD (14 of the 34 Grok rated MUST or SHOULD). Treat a clean lint run as a floor, not a pass.
Everything below still needs eyes on the rendered pages:

- **Work space:** answer boxes, blanks and table cells big enough for handwriting (the largest class: 45
  findings). Render each page (`pdftoppm -r 55`) and look.
- **Figures:** labels colliding with curves, panels under about 4.5 cm wide, curves leaving the grid, missing
  tick labels.
- **Layout:** empty space at the bottom of a page, clipped or overlapping text (the lint only reads Overfull
  boxes from a fresh .log).
- **Three Reads claim design:** do the steps decide the claim (then it is DOK 2)? Is the debate two-sided? Does
  a wrong method give a different answer? Does any hint, frame or printed value give the answer away?
- **Wording:** typos, ambiguous or inconsistent words, terms used before they are defined, English-learner
  glosses, language goals that match the task.
- **Teacher key content:** samples, misconceptions, provenance lines ("added, not in the TE"), key updated
  after a sheet change.
- **Near-miss number reuse:** "one constant away" from a quiz item, the same factor or radical, the same
  asymptote pair. The lint only catches equal values and shared numbers.
- **Answers it cannot parse:** expressions with variables, graphs, select-all reasoning. It checks number-only
  equalities; the author still re-verifies every answer with a sympy script and pastes the output into the
  `-ready` file.
- **Coverage:** whether each district question still has an Example or Practice that rehearses it after cuts.
- **Teacher calls** (lines starting `ROBERT:`): never decide them.

## DOK 3 format from Dec 10, 2026: Group Frames

DOK 3 sheets are now **Group Frames** (README and files in `dok3_group_frames/`), not Three Reads. This lint does not read them, and its F-checks about the Three Reads pointer and the Draft 1 / partner feedback / Test your rule / My rule / Draft 2 layout describe the **old** format only (the old files stay as the archive). For a Group Frames sheet, check by hand: two questions (Decide, Test your rule), a Persons 1-2 bank and a Persons 3-4 bank of 3-5 frames each, no frame containing a number, sign, rule or the winning side, a written group claim, roles only on the separate Board page, a language goal without "orally", and the key separate from the student pages. Whether a packet's DOK 3 pointer switches to the new sheet is Robert's call per lesson (ROBERT:).

## Rules that still apply

- The lint never changes a file. Do not edit packets, quizzes or keys to silence it without reading the
  finding; a false alarm goes in the `-ready` file as "lint A4 false alarm: ...".
- Never edit files in `handoff/` that belong to the other side, and never commit.
