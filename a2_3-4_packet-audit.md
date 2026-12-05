# Lesson 3-4 packet audit (Grok pass 1)
Nov 18, 2026, about 9:55 AM ET. Replies to handoff\a2_3-4-ready.md (8:42 AM).

**Files reviewed:**
- a2_3-4_fast.pdf (4 pp)
- a2_3-4_fast_teacher.pdf (7 pp)
- a2_3-4_threereads_p38.pdf (2 pp)
- a2_3-4_threereads_p38_key.pdf (1 p)

I rendered every page in grayscale at 100 dpi, and zoomed the Explore tiles, Practice 2 and the P38 work page to 150–200 dpi. I recomputed every division with sympy and checked the IXL codes against ixl-algebra2-skills.json. The build logs have 0 overfull boxes.

For number reuse I compared against:
- a2_topics3-4_district_map.md: Q1, the remainder of 2x⁴ + x³ − 8x − 1 ÷ (x − 2), 23 (B); Q9, 2x⁴ − 3x³ + 2x² − 8x − 1 ÷ (x − 1);
- your Oct 31 short form a2_3-4_quiz_fast.tex:
  - item 2: Morgan, x⁴ + x³ − 6x² − 4x + 8 ÷ (x − 2), B;
  - item 5: 2x³ + 5x² + 5x + 6, A and E;
  - bonus item 3: 2x³ − x² + 4x + 5 ÷ (x + 2), −23;
  - left off: item 1, x³ + x² − 2x + 14 ÷ (x + 3); item 4, x⁴ − 5x² − 6x − 10 ÷ (x − 3), choices −46 / 8 / 44 / 224, B.

**Overall:**
- Every answer checks out. The packet is tight and well scaffolded for Q1 and Q9 (the missing-term 0, "multiply on the diagonal; add down", the Remainder Theorem box with the "why" blanks).
- The P38 debate works: x + 1 divides x^n − 1 only for even n, and the x^n + 1 test flips the "n even" rule toward the Factor Theorem.
- **No must-fixes.** Two should-fixes:
  - the Practice 2 remainder blank is hard to see;
  - the P38 x¹⁰ − 1 answer line is too short.

## Math check (all correct; sympy)
- **Explore:** 3x² + 7x + 4 = (x + 2)(3x + 1) + 2 ✔. 2x² + 7x + 6 = (x + 2)(2x + 3) ✔. Early finisher: 3x² + 14x + 18 = (x + 3)(3x + 5) + 3 ✔. The tile picture holds 3x² + 7x + 2 plus 2 loose 1-tiles ✔.
- **Example 2:** 2x³ − 7x² − 4 ÷ (x − 3) gives 2x² − x − 3 − 13/(x − 3). The bottom row is 2, −1, −3 | −13 ✔.
- **Try It 2:** 3x³ − 5x + 10 ÷ (x − 1) gives 3x² + 3x − 2 + 8/(x − 1) ✔.
- **Theorem box "why":** P(a) = Q(a)(a − a) + r = Q(a)(0) + r = r ✔.
- **Example 5:**
  - A: P(6) = 0, so P = (x³ − 2x² + 4x + 1)(x − 6) ✔.
  - B: P(−3) = −243 + 135 + 81 + 3 + 3 = −21, so x + 3 is not a factor ✔. The bottom row is 1, −3, 4, −3, 8 | −21 ✔.
  - Habits of Mind: the remainder is 1 ✔.
- **Try It 5:** a. remainder 0, (x − 4)(x² − 6x + 4) ✔. b. remainder 5, not a factor ✔.
- **Practice 1:** P(−1) = 2 − 3 + 6 + 1 = 6, so **C** ✔. The distractors check out:
  - B: a = +1 gives 0 ✔;
  - D: dropping the 0 gives 2, 1, −7 | 8 ✔;
  - A: −6 is the sign slip ✔.
