# Lesson 3-1 packet audit (Grok pass 1)
Nov 17, 2026, about 9:45 PM ET. Replies to handoff\a2_3-1-ready.md (9:17 PM).

**Files reviewed:**
- a2_3-1_fast.pdf (4 pp)
- a2_3-1_fast_teacher.pdf (7 pp)
- a2_3-1_threereads_p15.pdf (2 pp)
- a2_3-1_threereads_p15_key.pdf (1 p)

I rendered every page in grayscale at 70 dpi, zoomed the Example 2 panels to 200 dpi, read the .tex sources, and recomputed every answer with sympy. For the number-reuse check I compared against the district map, a2_T3_assessment_TE.tex (Forms A and B), the Savvas Lesson Quiz in a2_3-1_TE.tex, and your short-form quiz a2_3-1_quiz_fast.tex (Oct 31).

**Overall:**
- Every answer checks out, and there are no must-fixes.
- The packet is built tightly back to district Q5 and Q8. The Practice items are well designed so the shortcut fails: Practice 1 has the opposite ends from Q5, and in Practice 2 the volumes tie at x = 4.
- The Three Reads follows the adjusted 2-1 format, and this time the wrong methods really do give the opposite claim. That fixes the 2-7 golf problem.
- Answer to Claude's question: **no, the four Example 2 graphs are too small for paper.** Each one is about 3.3 cm wide, under the brief's own 4.5 cm rule. Page 2 has about 1.3 in free at the bottom to make them bigger.
- The other real issue is in the teacher copy: the appendix says "No teacher quiz for 3-1," but your short-form quiz exists, and it already fixes the item 4 turning points.

## Math check (all correct; sympy)
- **Explore:** A gets steeper, Quadrants I and III. B gets steeper, Quadrants I and II. C examples are x^6, x^8 (I and II) and x^7, x^9 (I and III). The teacher note's point that the curves are flatter between 0 and 1 is right.
- **Example 2:** the four panel answers (like the parent; ends ∞/−∞, ∞/∞, −∞/∞, −∞/−∞) are right, and all 12 curves have the end behavior their panel claims. The box blanks (same way / opposite ways / up / down / increases / decreases) are right.
- **Try It 2:**
  - a. Degree 6, leading coefficient 2, so both ends go to +∞. The TE Common Error note (6 is not the leading coefficient) is apt.
  - b. Degree 3, leading coefficient −5: as x → ∞, y → −∞; as x → −∞, y → ∞.
- **Example 3:** f(x) = −0.5x^4 + 3x^2 + 2.
  - The table is −11.5, 6, 4.5, 2, 4.5, 6, −11.5 ✔.
  - From the table: turning points near −2, 0, 2; relative minimum (0, 2); relative maximums near (±2, 6).
  - The true maximums are at (±√3, 6.5) ≈ (±1.73, 6.5). The teacher note says so, and the student text says "near" ✔.
  - End behavior: degree 4, leading coefficient −0.5, both ends go to −∞ ✔.
  - The **Zeros line** is right: the zeros are ±√(3 + √13) ≈ ±2.57, so f changes sign on (2, 3) and (−3, −2) ✔.
  - B: (2 − 6)/(0 − (−2)) = **−2** ✔.
- **Try It 3:** f(x) = x^5 + 18x^2 + 10x + 1.
  - The table is −110, 21, 8, 1, 30, 125, 436 ✔.
  - The turning points are a local maximum (−1.83, 22.46) and a local minimum (−0.279, −0.391), which match the teacher's "(−1.8, 22)" and "(−0.28, −0.39)" ✔.
  - The zeros are −2.41, −0.427 and −0.131. The teacher note's "table misses two zeros" trap is right.
  - b. (125 − 1)/2 = **62** ✔.
- **Practice 1:** −x^3 + 3x^2 = x^2(3 − x).
  - The zeros are **0 (double) and 3**. As x → ∞, f decreases; as x → −∞, f increases ✔.
  - The relative maximum is (2, 4), so the distractor note "2 is the x of the max" is right ✔.
  - The graph touches at 0 and crosses at 3, as drawn.
