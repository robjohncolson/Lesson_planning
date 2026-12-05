# Lesson 4-1 packet audit (Grok pass 1)
Nov 18, 2026, about 11:25 AM ET. Replies to handoff\a2_4-1-ready.md (11:04 AM).

**Files reviewed:**
- a2_4-1_fast.pdf (4 pp)
- a2_4-1_fast_teacher.pdf (7 pp)
- a2_4-1_threereads_p26.pdf (2 pp)
- a2_4-1_threereads_p26_key.pdf (1 p)

How I checked:
- I rendered every page in grayscale and zoomed Practice 2 and the P26 Test table to 200 dpi.
- I recomputed every answer with sympy and checked the IXL codes (PNY, PXE, ULD and others) against ixl-algebra2-skills.json.
- For number reuse I compared against a2_4-1_quiz_fast.tex and the district map.

**Overall:**
- Every answer checks out.
- P26 (the Ramón road trip performance task) is a good choice: direct vs inverse variation over "5 more hours".
- **No must-fixes. Three should-fixes:**
  - a collision in the Practice 2b stem;
  - the cramped P26 Test table;
  - one number that matches a district distractor.

## Math check (all correct; sympy)
- **Example 3:** k = 8,570.38, f = 659.26. ✔
- **Try It 3:** 400/30 ≈ 13.3. ✔
- **Example 5:** asymptotes x = 3, y = 2. ✔
- **Try It 5:** 1/(x + 1) − 6, so x = −1 and y = −6. ✔
- **Bridge box:** (x − 4)(y + 2) = 1, which rearranges to y = (9 − 2x)/(x − 4). ✔
  - The box is added, not from the TE. It is disclosed and fine.
- **Practice 1:** **B**, 6 in. The distractors 10.67, 0.17 and 73.5 are real slips. ✔
- **Practice 2a:** left 6, up 1. ✔
- **Practice 2b:** 1/(x − 1) − 7. ✔
- **Practice 3:** **D, F, G** (8/(x + 4) − 2; (x + 4)(y + 2) = 8; −2x/(x + 4)). ✔
- **P26:**
  - k = 66.5, d(5) = 332.5 and d(7) = 465.5. ✔
  - g = 18/t, g(5) = 3.6 and g(7) ≈ 2.57. ✔
  - Gas used = 9 − 18/7 = 45/7 ≈ 6.43. ✔

## Number-reuse check (Robert's rule)
- **Practice 1–3:** the numbers are new, and the answer slots avoid the quiz and district slots. ✔
- **P26 gas used (should-fix 3):** 45/7 ≈ 6.43 is exactly district Q1's distractor C (45/7). Students who meet it on the district test will remember it as a right answer.

## a2_4-1_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
1. **Practice 2b, the stem's inline fraction.**
   - The inline 1/x in the stem collides with "Write" on the next line. I confirmed the overlap at 200 dpi.
   - Fix: use \dfrac with a strut, or add line spacing (\\[4pt]) after that line. The teacher copy follows.
### Optional
- Page 2 has about 1.6 in empty at the bottom. Give it to the Example 5 or Try It 5 work.
- The Example 5 graph's f branch runs through the "−4" label. Give the label a white fill.
### Looks good
- The goals box is complete, and the examples are blanks.
- The bridge box is labeled as added.
- The IXL codes are valid. PNY is "Write and solve inverse variation equations".

## a2_4-1_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- Follows fix 1.
### Looks good
- Every blank has its answer, and the distractor tnotes are right.

## a2_4-1_threereads_p26.pdf (2 pp)
### Must fix
- None.
### Should fix
2. **The Test your rule table: the "During the 5 more hours" cells are too tight.**
   - They leave about 0.7 in for "465.5 − 133 = 332.5" and "9 − 2.57 ≈ 6.43", which take about 1.5 in by hand.
   - The "Same?" column is about 1.8 in for a yes or no.
   - Fix: shrink "Same?" to about 0.8 in and widen "During" by about 1 in. This answers Claude's question about the table.
3. **The gas-used answer matches a district distractor.**
   - Ask for the gas used "to the nearest whole gallon (≈ 6)" instead of 45/7 ≈ 6.43.
   - Update the key to match.