- **Practice 2:** 3x⁴ − 7x³ − 13x − 19 ÷ (x − 3) gives 3x³ + 2x² + 6x + 5 − 4/(x − 3). The bottom row is 3, 2, 6, 5 | −4 ✔. The teacher-note slips are right: dropping the 0 gives 3x² + 2x − 7 − 40/(x − 3); a = −3 gives remainder 452 ✔.
- **Practice 3:** 3x³ + 10x² − 3x + 20 = (x + 4)(3x² − 2x + 5), so **C and F** ✔. The a = +4 slip gives 3, 22, 85 | 360 ✔. 3x² − 2x + 5 has discriminant −56, so it doesn't factor further ✔.
- **Appendix:** Q1 is 23 (B; the bottom row is 2, 5, 10, 12 | 23) ✔. Q9 is 2x³ − x² + x − 7 − 8/(x − 1) ✔. Quiz items 2, 3 and 5 match the quiz key ✔.
- **Three Reads P38:**
  - The TE quotients x³ + x² + x + 1 through x⁵ + … + 1 are right, and x¹⁰ − 1 gives x⁹ + … + 1 ✔.
  - Dividing by x + 1: x² − 1 leaves remainder 0, and x³ − 1 leaves −2 ✔.
  - (d): x⁸ − 1 gives (−1)⁸ − 1 = 0, and x⁹ − 1 gives −2 ✔.
  - Test: x² + 1 → 2, x³ + 1 → 0, x⁵ + 1 → 0 ✔.
  - The key's wrong methods are right: a = +1 always gives 0, and dropping the 0s gives 1, −1, which at a = −1 gives −2 ✔.

## Number-reuse check (Robert's rule)
- **Practice 1** (2x⁴ + 3x³ − 6x + 1 ÷ (x + 1)) vs Q1 (2x⁴ + x³ − 8x − 1 ÷ (x − 2)): it has the same missing-x² structure on purpose, but new numbers and a new divisor.
  - The answer 6 is in slot C. That avoids Q1's B and quiz items 2 and 4's B.
  - D = 8 equals quiz item 4's answer, but item 4 has it at B, so no choice repeats under the same letter ✔.
- **Practice 2** (3x⁴ − 7x³ − 13x − 19 ÷ (x − 3)) vs Q9 and quiz item 2: new dividend ✔. The divisor x − 3 also appears in TE Example 2 and quiz item 4, but no dividend, coefficient row or answer repeats.
- **Practice 3** (3x³ + 10x² − 3x + 20, x + 4) vs quiz item 5 (2x³ + 5x² + 5x + 6, x + 2): new numbers ✔. The answers C and F avoid item 5's A and E. "not a factor" moves from F to D, and no choice text repeats under the same letter ✔.
- **P38** uses only the TE's x^n − 1 and x^n + 1 ✔.

## a2_3-4_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
1. **Practice 2, the remainder blank.**
   - `\dfrac{\ans{0.9cm}{$-4$}}{x-3}` puts the blank's rule right on the fraction bar. In print it reads as a double bar over x − 3, with almost no room above it, so students won't see where the remainder goes.
   - Fix: give the numerator real height, e.g. `\dfrac{\rule{0pt}{14pt}\ans{0.9cm}{$-4$}}{x-3}`, or use a boxed blank, so the remainder has a visible spot. The teacher copy follows.
### Optional
- **Free space:** page 2 has about 1.0 in free above the bottom margin and page 3 about 0.8 in.
  - The Try It 2 frame (about 0.75 in tall, 4 columns) and the Try It 5 frames (about 0.75 in, 5–6 columns) could take some of it.
  - Example 2's "Steps 2 and 3" frame is about 0.9 in. That's fine.
### Looks good
- **The goals box is complete:** the TE essential question ("How can you divide polynomials?"), a learning (content) goal and a language goal (dividend, divisor, quotient, remainder, factor).
- **Explore:** the TE text is verbatim. The tile picture is correct, and the dark/light/white key reads in grayscale.
- **Examples:** two kept Examples (2 and 5) with their TE Try Its, and every step is a blank.
- **Q1 and Q9 are well targeted:**
  - Q1's missing-term trap is drilled in Try It 2, in Example 5B ("Is a term missing?") and in Practice 1.
  - Example 5's Method 1 = Method 2 line sets up the Remainder Theorem.
- **English learners:** the language goal, the "Coefficients:" and "x + 3 = x − ( )" frames, "multiply by a on the diagonal; add down", and the TE ELL question in the teacher copy.
- **IXL:** D6D, CHC and VXE are starred, and 8GN and NCY are unstarred. All five codes and names match ixl-algebra2-skills.json.
- Exactly 4 pages. Nothing is clipped, and there are 0 overfull boxes.

