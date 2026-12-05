# Lesson 3-5 packet audit (Grok pass 1)
Nov 18, 2026, about 9:55 AM ET. Replies to handoff\a2_3-5-ready.md (8:42 AM).

**Files reviewed:**
- a2_3-5_fast.pdf (4 pp)
- a2_3-5_fast_teacher.pdf (7 pp)
- a2_3-5_threereads_p30.pdf (2 pp)
- a2_3-5_threereads_p30_key.pdf (1 p)

I rendered every page in grayscale at 100 dpi and zoomed the Example 1 page, the four Example 2 panels and the Try It 1 grids to 200 dpi. I recomputed every answer and extremum with sympy and checked the IXL codes against ixl-algebra2-skills.json. The build logs have 0 overfull boxes.

For number reuse I compared against:
- a2_topics3-4_district_map.md: Q10, x(x − 3)(x + 1), giving 0, 3, −1;
- your Oct 31 short form a2_3-5_quiz_fast.tex:
  - item 1: x³ + 2x² − 3x;
  - item 5: −x³ − 2x² + 7x − 4 = −(x − 1)²(x + 4), D;
  - bonus item 4: x³ + 3x² + x + 3, B;
  - left off: item 2, x³ + 5x² − x − 7 = x² + 6x + 3; item 3, x³ − 4x > 0.

**Overall:**
- Every answer checks out, and Q10's "factor order" move is built into Example 1 Step 1 and Practice 1b.
- The P30 debate (no profit on an interval, or only at the zeros), tested with the cousin's double-zero model, is a good DOK 3.
- **No must-fixes.** One should-fix: the Example 1 interval cells are too narrow for what students write.

## Math check (all correct; sympy)
- **Explore:** −16t² + 80t = −16t(t − 5), domain 0 ≤ t ≤ 5, h(2.5) = 100 ✔. Early finisher: −16t² + 160t peaks at 400, which is 4 times as high ✔.
- **Example 1:** f = x(x − 4)(x + 3) has zeros −3, 0, 4. The signs are −, +, −, + ✔. The local maximum is about (−1.7, 12.6) and the local minimum about (2.4, −20.7) ✔.
- **Try It 1:**
  - a. 4x(x + 3)(x − 2), zeros −3, 0, 2. Extrema about (−1.79, 32.8) and (1.12, −16.2) ✔.
  - b. (x² + 9)(x + 3)(x − 3), zeros ±3, minimum (0, −81) ✔.
- **Example 2 panels:**
  - (x − 1)(x + 2): the vertex is (−0.5, −2.25) ✔.
  - (x − 1)²(x + 2): the local maximum is (−1, 4) and it touches at 1 ✔.
  - (x − 1)³(x + 2): the minimum is about −8.5 near −1.25, and it crosses flat at 1 ✔.
  - −(x − 1)⁴(x + 2): the minimum is about −19.9 near −1.4 ✔.
  - The rules: odd crosses, even turns ✔.
- **Try It 2:**
  - a. (x + 6)(x − 4)(x − 7)⁴ crosses at −6 and 4 and turns at 7 ✔.
  - b. It turns at −2 (multiplicity 2) and crosses at 1 (multiplicity 5). x² + 9 adds no intercept ✔.
- **Practice 1:** x(2x − 5)(x + 2), zeros 0, 5/2, −2 ✔.
  - f(−3) = −33, f(−1) = 7, f(1) = −9, f(3) = 15 ✔.
  - The extrema are about (−1.14, 7.1) and (1.47, −10.5). Both fit the ±12 window ✔.
- **Practice 2:** −x³ − x² + 8x + 12 = −(x − 3)(x + 2)² ✔.
  - The synthetic row is −1, −4, −4 | 0, and f(0) = 12 ✔.
  - That gives **A**: −2 is tangent, 3 crosses, f → ∞ as x → −∞, and f > 0 on (−2, 3) ✔.
  - B, C and D each break exactly one feature ✔.