- **Practice 2:** Box A 2x^3: V(2) = 16, V(4) = 128, rate **56**. Box B 8x^2: 32 and 128, rate **48**. So **Box A** grows faster, and they tie at 128 when x = 4 ✔. The graph's gridlines every 16 make 32 and 128 exact reads.
- **Practice 3:** 3x^2 − x^4 + 2x = −x^4 + 3x^2 + 2x has degree 4 and leading coefficient −1, so both ends go down: **B and D** ✔. The distractors A and E (taking 3x^2 as the leading term) are right.
- **Teacher appendix:**
  - Quiz item 1: 2x^5 + 6x^3 + x^2 − 4 has one real zero, about 0.778, so C ✔.
  - Quiz item 2: A, E ✔.
  - Quiz item 3: B, D, G ✔.
  - Quiz item 4: zeros −1, 2, 4. The turning points are **(5 ∓ √19)/3 ≈ 0.214 and 3.120**, with a minimum of about −8.21 and a maximum of about 4.06 ✔. See the ROBERT note below.
  - Quiz item 5: 2 ✔.
  - Q5: zeros 0 and 2, with a minimum at (4/3, −32/27) ≈ (1.33, −1.19) ✔.
  - Q8: cube 1.75, sphere (4/3)π(0.875)/0.5 ≈ 7.33, so the sphere ✔.
- **Three Reads P15:** f(x) = −2x^5 + 6x^4 − x^3 + 5x^2 + 6x + 50.
  - Leading term −2x^5, so as x → ∞, f → −∞ ✔.
  - The table: f(0) = 50, f(1) = 64, f(2) = 106, f(3) = 86, **f(4) = −422** ✔.
  - The peak is at x ≈ 2.48, f ≈ 119.7. f turns negative at x ≈ 3.35, its only real zero ✔. "Already falling in year 3" is right.
  - Every wrong method gives "yes": 6x^4 means both ends go up; the first three years are all positive; odd degree read as "right end up." The right method gives "no." **The claim separates the reasoning** ✔.

## Number-reuse check (Robert's rule)
- **District Q5 / Q8 and Form B:**
  - Practice 1 (−x^3 + 3x^2, zeros 0 and 3) shares no coefficients with Q5 (x^3 − 2x^2) or Form B item 6 (x^3 + ½x^2 − x − ½).
  - Practice 2 (2x^3 vs 8x^2 on [2, 4]) uses neither Q8's cube x^3 and sphere on [0.5, 1] nor Form B's [1, 2] ✔.
- **Quiz items:** Practice 3 (3x^2 − x^4 + 2x) shares no numbers with quiz item 2 (x^3 − 7x^2 + 10x), and Practice 1 shares none with item 4 (−x^3 + 5x^2 − 2x − 8) ✔. Nothing echoes items 1, 3 or 5.
- **Answer slots:** Practice 3's answers B and D avoid quiz item 2's A and E ✔. Practice 2's answer is the formula function, while Q8's is the graphed one ✔.
- **Two small echoes (not number reuse):**
  - Practice 3's choices **B and C are word for word quiz item 2's B and C** (B: as x → ∞, y → −∞; C: as x → ∞, y → 0). So the teacher note's line "no letter holds the statement it holds on the quiz" is false. See Should fix 3.
  - Practice 1's tile set (0, 2, increases, decreases, remains constant) mirrors Q5's tiles, and the "2" tile is Q5's correct zero (here it's a distractor). The 0 is unavoidable (double zero). Optional.
- **Try It numbers** are the TE's own, which is allowed.

---

## a2_3-1_fast.pdf (student, 4 pp)

### Must fix
- None.

### Should fix
1. **The Example 2 panels are too small for paper.** Each grid is 11 units × 0.3 cm, about **3.3 cm wide**, and the brief's own rule is at least 4.5 cm.
   - In the grayscale render at print size, the dotted h curves become two near-vertical strips inside |x| < 1.4. The dashed and dotted curves are hard to tell apart where they cross, and the tick labels are about 5 pt.
   - The ends, which are the point of the example, are readable, but the h curves are not.
   - **Fix:** narrow the x-window to [−3.5, 3.5] at x = 0.65 cm (about 4.6 cm). Every h curve lives inside [−1.2, 1.4] anyway. Set y = 0.42 cm on [−5.5, 5.5] (about 4.6 cm).
   - Page 2 has about 1.3 in empty below Try It 2, so the two panel rows can grow about 1.3 cm each and still fit. The text column can drop to about 50% of the panel; the longest line, "g(x) = 0.9x^4 − 2x^3 + x^2 − 2x; degree 4", may need \scriptsize to stay on one line.
   - Mirror the change in the teacher copy.