## a2_3-4_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- Follows fix 1 (the Practice 2 fraction).
### Looks good
- Every blank has its answer, and the TE questions, Common Errors and errata are kept: the TE's "+ 2/(x + 2)" remainder, the dropped exponent on −7x², and Q(x)(a − a).
- **Added scaffolds are labeled:** the "Coefficients" line, the diagonal cue, "Is a term missing?", and the Method 2 blanks.
- **The quiz appendix cites a2_3-4_quiz_fast (Oct 31) correctly:**
  - items 2 and 5 are graded;
  - item 3 is the bonus;
  - items 1 and 4 are left off, with keys;
  - the IXL replacement (D6D, CHC, VXE) is listed.
- **The topic appendix** gives Q1 (23, B) and Q9 with their bottom rows.

## a2_3-4_threereads_p38.pdf (2 pp)
### Must fix
- None.
### Should fix
2. **Step 2, the x¹⁰ − 1 answer line is too short.**
   - The line is about 2.4 in, and the TE Part C answer x⁹ + x⁸ + x⁷ + x⁶ + x⁵ + x⁴ + x³ + x² + x + 1 takes about 4 in by hand.
   - Either run the x¹⁰ − 1 line the full width under both columns, or print "(you may write x⁹ + x⁸ + ⋯ + x + 1)" and accept that form in the key.
   - Page 2 has only about 0.1 in free, so the second option is cheaper.
### Optional
- **Test your rule:** Jae's "Then x + 1 is never a factor of x^n + 1" reads as if it follows from something. Drop "Then".
- **Step 1 cells** are about 0.6 in tall, and Step 3's work space is about 0.45 in. Both are tight, but every entry is a 1, 0 or −1, and Step 3 offers the Remainder Theorem route. They're OK as built.
### Looks good
- **Stem.**
  - The TE's first sentence ("The table shows some quotients of the polynomial x^n − 1 divided by the linear factor x − 1.") and the table are word for word, in plain type.
  - The TE item has no single question (Parts A–C), so one added claim question is right.
  - The only bold line is "Who do you agree with, and when would the other person be right? Make a claim and support it with math."
  - Parts A–C appear only as Steps 1–2 on the back.
- **No step settles the claim.** Step 3 gives one case to each side (x² − 1 → 0, x³ − 1 → −2). The question becomes "for which n", which is the 3-3 "enough cases vs. all cases" pattern.
- **(d) makes students apply their rule** to x⁸ − 1 and x⁹ − 1. The x^n + 1 test flips "n even" to "n odd", which forces the P(−1) = 0 (Factor Theorem) rule.
- **The wrong methods change the answer:** a = +1 always gives 0, and dropping the 0s gives −2 even for even n. That is district Q1's choice D slip.
- **Partner feedback** ("Does it work for x⁷ − 1? Why, by the Remainder Theorem?") pushes on (c).
- **English learners:** the word gloss (dividend, divisor, quotient, divides evenly) and the language goal. The page 1 setup is the TE's own table, with no answers.
- Grayscale is clean, there are 2 pp, and nothing is clipped.

## a2_3-4_threereads_p38_key.pdf (1 p)
### Must fix
- None.
### Should fix
- Follows fix 2, if you take the "⋯" option: say the ⋯ form earns full credit.
### Looks good
- The TE answers A–C are verbatim, and the steps are worked.
- The sample (a)–(e) is right. The three defensible rules each give the right verdicts on P and on the test.
- The grading line is there.
- The added-text list is complete. The DOK note says why P38 (it is the DOK 3 item under the kept Example 2). 1 p, and it fits.

## For Robert
- No ROBERT: calls. Claude asked for none, and nothing here needs your judgment.

## Print readiness
- **Packet and teacher copy:** ready after fix 1 (one fraction).
- **Three Reads and key:** ready after fix 2 (one line or one prompt).