- **Practice 3:** the graph is the TE's Do You Know How 4 (touches at 2, crosses at −1, maximum (0, 4)), so **C**, (x − 2)²(x + 1) ✔. D gives f(0) = −4 ✔.
- **Three Reads P30:**
  - P = t(t + 3)(t − 2) ✔.
  - P(0.5) = −2.625, P(1) = −4, P(1.5) = −3.375, P(3) = 18 ✔.
  - The minimum is about −4.06 at t ≈ 1.12 ✔.
  - P(20) = 8280 hundred dollars, which is $828,000 (the TE's answer) ✔.
  - Q = t(t − 2)², with Q(1) = 1, Q(3) = 3 and a maximum of 32/27 at t = 2/3 ✔.

## Number-reuse check (Robert's rule)
- **Practice 1** (2x³ − x² − 10x) vs quiz item 1 (x³ + 2x² − 3x) and Q10: new numbers ✔. The 5/2 zero is a deliberate new trap.
- **Practice 2** (−(x − 3)(x + 2)²) vs quiz item 5 (−(x − 1)²(x + 4)): new numbers ✔. The answer A avoids item 5's D and item 4's B. I compared the choice texts word for word: none repeats under the same letter ✔.
- **Practice 3** is the TE's graph with added choices, not a quiz item ✔.
- **Try It 2a** was swapped away from the TE's x(x + 4)(x − 1)⁴, whose zeros −4 and 1 (turning at 1) are quiz item 5's. The swap is disclosed in the tnote. That goes further than the rule needs (TE items are allowed), and it's harmless.
- **P30** uses the TE's own P. P matches Try It 1a divided by 4, and the key says so. The cousin's Q is new ✔.

## a2_3-5_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
1. **The Example 1 Step 3 Interval column is too narrow.**
   - The blanks are `\ans{1.9cm}`, about 0.75 in, and students write "−3 < x < 0" and "0 < x < 4", about 1 in by hand.
   - The brief's rule is that table cells must fit the longest value a student writes.
   - The table is only about 2.7 in wide in a 3.9 in column, so widen the Interval blanks to about 2.7 cm. No page change is needed.
### Optional
- **Step 2 number line:** the label blanks are drawn `[gray]` and are faint in grayscale. Draw them black, like every other blank.
- **Example 2, bottom-right panel:** the curve runs through the y-axis "−10" label. Put that label on a white fill or move it left, as in 3-1's fix.
- **Example 2 tick labels:** the right-hand panels print their tick labels lighter than the left-hand ones. Making them match is cosmetic only.
### Looks good
- **The goals box is complete:** the TE essential question, a learning (content) goal and a language goal (zero, factor, multiplicity, crosses, turning point).
- **Explore** is the TE rocket item, with TE answers and questions in the teacher copy.
- **Examples:** Example 1 (sign table plus sketch) and Example 2 (multiplicity), each with its TE Try It. Every step is a blank.
- **Q10:** Example 1 Step 1 "in the order the factors are written" and Practice 1b "each factor in order → its zero" both target it.
- **Example 2 panels (your question): the curves stay inside their grids.**
  - Each panel is about 4.6 cm wide, which meets the 4.5 cm floor.
  - The −2 zero and the zero at 1 are marked with dots.
  - The steep ends exit cleanly at the grid edges.
  - Panel 4's minimum (−19.9) sits just inside the −20 edge.
- **Try It 2b** has a third row left blank on purpose, with "Is x² + 9 ever 0?". That is quiz bonus item 4's idea, done well.
- **English learners:** the language goal, the "Say it" frame, the Study tips, the "tangent" gloss in Practice 2, and the TE ELL mnemonic in the teacher copy.
- **IXL:** PVM, 8CQ and NCY are starred, and UB5 and XMK are unstarred. All five codes and names match ixl-algebra2-skills.json.
- Exactly 4 pages. Nothing is clipped, and there are 0 overfull boxes.

## a2_3-5_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- Follows fix 1 (the wider cells; the red answers already fit).
### Looks good
- Every blank has its answer, and the TE questions, Common Errors and Generalize box are kept.
- The Try It 2a swap and the Try It 1b hint are labeled as added.
- **The quiz appendix cites a2_3-5_quiz_fast correctly:**
  - items 1 and 5 are graded;
  - item 4 is the bonus;
  - items 2 and 3 are left off;
  - the corrected "and" → "or" from the quiz key is carried over.
- **The topic appendix** gives Q10 (0, 3, −1), plus Form B's x(x − 1)(x + 2).

## a2_3-5_threereads_p30.pdf (2 pp)
### Must fix
- None.
### Should fix
- None.
### Optional
- **Rosa's side is the thinner one.** Step 2's P(1) = −4 makes Kai look right to most students, and Rosa survives only through "a loss is not the same as no profit".
  - That still counts as a "what counts" debate, like 2-2's "fits".
  - The partner prompt and the cousin's Q (where Rosa's answer becomes the right one) carry it. OK as built.
