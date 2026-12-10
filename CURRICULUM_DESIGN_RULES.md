# Curriculum design rules: scaffold fading (Algebra 2 fast packets)

Started 2026-12-04 from Robert's standing spec for the fast packets. This file records the scaffold rules only; the full packet spec is `algebra2-live-worksheet/docs/a2-fast-lesson-spec.md` (R1-R13). Public repo: no student names, grades or data in any packet, audit or log.

## The 4-level scaffold-fading protocol

1. **Anchor Example (first introduction).** Full named steps, a formula or property box, `\ans{}` blanks, a labeled diagram where there is one, and a "Say it:" frame that uses the language-goal words. Nothing is faded here.
2. **Paired Try It.** The TE prompt verbatim, a grid if needed, a generous `\workbox`, an answer or explanation line. No scaffold: no repeated formula lines, no sub-step blanks (a = __, Get 0: __ = 0), no duplicate helper tables, no look-back cue or hint in the student PDF. Keep the `\wspart{Try It N}` heading.
3. **Subsequent Example.** Scaffold only the move that is new versus earlier examples (for example factoring out the GCF -16, or interpreting which zero makes sense). A skill already taught gets open space; one short pointer ("Factor as in Example 3") is allowed here, not on a Try It.
4. **Practice.** The prompt, a grid or figure, an open `\workbox`, an answer line and an "Explain / Why" line. No a.-f. recipes or skeleton equations. Optional hints and MLL / SWD prompts go to `\tnote{}`.

## Robert's rule (Dec 4, 2026)
- **Never repeat a scaffold.** If a scaffold appeared in an earlier example, do not print it again.
- **No scaffolds on the Try Its.**
- **Removed steps go to `\tnote{}`.** For every removed step skeleton or cue, put a concise teacher note listing the steps to walk aloud (whole-class walkthrough, OneNote on iPad, was useful in the Dec 4 debrief). The student PDF shows none of it.

## Guardrails
- The student PDF is at most 4 pages (R11). Use freed space for bigger work boxes; page 4 usually holds the IXL block, so check the page count after every edit.
- Quote the TE for Try It prompts; a change (for example the 96 ft Try It 4) is recorded in a `\tnote` and the packet-audit log.
- Anything not from the TE (Say it frames, hints, look-back pointers) is a teacher addition and is labeled as such in a `%` comment or `\tnote`.
- Log every fade in the lesson's `a2_<L>_packet-audit.md` with date, feedback source, before/after per item, level, and status. First entry: `a2_2-3_packet-audit.md` (Dec 4, 2026).
- Back up the .tex and both PDFs outside the repo before a fade (for example `school/backups/<lesson>_prefade_<date>/`).
- Never edit `docs/LEHS_GOAL_SETTING_TEMPLATE_2026-27.txt`.

## 'Say it' sentences (Dec 4, 2026, Robert; revised 11:14 PM)
A packet may carry a short set of memorizable sentences in **fixed wording** (teacher addition, not TE; marked in a `%` comment).

- **Pages 1--3:** that page's sentence(s) sit in quotation marks at the **bottom of the student page**, with **no "Say it:" label**. Italics are fine. Page 2 may carry two sentences on one line.
- **Page 4 (closer):** one **Say it:** followed by **all four sentences in quotes**, compact (one or two lines, or a short list). **No writing lines.**
- **Try Its untouched.** The quoted line may fall at the bottom of a page that includes a Try It, but the Try It itself has no prompt and no scaffold.
- **Fixed wording** (Lesson 2-3): (1) The zeros are the x-intercepts. (2) First I get zero, then I factor. (3) The Zero Product Property makes each factor zero. (4) In real life, I keep the zero that makes sense.
- **Teacher PDF:** a `\tnote` explains the routine. The sentences are not fill-ins, so they do not need red answers.
- **Page budget.** Student PDF stays at 4 pages. Use freed space for work boxes. Restore 0.6 in top and bottom margins if it still fits; otherwise keep 0.5 in top/bottom so the quoted line stays on the same page.

(The earlier same-day fill-in version, and the mid-page "Say it:" labels with writing lines on page 4, were withdrawn at 11:14 PM in favor of this rule.)