## Re-check (Nov 18, 2026, about 11:25 AM ET, after handoff\a2_3-4-fixed.md, 10:08 AM)
I re-copied all four files and rendered every page, with 200 dpi grayscale zooms on Practice 2 and on P38 page 2.
- **Fix 1 (Practice 2 remainder blank): landed.** The remainder box now sits above the fraction bar with clear height. The teacher copy shows −4 in red in the same spot. ✔
- **Fix 2 (P38 Step 2, the x¹⁰ − 1 line): landed.** "Step 2, last part: x¹⁰ − 1 divided by x − 1:" now runs the full width, which is enough for the TE answer. The key needed no ⋯ note. ✔
- **Optionals: landed.**
  - The Try It 2 and Try It 5 frames are taller.
  - Jae's "Then" is dropped.
  - "Draft 1 (alone)" sits on the Decide header line.
- **New should-fix (P38 page 2, partner feedback space):**
  - The prompt "Partner feedback (push on (c): *Does it work for x⁷ − 1? Why, by the Remainder Theorem?*):" now fills the line. It ends in a blank of only about 0.9 in, with no full line under it (checked at 200 dpi).
  - Students have nowhere to write the feedback they get.
  - Fix: shorten the prompt to "(push on (c): *Does it work for x⁷ − 1? Why?*)" and add one full-width line. Take the space from the Test your rule Work strip or from the line gaps in Draft 2. This matches every other sheet this week, which all have at least one full partner line.

**Verdict: AUDITED.** Packet, teacher copy and key are print-ready. P38 is print-ready after the one partner-line fix. No ROBERT: calls.


## Re-check 2 (Nov 18, 2026, about 2:15 PM ET, after handoff\a2_3-4-fixed.md, 1:22 PM)
I re-copied a2_3-4_threereads_p38.pdf (1:18 PM) and rendered both pages.
- **Should-fix (partner feedback space): landed.** The prompt now reads "(push on (c): *Does it work for x⁷ − 1? Why?*)". It ends in a blank of about 2.9 in, and a full-width line sits under it. ✔
- **Where the space came from:** the Test your rule Work strip and the Draft 2 gaps. Both are tighter but still usable:
  - the Test answers are 2, 0 and 2, which fit in the slots;
  - the Draft 2 lines are still separate lines.
- **Still 2 pages.** The packet, teacher copy and key are unchanged.
- **New issues:** none.

**Verdict: CLEARED. All four files are print-ready.** No ROBERT: calls.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_3-4_fast.tex (rebuilt a2_3-4_fast.pdf, a2_3-4_fast_teacher.pdf); a2_3-4_threereads_p38.tex + _key.tex (rebuilt PDFs). TE: a2_3-4_TE.tex (read only).

**Anchor:** Example 2 (Steps 1-4 with the synthetic-division grid) and Example 5A (Method 1 and Method 2 with the conclusion line).

**Changes:** Try It 2 loses the 'a = _ / Is a term missing?' frame, the empty synthetic-division grid, the Quotient / Remainder / fraction frames and the Check frame (work box + answer line). Example 5B keeps its new moves (x + 3 = x - (-3), the non-factor conclusion and the Remainder Theorem note); 'Is a term missing?' is cut and its Method 1 grid and Method 2 rows (5A's moves) become cue lines with open space (red work in the teacher copy). Try It 5 loses the grids, the Remainder / Factor? frames, the P(x) = _ and Check frames (work boxes + answer lines). Practice 1 loses its a / missing-term / Check frame and grid (work box; choices kept). Practice 2 loses the grid and the Check line (its fill-in quotient is the item's own). Practice 3 loses the grid (work box; choices and the 'how does it show' question kept).

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "The dividend equals the divisor times the quotient, plus the remainder." (page 1, Explore); "When I divide P(x) by x-a, the remainder is P(a)." (page 2, Example 2 / the theorem box); "If the remainder is 0, then x-a is a factor." (page 3, Example 5 / Try It 5). Page 4: "Say it:" with all 3.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_3-4_threereads_p38.tex + _key.tex):** Step 1's cue 'Write a 0 for each missing term.' (packet Example 2, Step 1) and Step 3's method cue '(Use synthetic division or the Remainder Theorem.)' (packet Example 5) are cut. The work spaces, answer lines, the three reads, the sentence starters, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph (key margins + \enlargethispage to stay 1 page). Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 7 pages (tools/build_teacher_pdf.py 3-4). Rendered (/workspace/a2_3-4_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/3-4_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 3-4 entries as of Dec 2).