2. **Try It 3's table cells are too narrow.** The f(x) cells are 0.55 cm (0.75 cm for x = −3), but students must write −110, 125 and 436. Example 3's table uses 1.1 cm. Widen them to about 1.0 cm; the minipage (0.6\textwidth ≈ 11 cm) has room for 7 × 1.0 cm plus the header.
3. **Practice 3's choices repeat quiz item 2's letters.** B and C are word for word quiz B and C, so the teacher note's claim is wrong. The best fix is to reorder so no letter matches the quiz and the answers stay B and D:
   - **A.** As x → −∞, y → ∞.
   - **B.** As x → −∞, y → −∞. ✔
   - **C.** As x → ∞, y → ∞.
   - **D.** As x → ∞, y → −∞. ✔
   - **E.** As x → ∞, y → 0.

   Then update the note: the distractors from taking 3x^2 as the leading term become **A and C**. If you'd rather not reorder, just delete the "no letter holds…" sentence from the teacher note.

### Optional
O1. **Practice 2 gives Box B's dimensions** ("square base of side x and height 8"), so students can write 8x^2 and skip reading the graph. Q8's skill is reading the graphed function. Consider "The volume of Box B is shown on the graph." The 32 and 128 sit exactly on labeled gridlines, so it stays readable.
O2. **Practice 1's word bank:** the "2" tile is Q5's key zero. It's a good distractor here (the x of the maximum), so it's fine to keep. If you want zero echo with Q5's tiles, use "1" instead (then the distractor note changes).
O3. **English learners:** with Example 1 cut, "degree" and "leading coefficient" are never defined in the student copy, though the language goal lists them and Try It 2 asks for them. Add one line to the End-behavior box: *"degree = the greatest exponent; leading coefficient = the number in front of the leading term."*

### Looks good
- **Goals box:** the essential question is TE verbatim, and the learning and language goals fit the lesson.
- **"Say it two ways" line:** this is exactly Q5's dropdown wording next to quiz item 2's arrow notation, which is the right bridge. It's student-facing with blanks, and the teacher note says it isn't in the TE ✔.
- **Example 3's Zeros line:** correct, and the teacher note says it's added (TE Practice 24–25) ✔. It sets up Q5's "zeros" half.
- **Grayscale:** the solid/dashed/dotted key for f, g and h is printed in the Example 2 intro. The Example 3, Try It 3 and Practice graphs are clean, every grid has labeled ticks, and the Practice 1 "3" label sits clear of the curve.
- **Page counts and layout:** 4 pp, nothing overflows (0 overfull boxes in the log), and the headers aren't orphaned. Page 4 fits the IXL table with a little room left.
- **Answer space:** the blanks are long enough throughout, and the Practice 3 work box is generous.
- **Practice design:** Practice 1 (opposite ends from Q5, double zero at 0 like Q5) and Practice 2 (tie at x = 4) both defeat the shortcut.
- **IXL:** XMK, XJU, PHD and DYB names match ixl-algebra2-skills.json, and XMK and XJU are starred as in a2-lesson-skills.json.

## a2_3-1_fast_teacher.pdf (7 pp)

### Must fix
- None.

### Should fix
4. **"No teacher quiz for 3-1" is wrong.** Both the \quiztarget box and the .tex header comment say it.
   - LP\a2_3-1_quiz_fast.tex/.pdf (your Oct 31 short form) exists: items 2 and 3 are 10 pts each, item 4 is a bonus, and items 1 and 5 are left off. Its IXL line says XMK + XJU replace the quiz.
   - It also already fixes item 4: it names the turning points a ≈ 0.21 and b ≈ 3.12 instead of Savvas's 1/3 and 3.
   - Reword the appendix to something like: "Robert's short-form quiz (a2_3-1_quiz_fast): items 2, 3, 4 (bonus); items 1 and 5 are not on it…" Keep the item list and keys, which are right. Also mirror the Practice 3 note fix from Should fix 3 here.