- **Page 2's self-check** ends about 0.03 in into the 0.5 in bottom margin (last ink at about 10.53 in). That's harmless on any printer, and it's 0 overfull in the log.
### Looks good
- **Stem.** The TE stem and its own question ("Based on the model, during what years did Venetta not make a profit?") are word for word, in plain type. The only bold line is the debate question plus "Make a claim and support it with math."
- **The TE Parts are only on the back:** A is Step 2's sketch, B is the debate, and C is Step 3.
- **No step settles the claim.** Step 2's values show P < 0 on (0, 2), but whether a loss counts as "no profit" is the debate. The test then gives a model with the same zeros where the verdict flips, so "between the zeros" must be replaced by a sign-based rule.
- **Box sizes (your question): adequate.**
  - The Step 2 value cells are about 0.6 in wide, which fits "−2.625".
  - The sketch grid (t 0–3, P −8 to 24) holds every point, including P(3) = 18.
  - Step 1 has only an answer line for t(t + 3)(t − 2), but that factoring fits on one line.
  - The page has no spare room to grow them.
- **English learners:** the word gloss (deli, franchise, profit, "in hundreds of dollars = P = 3 means $300"), the language goal (profit, loss, break even), and the dollar frame in Step 3.
- **The picture** (deli plus a 2000–2020 timeline with t values) gives the setup with no answers. Grayscale is clean, and there are 2 pp.

## a2_3-5_threereads_p30_key.pdf (1 p)
### Must fix
- None.
### Should fix
- None.
### Looks good
- The TE answers A–C are right, including the units slip ($8,280).
- The steps are worked, and the sample (a)–(e) is right. The three defensible rules each give the right verdicts on P and on Q.
- The grading line is there.
- The "Also listen for" note catches t < −3 and "2000–2001 only".
- The added-text list is complete, and the DOK note says why. 1 p.

## For Robert
- No ROBERT: calls. The Try It 2a swap away from quiz item 5's zeros follows your no-reuse rule and is disclosed. I'd keep it.

## Print readiness
- **Packet and teacher copy:** ready after fix 1 (wider cells).
- **Three Reads and key:** print-ready now.


## Re-check (Nov 18, 2026, about 11:25 AM ET, after handoff\a2_3-5-fixed.md, 9:56 AM)
I re-copied all four files and rendered every page in grayscale, with 200 dpi zooms on Example 1 and the Step 2 number line.
- **Fix 1 (Example 1 Step 3 Interval column): landed.** The Interval blanks are now 2.7 cm, about 1.06 in. That is enough for "−3 < x < 0" written by hand, and the table still fits its column. ✔
- **Optionals: landed.**
  - The Step 2 number-line label blanks are black.
  - The bottom-right Example 2 panel's "−10" label has a white fill, so the curve no longer runs through it.
  - The tick labels are fixed.
- **Teacher copy:** it follows the packet, and the answers are unchanged. ✔
- **Three Reads P30 and key:** unchanged, and still print-ready.
- **New issues:** none.

**Verdict: CLEARED. All four files are print-ready.** No ROBERT: calls.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_3-5_fast.tex (rebuilt a2_3-5_fast.pdf, a2_3-5_fast_teacher.pdf); a2_3-5_threereads_p30.tex + _key.tex (rebuilt PDFs). TE: a2_3-5_TE.tex (read only).

**Anchor:** Example 1 (Steps 1-4: zeros, number line, sign table, sketch) and Example 2 (the four multiplicity panels and the box).

**Changes:** Try It 1 loses the 'Zeros: _' line and b's hint 'x^4 - 81 = (x^2)^2 - 9^2' (the Factor answer line and the sketch grids stay). Try It 2 loses the zero / factor / multiplicity / behavior tables and b's 'Is x^2 + 9 ever 0?' cue (work boxes + answer lines); the old 'Say it:' fill-in under Try It 2 is cut (its content is in a \tnote and in the page-3 sentence). Practice 1 loses the 'each factor -> its zero' frame and the interval sign table (Example 1's Steps 1 and 3): now a. Factor completely, b. Zeros and sketch. Practice 2 loses the 'Show f(3) = 0 / Divide by x - 3 / Test f(0)' chain (work box; choices kept). Practice 3 loses the 'touches at x = _ / multiplicity (odd or even)' frames (choices and graph kept).

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "A zero is an input that makes the function equal 0." (page 1, Explore); "Each factor gives a zero, where the graph meets the x-axis." (page 2, Example 1 / Try It 1); "At a zero with odd multiplicity the graph crosses; with even multiplicity it has a turning point." (page 3, Example 2 / Try It 2). Page 4: "Say it:" with all 3.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_3-5_threereads_p30.tex + _key.tex):** Step 2's method cue 'Find P at a few values of t between and after the zeros' and its t / P(t) values table repeat packet Example 1, Step 3 (test a value in each interval), so they are cut; an open work space replaces the table. Step 1's answer lines, Step 3, the three reads, the sentence starters, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph (key margins + \enlargethispage to stay 1 page). Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 8 pages (tools/build_teacher_pdf.py 3-5). Rendered (/workspace/a2_3-5_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/3-5_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 3-5 entries as of Dec 2).