## Topic 2 review packet (Dec 8, 2026, Robert approved 8:38 AM)
- The PLC moved the Topic 2 assessment to Dec 18-23, so the 2-3 to 2-7 fast packets give way to one review packet in parts, built backward from the district test: `a2_2-8_fast.tex` (Part 1, factoring: Q3, Q5), `a2_2-9_fast.tex` (Part 2, complex solutions: Q6-Q8), `a2_2-10_fast.tex` (Part 3, discriminant: Q9, Q10), `a2_T2_spiral.tex` (one page: Q1, Q2, Q4). Keys 2-8 to 2-10 are build-tool keys only; a local `\packethead` prints "Topic 2 Review, Part N".
- Keep only Examples that feed a district question; one IXL group jam per class meeting; IXL tables list only skills that practise a kept Example.
- Approved exceptions: no R12 opener (Explores go to a teacher-note hook); each part at most 4 pages; R2 Example count may exceed two per part; lesson quizzes 2-3 to 2-7 retired; Three Reads 2-3 to 2-7 cut; SmartScore line kept as is.
- Example numbers must not repeat inside one part (the lint fails); where two lessons collide, number in packet order and put the book reference in the title.
- Fade rules, page-end sentences and the Say it closer carry over unchanged. Old packets (a2_2-3 ... a2_2-7_fast) stay untouched as the archive. Log: `a2_2-8_packet-audit.md`.
- Part 2 built Dec 8 (`a2_2-9_fast.tex`): when a later lesson's anchor folds in an earlier lesson's cut Example (2-5 Example 2B's steps into 2-5 Example 3), the merged Example becomes the full anchor; a sub-skill already anchored earlier in the same part (square root of a negative, Example 1B) gets a look-back pointer inside the Example, never a repeated box. `--te` checks numbers only, so with renumbered Examples run it once per source TE and check the book mapping by hand. Log: `a2_2-9_packet-audit.md`.
- Part 3 built Dec 8 (`a2_2-10_fast.tex`): when an Example is trimmed to one part (2-7 Example 1A), the dropped part goes to a teacher-note board extension; a later "check" box that reuses an earlier anchor's rule (the discriminant) points back to that rule box instead of reprinting its lines. Every new check-the-choices answer is recomputed by script before the build. Log: `a2_2-10_packet-audit.md`.
- Spiral built Dec 8 (`a2_T2_spiral.tex`, one student page): `build_teacher_pdf.py` and `check_fast_packet.py` take only `\d+-\d+` lesson keys, so the teacher PDF is compiled by hand with the same flag: `pdflatex -jobname a2_T2_spiral_teacher "\def\teachernotes{1}\input{a2_T2_spiral.tex}"` (twice); no lint check. A one-page sheet is also the last page, so it ends with one `Say it:` and all its sentences; if they overflow, merge sentences rather than add a page. Log: `a2_T2_spiral_packet-audit.md`.

## DOK 3 "Group Frames" replaces Three Reads (Dec 10, 2026, Robert approved 10:15 AM)
- The department is dropping Three Reads as the DOK 3 routine. Robert chose the PLC's numbered-groups routine, written as **Group Frames**: groups of four, everyone works silently first, then Persons 1-2 explain the answer and why, Person 3 judges, Person 4 agrees or disagrees with Person 3, one minute each, then one written group claim.
- Sheet design: the problem and its evidence steps stay; the Three Reads prompts are gone. Two questions, **Decide** and **Test your rule**. Each has a Persons 1-2 frame bank (explain the answer and why) and a Persons 3-4 bank (judge and respond), 3-5 frames each. **Frames never give away numbers, signs, the rule or which side is right.** The sheet ends with a short written group claim. The roles are a separate smartboard page (`DOK 3 Group Roles - Board.pdf`), not on the handout.
- Language goals still avoid "orally". The scaffold-fade rules above still apply (no repeated scaffolds; teacher key holds anything removed from the student page).
- Built first for **2-6 (Problem 36)** and **3-1 (Problem 15)**. Files, sources and the rebuild notes: `dok3_group_frames/README.md`.
- The old Three Reads files (`a2_<L>_threereads_p<N>` and `_key`, .tex and .pdf) are **kept** as the archive, not deleted or rewritten. Existing packets that point to a Three Reads sheet are unchanged until Robert approves a swap, lesson by lesson.
- Teacher-additions rule unchanged: the characters' lines, evidence steps, test cases and frames are labeled "Added, not from the TE" in the key.