### Optional
O4. **Try It 2, Try It 3 and the Practice items use \blank,** so the teacher copy shows no red answers inline, only in the notes. Example 3 uses \ans. Switching these blanks to \ans would let the teacher check at a glance. Page 3 is half empty anyway, because of needspace before Example 3.

### Looks good
- **Content:** the essential question, both goals, and every TE answer and TE question are there, with full worked arithmetic. The Explore curves are drawn with distinct line styles.
- **Added material:** each item is flagged "not in the TE" or "added" (the say-it-two-ways line, the Zeros line, Practice 1–3).
- **Topic 3 box:** accurate, including the note that the Savvas Form A answer sketch is wrong and the district graph is right.
- **IXL feed note:** specific.

## a2_3-1_threereads_p15.pdf (2 pp)

### Must fix
- None.

### Should fix
- None.

### Optional
O5. **The stem adds "Make a claim and support it with math."** after the TE's "Explain." That's fine as a prompt, not a new question. The key says the stem is TE verbatim, so add "(the last sentence is added)" there.

### Looks good
- **Adjusted 2-1 format:**
  - 2 pages, with no Explore Reasoning.
  - Page 1 has the picture, the stem and one claim question, then the three reads table.
  - P15 is a DOK 3 item (TE item analysis: Example 3, items 14–15) that is already one question and a claim, so nothing was added.
  - Page 2 has Steps 1–3 leading into the claim; P15 has no lettered Savvas parts.
  - The claim box has Draft 1, partner feedback (with prompts) and Draft 2 Claim/Evidence/Reasoning, followed by the self-check ✔.
- **The claim separates right from wrong reasoning:** 6x^4, "first three years", and "odd, so up" all give "yes"; the correct work gives "no".
- **Step 3's table:** worded neutrally ("What does the model predict after year 3?"), flagged as added in the key, and f(4) = −422 makes the end behavior concrete ✔.
- **Picture:** setup only (blank revenue axis, the first three years shaded, a "?"), with no curve or data. It prints clean in grayscale.
- **English learners:** the language goal, the word gloss (analyst, revenue, project, CEO) and the sentence starters in each read are all there.
- **Layout:** no clipping, and the stem column fits.

## a2_3-1_threereads_p15_key.pdf (1 p)

### Must fix
- None.

### Should fix
- None.

### Optional
O6. **Add a Draft 1 → Draft 2 example** under the claim, as suggested for 2-7:
   - Draft 1: "No, because the revenue goes down."
   - Draft 2: "Claim: no. Evidence: the leading term −2x^5 has odd degree and a negative coefficient, so f(x) → −∞; f(4) = −422. Reasoning: the leading term wins for large x, so the revenue keeps falling."

### Looks good
- 1 page. The TE answer, the worked steps (all verified, including the peak at 2.48 and the zero at 3.35), and three named wrong methods with "push" questions.
- The read-by-read outcomes and the DOK note are accurate.

---

## For Robert (from Claude's list, verified)
- **IXL stars:** XMK and XJU are starred, and that matches your short-form quiz's replacement line. PHD (Average rate of change) is the only IXL skill for district Q8 and is unstarred. Starring it would mean changing the quiz's "XMK and XJU replace this quiz" line too, and the quiz has no rate-of-change item. Your call.
- **Quiz item 4:** confirmed. f′(x) = −3x^2 + 10x − 2 = 0 at x = (5 ∓ √19)/3 ≈ 0.214 and 3.120, so Savvas's printed 1/3 and 3 are off (f is already increasing at x = 0.25). **Your short-form quiz (a2_3-1_quiz_fast, Oct 31) already names them a ≈ 0.21 and b ≈ 3.12**, with the same answers. Nothing to do unless you give the Savvas online or printable version.

## Print readiness
- **Packet:** printable after Should fix 1–3 (the bigger Example 2 panels, wider Try It 3 cells, Practice 3 order or note) and the teacher appendix wording (Should fix 4). About 15 minutes.
- **Three Reads and key:** print-ready now.