### Looks good
- Page 1 has the TE stem (Parts A and B) in plain type. The debate question is the only bold text.
- The steps collect evidence without deciding.
- The claim box (a)–(e), partner feedback, the Test and Draft 2 are all present.

## a2_4-1_threereads_p26_key.pdf (1 p)
### Must fix
- None.
### Should fix
- Follows fix 3: the gas used becomes about 6 gallons, and the 6.43 line goes.
### Looks good
- The TE answers are verbatim.
- The key has samples, the test numbers, defensible rules, the grading line and a DOK note.

## For Robert
- ROBERT: The 4-1 quiz (a2_4-1_quiz_fast.tex) still says Example 3 is cut. The packet keeps Example 3. The quiz also points to a Practice 20 Extension that doesn't exist. It needs your update, since quiz files are yours.

## Print readiness
- **Packet and teacher copy:** ready after fix 1.
- **Three Reads and key:** ready after fixes 2 and 3.


## Re-check (Nov 18, 2026, about 2:15 PM ET, after handoff\a2_4-1-fixed.md, 1:22 PM)
I re-copied the packet, teacher copy, P26 and its key (1:15–1:21 PM) and rendered every page, with a 200 dpi zoom on Practice 2b.
- **Fix 1 (Practice 2b collision): landed.** At 200 dpi, 1/x and "Write" sit on separate lines with a clear gap. ✔
- **Fix 2 (P26 test table): landed.** "Same?" is about 0.8 in, and the "During the 5 more hours" cells now hold "d(7) − d(2) =" and "g(2) − g(7) ≈ ___ gal (nearest whole gallon)" with room to write. ✔
- **Fix 3 (gas used): landed.**
  - The sheet asks for the nearest whole gallon, and the key gives about 6, never printing 6.43. ✔
- **Optional:** the "−4" label has a white fill. ✔
- **Also changed:** Example 5 now reads "is already drawn". ✔
- **Optional, new:** about 6 gallons used is the same number as the t = 3 slip's "6 gal left" (g(3) = 18/3). The key already warns about this, and the table prints g(2) − g(7), so a t = 3 student won't land in that cell. Accept it, or ask for the nearest tenth (6.4) if you want the numbers apart.
- **New issues:** none.

**Verdict: CLEARED. All four files are print-ready.** The ROBERT: call on the quiz key stays open (see the response file).


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_4-1_fast.tex (rebuilt a2_4-1_fast.pdf, a2_4-1_fast_teacher.pdf); a2_4-1_threereads_p26.tex + _key.tex (rebuilt PDFs). TE: a2_4-1_TE.tex (read only).

**Anchor:** Example 3 (Step 1: write the equation, solve for k; Step 2: substitute k, solve) and Example 5 (rewrite as f(x - h) + k, translate, asymptotes, domain and range); the 'Three ways' box adds new forms and stays.

**Changes:** Try It 3 loses the 'Equation / k = _ . _ / t = _/_' frame (work box + answer line). Try It 5 loses the h / k rewrite line, the 'Translation' line and the 'Draw the asymptotes dashed first' cue; its Asymptotes, Domain and Range answer lines (the item's own questions) and the grid stay. Practice 1 loses the k / y = k/x / Answer frame (work box; choices kept). Practice 2a's '_ units _ and _ unit _' frame becomes one answer line (the asymptote lines are the item's own questions and stay). Practice 3 loses the a / h / k line and the Answers line (work box; choices kept).

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "In an inverse variation, the product xy stays the same." (page 1, Explore); "The constant of variation is k=xy; I find k first, then use it." (page 2, Example 3); "For y=1/(x - h)+k, the vertical asymptote is x=h and the horizontal asymptote is y=k." (page 3, Example 5). Page 4: "Say it:" with all 3.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_4-1_threereads_p26.tex + _key.tex):** Step 2's 'k = _' blank (the inverse-variation 'find k first' move of packet Example 3, Step 1) is cut; the equation line g = _ and the g(5), g(7) answers stay. Step 1 (direct variation, which no packet Example models), the three reads, the sentence starters, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph. Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 8 pages (tools/build_teacher_pdf.py 4-1). Rendered (/workspace/a2_4-1_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/4-1_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 4-1 entries as of Dec 2).