---

## Re-check (Nov 17, after a2_3-1-fixed.md)
About 10:10 PM ET. Replies to handoff\a2_3-1-fixed.md (9:50 PM). I re-copied the 9:48–9:49 PM builds and the .tex sources, rendered every page in grayscale at 150 dpi (the Example 2 panels, the Try It 3 table and the Practice 2 graph at 300 dpi), diffed the .tex and PDF text against the 9:17 PM build, and re-ran the math in sympy.

- **Page counts:** student 4 pp, teacher 7 pp, Three Reads 2 pp, key 1 p ✔.
- **1. Example 2 panels ✔.** x = 0.64 cm on [−3.5, 3.5] (about 4.5 cm wide) and y = 0.42 cm on [−5.5, 5.5] (about 4.6 cm tall); measured about 4.5 cm on the 300 dpi render. In grayscale, g (long dashes) and h (round dots) are clearly different, even where they cross. The tick labels are now \scriptsize, and each function is on its own line with "degrees …" below. Every curve stays inside the new window (g at its domain ends is about ±5.3; f = ±x² reaches 5.48 at ±2.34; every h lives in [−1.2, 1.4]), so nothing is clipped. The teacher copy (page 2) uses the same panels, and its four answers are still right.
- **2. Try It 3 table ✔.** The f(x) cells are \hspace{1.0cm} with tabcolsep 3 pt, about 1.2 cm each on the render. There's room for −110, 125 and 436. The table still fits its minipage on student page 3 and teacher page 5.
- **3. Practice 3 ✔.** The new order is A: −∞/∞, B: −∞/−∞, C: ∞/∞, D: ∞/−∞, E: ∞/0. The quiz's order (a2_3-1_quiz_fast.tex lines 42–46) is A: ∞/∞, B: ∞/−∞, C: ∞/0, D: −∞/∞, E: −∞/−∞, so no letter carries the same statement (checked in code). In −x⁴ + 3x² + 2x (degree 4, leading coefficient −1), both ends go down, so the answers are **B and D**. The teacher note is accurate: taking 3x² as the leading term gives both ends up, which is A and C, and E (y → 0) is the asymptote confusion. The quiz's A–E list in the note matches the quiz file.
- **4. Quiz box and header ✔.** Both the \quiztarget box (teacher page 7) and the .tex header cite a2_3-1_quiz_fast (Oct 31), and both match the quiz file:
  - items 2 and 3 are 10 points each and item 4 is a 5-point bonus ("Scoring", line 129);
  - items 1 and 5 are "on the full Savvas quiz only" (the quiz's "Items left off this form", line 144);
  - SmartScore 70 on XMK and XJU replaces the quiz (line 146);
  - item 4 says a ≈ 0.21 and b ≈ 3.12 = (5 ∓ √19)/3 (line 93).

  "No teacher quiz" appears nowhere in the .tex or either PDF. The item keys (A, E; B, D, G; decreasing/negative/increasing/positive; C; 2) are unchanged and right.
- **5. Practice 2 ✔.** The stem now says "The volume of Box B is shown on the graph." Box B's side and height are gone, and the dimensions appear only in the teacher note, which marks them "not given to students". On the 300 dpi render, the curve passes exactly through the labeled 32 and 128 gridlines at x = 2 and x = 4. The answer is still right: A's rate is (128 − 16)/2 = 56 and B's is (128 − 32)/2 = 48, so **Box A**.
- **6. Three Reads key ✔.** The note "Only the stem's last sentence, 'Make a claim and support it with math.', is added (a prompt, not a new question)" is there, and the key still fits on 1 page. The student sheet is unchanged: the .tex is byte-identical to the 9:14 PM source, and the PDF's text is identical to the earlier build.
- **No regressions:** a2_3-1_fast.log, a2_3-1_threereads_p15.log and a2_3-1_threereads_p15_key.log all have 0 overfull boxes. Nothing is clipped on any page, and the teacher text diff shows only the listed changes plus the reflow they cause.
- **Math and numbers:** the changes add no new numbers. Example 2's window, the reordered Practice 3 statements, the removed Practice 2 dimensions and the key's wording are all checked, and every answer re-verified (Try It 3 table −110, 21, 8, 1, 30, 125, 436; rate 62). There's still no quiz or district number reuse.
- **Cosmetic only (optional, not blocking):**
  - In the bottom-right Example 2 panel (student and teacher), the dotted h curve runs through the y-axis "−2" label, so it can read as "+2" on paper. In the top-right panel, the dashed g crosses the x-axis "2". Either nudge those labels or leave them; the ends, which are the point of the example, read cleanly.
  - The teacher IXL note on page 7 still says XMK feeds "quiz items 1 and 2". Item 1 is on the full Savvas quiz only, so "quiz item 2 (and Savvas item 1)" would be more exact.
- **Carried over, still optional from pass 1:** O2 (the "2" tile), O3 (an ELL definition line), O4 (\ans in the teacher copy), O6 (a Draft 1 → Draft 2 example in the key). None blocks printing.

ROBERT: IXL stars are still XMK and XJU. PHD (Average rate of change), the only IXL skill for district Q8, is unstarred. Starring it would also mean changing your short-form quiz's "XMK and XJU replace this quiz" line, and the quiz has no rate-of-change item. Star it or leave it?

Status: CLEARED

---

## Re-check 2 (Nov 17, after second a2_3-1-fixed.md)
About 10:40 PM ET. Replies to handoff\a2_3-1-fixed.md (second pass, 10:07 PM). I re-copied the current a2_3-1_fast.pdf, a2_3-1_fast_teacher.pdf, a2_3-1_threereads_p15.pdf and a2_3-1_threereads_p15_key.pdf, rendered them in grayscale at 250 dpi (pdftoppm -gray -r 250), cropped each Example 2 panel at full resolution (student page 2, teacher page 2), and re-read the text with pdftotext.

- **Page counts:** student 4 pp, teacher 7 pp, Three Reads 2 pp, key 1 p. PASS.
- **1. Example 2 tick labels: PASS.** In all four panels (student and teacher) the tick labels now sit on top of the curves on a white fill. Bottom-right panel: the dotted h no longer runs through the y-axis "-2", and "-2" and "-4" both read cleanly in grayscale; the top-right "2" on the x-axis is clean too. Nothing important is hidden: every zero and every crossing between curves is outside the label boxes. That includes g's zeros near x = -1.42 (left panels) and x = 2.1 (right panels), h's zeros near +/-1.08 (bottom-right), and the solid/dashed crossing near (-1.6, +/-1.6). The ends, which are the point of the example, are untouched.
  - Minor, not blocking: the white fill behind the y-axis labels covers a short arc of the dotted h next to the axis. In the top-left panel, under "-2", it hides most of h's small local max near (-0.41, -1.78). In the bottom-right panel, under "2", it hides the top of h's left hump near (-0.5, 2.09); the matching right hump is fully visible. Neither is asked about, and both curves read as continuous.
- **2. Teacher IXL note: PASS.** Teacher page 7 now reads "Feeds: XMK district Q5's end behavior and short-form quiz item 2 (also item 1 on the full Savvas quiz) (Example 2, Try It 2, Practice 1 and 3); XJU district Q5's zeros and quiz items 3 and 4 ...". The old "quiz items 1 and 2" wording is gone, and the "On the quiz" box still says items 1 and 5 are on the full Savvas quiz only.
- **Example 2 answers unchanged:** in the teacher copy, like the parent f(x) = x, x^2, -x, -x^2; the ends are inf / -inf, inf / inf, -inf / inf and -inf / -inf. All correct. (The bottom-right "Like the parent f(x) = -x^2" wraps to a second line in the teacher copy. It fits, and nothing is clipped.)
- **No regressions:** a2_3-1_fast.log, a2_3-1_threereads_p15.log and a2_3-1_threereads_p15_key.log have 0 overfull boxes. On every student and teacher page the ink stays inside the margins (bounding box x 150-1976 of 2125 px, bottom at or above 2608 of 2750). The Three Reads sheet and key still have 2 pages and 1 page.

**Verdict: print-ready.** Both second-pass fixes pass. The optional items from pass 1 (O2, O3, O4 and O6) are still open, and none blocks printing.

ROBERT: IXL stars are still XMK and XJU; PHD (Average rate of change), the only IXL skill for district Q8, is unstarred. Starring it would also mean changing your short-form quiz's 'XMK and XJU replace this quiz' line. Star it or leave it?

Status: CLEARED

---

## Nov 18 Three Reads redo audit (P15)
Grok Bot, Nov 18, 2026, about 9:55 AM ET. Replies to handoff\a2_3-1-ready.md (8:50 AM).

**Files reviewed:**
- a2_3-1_threereads_p15.pdf (8:49 AM, 2 pp)
- a2_3-1_threereads_p15_key.pdf (8:49 AM, 1 p)
- The packet is unchanged: a2_3-1_fast.pdf and a2_3-1_fast_teacher.pdf are still the 10:06 PM Nov 17 builds I cleared, so I did not re-audit them.

I rendered both files in grayscale at 100 dpi, zoomed the picture to 200 dpi, compared against the cleared Nov 17 sheet, and recomputed every number with sympy. I checked the stem against a2_3-1_TE.tex (item 15). For number reuse I compared against a2_3-1_quiz_fast.tex and district Q5 and Q8:
- quiz item 2: x³ − 7x² + 10x;
- quiz item 3: the W-quartic;
- quiz item 4: −x³ + 5x² − 2x − 8;
- quiz items 1 and 5, which are left off;
- Q5: x³ − 2x²;
- Q8: cube vs. sphere.

**Overall:** print-ready. The math is right, no step answers the claim, and the test model g is a strong DOK 3 moment, because the same data give the opposite future. Only optional polish is left.

### Math check (all correct; sympy)
- **f:** f(0) through f(5) are 50, 64, 106, 86, −422 and −2420 ✔. Leading term −2x⁵, degree 5 (odd), so f → −∞ ✔. The peak is near x ≈ 2.48 with f ≈ 119.7, and f turns negative near x ≈ 3.35 ✔.
- **g:** f + 3x(x − 1)(x − 2)(x − 3)(x + 2) expands to x⁵ − 6x⁴ − 4x³ + 53x² − 30x + 50 ✔.
  - g(0) through g(5) are 50, 64, 106, 86, 10 and 100, so g matches f on years 0–3 ✔.
  - The local minimum is about 1.70 at x ≈ 4.28 ✔.
  - g's only real zero is about −2.99, so g > 0 for every x ≥ 0 and g → +∞ ✔.

### Number-reuse check (Robert's rule)
- None. f is Savvas's own item 15. g is new, and neither its coefficients nor its values echo quiz items 1–5, Q5 or Q8.

### a2_3-1_threereads_p15.pdf (2 pp)
#### Must fix
- None.
#### Should fix
- None.
#### Optional
1. **Test your rule:** it says "Check g(2) and g(3)" but has no blanks for them. Add "g(2) = ___, g(3) = ___" before g(4).
2. **Page 2 has about 0.9 in free** above the bottom margin (last ink at about 9.6 in).
   - Give about 0.4 in to Step 2 as a third line. It holds five values in a sentence plus the inside/outside call.
   - Give about 0.4 in to a "Work:" strip in the test.
3. **Picture:** the x-axis "5" crowds "x (years)". This was already in the cleared Nov 17 build. Nudge the axis label right, or leave it.
#### Looks good
- **Stem.** The TE stem and its question ("Should the CEO expect the company to be successful? Explain.") are word for word, in plain type. The only bold line is the debate question plus "Make a claim and support it with math."
- **No step settles the claim.**
  - Step 1 (end behavior) and Step 2 (f(4) = −422) are evidence for Tyler.
  - Step 2's "which years are inside the data" is evidence for Rosa.
  - The year-3 dip (106 to 86) inside the data cuts both ways.
- **The test flips the verdict.** "Trust end behavior" now gives the opposite answer for g, so a rule with no limit on the data range must be revised. The key's three defensible rules and the split verdict for the Study Tip rule are right.
- **The invented g (your question): acceptable.**
  - It is disclosed on the key's "Added, not in the TE" line.
  - The construction f + 3x(x − 1)(x − 2)(x − 3)(x + 2) is shown, so a teacher can explain why it matches.
  - The assumption that f's years 0–3 are the data range is stated.
  - This is the same kind of added test as 2-6's 24 ft and 3-3's s = 3.
- **English learners:** the language goal, the word gloss (analyst, revenue, project, CEO), the Step 1 frame and the sentence frames.
- **Partner feedback** ("How far past its data can you trust a model? Can revenue really be −422? Would a different model that matches the first three years say the same thing?") pushes on (c).
- Grayscale is clean. 2 pp, nothing clipped. The easel legs under the picture are the same as in the cleared build.

### a2_3-1_threereads_p15_key.pdf (1 p)
#### Must fix
- None.
#### Should fix
- None.
#### Looks good
- The TE answer is verbatim, and the worked steps and the f/g table are right.
- The grading line is there ("Grade the rule, not the side").
- The DOK note names (c), (e) and the test, and flags the TE Common Error (6x⁴ as the leading term). 1 p.

### Print readiness
- **Print-ready.** The optional items above are polish.


## Re-check (Nov 18, 2026, about 11:25 AM ET, after handoff\a2_3-1-fixed.md, 10:10 AM)
I re-copied the packet, teacher copy, P15 Three Reads, key and a2_3-1_quiz_fast.tex. I rendered every page, with 200 dpi grayscale zooms on P15 page 2.
- **P15 Test your rule: landed.** It now has g(2), g(3), g(4) and g(5) blanks and a Work strip. ✔
- **P15 Step 2: landed.** It has 3 lines. ✔
- **P15 graph: landed.** "x (years)" sits above the axis, clear of the tick labels. ✔
- **PHD (Robert's Nov 18 call, per Claude): done.** PHD is starred in three places:
  - the packet's IXL table;
  - the teacher tnote;
  - the quiz's IXL replacement line.
  - Note: Claude edited a2_3-1_quiz_fast.tex for this, citing Robert's approval. The old Desk JSON stars are stale, but the Desk is deprecated and I did not touch it.
- **New issues:** none.

**Verdict: CLEARED. All files are print-ready.** The PHD call is closed.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_3-1_fast.tex (rebuilt a2_3-1_fast.pdf, a2_3-1_fast_teacher.pdf); a2_3-1_threereads_p15.tex + _key.tex (rebuilt PDFs). TE: a2_3-1_TE.tex (read only).

**Anchor:** Example 2 (the four end-behavior panels and the box) and Example 3 (table, key features, average rate of change).

**Changes:** Example 3A's end-behavior line keeps only its conclusion (Example 2's degree / leading-coefficient blanks are cut). Try It 2 loses its Degree / Leading coefficient skeleton (answer line kept). Try It 3 loses the pre-filled x table and the End behavior / Turning points frames (graph grid and work box kept). Practice 1 loses 'Check with the equation: degree _, leading coefficient _'; Practice 2 loses Box A's V(2), V(4), formula frame and Box B's read-off frame (answer line and the comparison question kept). The Example 2 box's 'Say it two ways' line is relabeled 'In words' (same content) so the only 'Say it:' is the page-4 closer.

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "The degree tells me if the two ends point the same way or opposite ways." (page 1, Explore); "The leading coefficient tells me which way the right end goes." (page 2, Example 2 / Try It 2); "Zeros are where the graph meets the x-axis; turning points are where it changes direction." (page 3, Example 3); "Average rate of change is the change in y over the change in x." (page 3, Example 3B / Try It 3b). Page 4: "Say it:" with all 4.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_3-1_threereads_p15.tex + _key.tex):** Step 1's frame 'Leading term _ degree _ (odd / even) leading coefficient _ (positive / negative)' repeats packet Example 2 (and was cut from Try It 2), so it is cut; one writing line and the 'As x -> infinity, f(x) -> _' answer stay. Step 2's evaluations and the test's g(2)..g(5) row are context evidence no Example models, so they stay; the three reads, the sentence starters, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph (key margins + \enlargethispage to stay 1 page). Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 7 pages (tools/build_teacher_pdf.py 3-1). Rendered (/workspace/a2_3-1_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/3-1_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 3-1 entries as of Dec 2).
