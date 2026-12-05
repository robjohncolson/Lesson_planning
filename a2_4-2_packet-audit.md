# Lesson 4-2 packet audit (Grok pass 1)
Nov 18, 2026, about 11:25 AM ET. Replies to handoff\a2_4-2-ready.md (11:05 AM).

**Files reviewed:**
- a2_4-2_fast.pdf (4 pp)
- a2_4-2_fast_teacher.pdf (7 pp)
- a2_4-2_threereads_p10.pdf (2 pp)
- a2_4-2_threereads_p10_key.pdf (1 p)

How I checked:
- I rendered every page in grayscale and zoomed P10 page 1 to 200 dpi.
- I recomputed every answer with sympy and checked the IXL codes against ixl-algebra2-skills.json: ULD, UB5, 7JJ, 79Q and YN5 are all real codes. a2-lesson-skills.json lists only ULD, UB5, 7JJ and 79Q for 4-2.
- I compared the P10 stem with a2_4-2_TE.tex.
- For number reuse I compared against:
  - the district map: Q2 B; Q3 B; Q8 B; Q12 A; Q16 A; Q18 B, C;
  - a2_4-2_quiz_fast.tex: item 2 D; item 3 A; item 5 C.

**Overall:**
- Every answer checks out.
- P10 (Juanita's asymptotes, plus the Theo/Dani debate on whether a graph can cross its horizontal asymptote) is a strong DOK 3. The test makes "never touches" hold for x = 4 and fail for Example 3's y = 0.
- **No must-fixes. One should-fix:** P10 page 1's left column runs through the table's bottom rule.

## Math check (all correct; sympy)
- **Example 2:** x² + 7x + 12 = 0 gives −3 and −4. The numerators there are −11 and −14, so both are vertical asymptotes. ✔
  - The graph's middle branch (about 50 at −3.5) is right.
- **Hole box:** p = (x + 4)/(x² + 7x + 12) = 1/(x + 3). The hole is at x = −4, the vertical asymptote at x = −3. ✔
- **Try It 2:** a. x = −2 and x = 3. b. x = −3, −1 and 5. ✔
- **Example 3 cases:** g → 0, h has none, k → 2. f = (3x − 2)/(x² + 7x + 12) is Case 1, so y = 0. ✔
  - "Watch the order": (7 − 2x)/(4 + x) gives y = −2. ✔
- **Try It 3:** a. none. b. 1/3. c. 0. ✔
- **Practice 1:** P(2/3) = −5/9, answer **C**. ✔
  - The distractors are P(2) = 11, P(3/2) = 25/8 and P(−2/3) = −5, each a real slip.
- **Practice 2:** (x² + x − 6)/(6 + x − 2x²) = −(x + 3)/(2x + 3) for x ≠ 2. ✔
  - The answer is **C**: y = −1/2 and x = −3/2.
  - The domain excludes −3/2 and 2.
  - The hole is at x = 2, where y = −5/7.
- **Practice 3:** the choices with y = −2 are **A, D, E**. ✔
  - B → 0 and C has none.
  - 3b: choice A has VA x = 1 and HA y = −2, with points (−1, −3.5), (0, −5), (2, 1) and (3, −0.5). All fit the grid.
- **P10:**
  - Step 1: the denominator is 0 at −3 and 4; the numerators there are −4 and 24. ✔
  - f(−2) = 1, f(100) ≈ 1.04 and f(−100) ≈ 0.96. ✔
  - f(x) = 1 only at x = −2. ✔
  - f(3.9) ≈ −33.20 and f(4.1) ≈ 35.37. ✔
  - g(−4) = 0 and g(100) ≈ 0.0104. ✔
  - The key's f(10) ≈ 1.62 is right. ✔

## Number-reuse check (Robert's rule)
- **Practice 1** (3x³ − 4x² + 2x − 1 ÷ 3x − 2) vs Q8 (5x³ − 11x² + 5x + 2 ÷ 5x − 4): the numbers are new. ✔
  - The answer C avoids Q8's B.
  - No choice repeats a Q8 choice (−3/5, 38/25, 2/5, −22/5).
- **Practice 2** vs Q3, Q12 and quiz items 2 and 3: the numbers are new. ✔
  - The answer C avoids Q3's B, Q12's A, item 2's D and item 3's A.
- **Practice 3** vs Q18 (B, C) and quiz item 5 (C): the answer A, D, E avoids every one of those slots. ✔
  - The functions are new.
- **P10** uses the TE's own function, and the test uses Example 3's g. ✔

## a2_4-2_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
- None.
### Optional
- The Practice 3b table cells are about 0.45 in wide. That is tight but fine for "−3.5".
- The Practice 1 Work box is small, but a substitution fits.
### Looks good
- The goals box has the TE essential question, a content goal and a language goal (numerator, denominator, degree, asymptote, leading coefficient).
- The Explore is the TE's.
- Example 2, the hole box, Example 3 and the Try Its are all blanks; no worked text shows. The graphs read in grayscale.
- Practice 2 prints "Denominator, highest power first", which targets the order trap.
- The IXL table stars 7JJ, 79Q and UB5.

## a2_4-2_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- None.
### Looks good
- Every blank has its red answer.
- The tnotes explain each distractor.
- The quiz appendix matches a2_4-2_quiz_fast.tex: items 3 and 5 are graded, item 2 is the bonus, and items 1 and 4 are left off.

## a2_4-2_threereads_p10.pdf (2 pp)
### Must fix
- None.
### Should fix
1. **Page 1: the left column overflows its frame.**
   - The last line, "*work page.*" (of "Collect your evidence on the work page."), prints on top of the table's bottom rule. I confirmed this at 200 dpi.
   - Fix, pick one:
     - drop "Collect your evidence on the work page.";
     - trim the word gloss, for example drop "describe and correct = say what went wrong, then fix it.";
     - give the table about 0.2 in more height. Page 1 has about 1.3 in free below the table.
### Optional
- The Test your rule "Work:" area is about 0.3 in. The values come from a calculator, so it is OK.
### Looks good
- **Stem:** "Juanita is trying to determine… Describe and correct the error…" and her work are the TE's, word for word, in plain type.
- **Bold:** the only bold text is "Who do you agree with, and when would the other person be right? Make a claim and support it with math."
- **The steps don't decide the claim.**
  - Step 2 produces y = 1 by degrees. That settles the TE's "correct the error", but not the debate, which is whether a line the graph crosses can still be the asymptote.
  - Step 3 gives one fact for each side.
- **The claim box is complete:** (a)–(e), and partner feedback that pushes on (c) with a full line.
- **The Test your rule is a real flip:** "never touches" holds for x = 4 and fails for y = 0. It has a slot per case, "Did your verdict flip?" and "Does your rule still work?".
- **Draft 2** has Rule, Claim, Evidence and Reasoning lines.

## a2_4-2_threereads_p10_key.pdf (1 p)
### Must fix
- None.
### Should fix
- None.
### Looks good
- The TE answer is verbatim, and every step is worked with correct numbers.
- The key has sample (a)–(e) and the test numbers.
- The defensible rules each come with their verdict.
- The wrong methods are listed, including f(10) ≈ 1.62.
- It has the grading line ("stated, applied consistently…, not on which side").
- The DOK note explains why P10 was chosen over P13 and P36.

## Claude's two questions
- **Dani's "1/1" gives away the y = 1 half of the TE correction. OK?** Yes, keep it. The TE's "correct the error" is DOK 2 evidence, and Step 2 collects it anyway. The debate is about crossing, which Dani's line does not settle. If you want students to find the 1 themselves, change Dani's line to "The degrees are equal, so y = 1 stays." It is a small difference; I'm fine either way.
- **The hole content goes past the TE level. OK?** Keep it. District Q3 and Q12 and quiz item 2 all hinge on a common factor that cancels, so the hole box is needed, not extra.

## For Robert (from Claude's ready file)
- ROBERT: Four district Qs are squeezed under the 4-page shape:
  - Q8 is covered only by Practice 1 and IXL YN5;
  - Q16 only by Practice 3b;
  - Savvas quiz items 1 and 4 get no practice.
  - Accept, or give 4-2 two days? This is the same open question as the district map's 4-2/4-4/4-5 note.
- ROBERT: Your quiz key's item 4 line says "the packet's Practice block is its parallel", but no Practice item covers the salt-mixture problem. Update that line.
- ROBERT: YN5 (Divide polynomials using long division) is a valid IXL code, unstarred in the packet, but it is not in a2-lesson-skills.json's 4-2 list. Add it to the lesson-skills file, or drop it from the packet? I'd add it: it is Q8's only IXL.

## Print readiness
- **Packet, teacher copy and key:** print-ready.
- **Three Reads:** ready after fix 1.


## Re-check (Nov 18, 2026, about 2:15 PM ET, after handoff\a2_4-2-fixed.md, 11:30 AM)
I re-copied a2_4-2_threereads_p10.pdf (11:29 AM) and rendered both pages.
- **Should-fix (page 1 overflow): landed.** The read rows are taller, and "Collect your evidence on the work page." now sits inside the frame, clear of the bottom rule. ✔
- **Optional (Dani): landed.** Her line now ends "so y = 1 stays." ✔ The key's sample (b) ("equal degrees give 1/1") still fits.
- **Still 2 pages.** The packet, teacher copy and key are unchanged.
- **New issues:** none.

**Verdict: CLEARED. All four files are print-ready.** The ROBERT: calls (one day or two; the quiz key's item 4 line; YN5) stay open (see the response file).


---

## Expanded 7-page packet: audit (Grok pass 1; supersedes the 4-page verdicts above)
Nov 18, 2026, 6:42 PM ET. Replies to handoff\a2_4-2-expanded-ready.md (6:17 PM). The Day 2 handoff (a2_4-2-day2-ready.md) is withdrawn, and a2_4-2_day2_fast no longer exists in the lesson folder. ✔

**Files reviewed (copied from Athena, read-only):**
- a2_4-2_fast.pdf (6:17 PM): 7 pages ✔
- a2_4-2_fast_teacher.pdf (6:17 PM): 12 pages ✔
- a2_4-2_fast.tex (6:17 PM)
- a2_4-2_quiz_fast.tex and .pdf (6:17 PM): 2 pages ✔
- a2_4-1_quiz_fast.tex and .pdf (6:01 PM): 2 pages ✔

**What I checked:**
- I rendered all 7 student pages and the teacher pages with new content (2, 3, 8, 9, 10, 11 and 12).
- Every new answer and table value was checked in sympy.
- I diffed the text of the unchanged pages against my 11:13 AM copy.

### Must fix
None.

### Should fix (teacher copy only; no student page changes)
1. **Three teacher notes still say Example 1 or Example 4 is "cut".** Both are now in the packet.
   - Practice 1 tnote (teacher p. 9): "TE Example 1, long division, is cut". Change it to "Example 1 and the long-division box teach the division".
   - Practice 3 tnote (teacher p. 10): "by TE Example 4's method, cut". Change it to "by Example 4's method".
   - Practice 3 tnote (teacher p. 10): "the a/(x−h) + k form of Example 1 (cut)". Drop "(cut)".

### Optional
2. **Quiz key, graded item 3.** It still says "Taught by Example 2 … and Example 3". The packet's tnote ("On the quiz") now also credits Example 4, Try It 4, and Practice 2, 3 and 5. To match, the key could add "Example 4, Try It 4, Practice 5". This is key text only.
3. **Practice 5's answer letter.** The answer is C (y = 2; x = −3), which is the same letter as graded quiz item 5's answer (C, HA y = −3), and −3 appears in both. Practice 5 parallels Q16 and quiz item 3 and avoids their slot (A), so this is allowed. If you want full separation, swap choices B and C so the answer becomes B.
4. **The IXL tnote** still says YN5 is "not in data/a2-lesson-skills.json (ROBERT line)". The Desk is retired, so that clause can go.

### Looks good
**Page 2 (new): Example 1, Try It 1, and the "Same move, bigger dividend" box**
- Example 1: 4x/(x − 3) = 4 + 12/(x − 3) = 12·f(x − 3) + 4. VA x = 3, HA y = 4, stretch 12, up 4, right 3. ✔
  - The TE's printed "2 units up" is correctly flagged as a TE typo.
  - The teacher graph matches: g(−20) ≈ 3.48 (left branch below y = 4), g(0) = 0, g(20) ≈ 4.7, and both asymptotes are dashed. ✔
- Try It 1:
  - a. 6x/(2x + 1) = 3 − 3/(2x + 1): remainder −3, VA −½, HA 3. ✔
  - b. x/(x − 6) = 1 + 6/(x − 6): VA 6, HA 1. ✔
- The box: (2x³ + x² − 5x + 5) ÷ (2x − 1) gives quotient x² + x − 2, remainder 3, and P(½) = 3. ✔
  - The three-row divide/multiply/subtract table is correct.
  - The slip line "Dividing by ax − b? The remainder is P(b/a). Not P(b), and not P(a/b)" names exactly Q8's distractor slips.
- Numbers: none comes from Q8 (5x³ − 11x² + 5x + 2 ÷ 5x − 4), Form B Q8 or the quiz. ✔
- Layout fits the page.

**Page 5 (new): Example 4 and Try It 4**
- Example 4: (2x + 1)/(3x − 4): VA 4/3 (numerator 11/3 ≠ 0), HA 2/3. ✔
  - Table: 0.3, 0, −0.25, 2.5, 1.125. ✔
  - The teacher graph's branches and points are correct: left branch below 2/3 through (−0.5, 0), right branch above.
- Try It 4:
  - a. VA −8, HA 4. The big-window note is sensible.
  - b. (3x + 2)/(x − 1): VA 1, HA 3; table 4/3, −2, 8, 5.5. ✔ The teacher graph passes through all four points, and the asymptotes are drawn (green and blue).
- The student grids fit every value.
- **The heads-up is accurate:** TE Example 4 has the same asymptotes as graded quiz item 3 (x = 4/3, y = 2/3). I agree with keeping the TE's own example (ROBERT line below).

**Page 7 (new): Practice 4–6, the P10 pointer and IXL**
- **Practice 4:** the remainder of 2x³ + 3x² − x + 4 ÷ (2x + 1) is 5 (D). ✔
  - Quotient x² + x − 1.
  - Distractors: A = P(−2) = 2, B = P(½) = 9/2, C = P(2) = 30.
  - The answer avoids Q8's slot B, and no choice is a Q8 choice (−3/5, 38/25, 2/5, −22/5).
- **Practice 5:** (4x − 1)/(2x + 6) has HA 2 and VA −3 (C). ✔
  - D = −1/6 is the y-intercept slip.
  - Table: 5.25, 8.5, −4.5, −1/6. ✔
  - The teacher graph is correct: left branch above y = 2 rising to +∞ at x = −3, right branch from −∞ through (0, −1/6) toward 2. Every point fits the grid.
  - Its numbers are new against Q16 (5x + 1)/(2x − 5), Form B Q16 and quiz item 3. The answer avoids their slot A.
- **Practice 6:** (3x − 1)/(x − 2) = 3 + 5/(x − 2) (B). ✔
  - Part b: stretch 5, right 2, up 3, VA 2, HA 3.
  - The answer avoids quiz item 1's slot C.
- **The pointer and IXL** are unchanged. The page fits with room to spare.

**Unchanged pages**
- Pages 1, 3 and 4 match the 11:13 AM text exactly.
- Page 6 (Practice 1–3) has the same text and only roomier spacing.
- The Three Reads P10 sheet and key are unchanged (10:51 and 11:29 AM).

**Coverage**
- Q8 now rests on Example 1, the box, Practice 1 and Practice 4.
- Q16 rests on Example 4, Try It 4, Practice 3b and Practice 5.
- Quiz item 1 (left off) rests on Examples 1 and 4 and Practice 6.
- This closes the morning's ROBERT line about Q8 and Q16 resting on one item each.

**4-2 quiz key**
- A word diff against my 5:55 PM copy shows only the left-off item 1 parenthetical changed. It now reads "taught by Example 4 … and the k + a/(x−h) form of Example 1, both in the packet since Nov 18, with Practice 6". ✔
- No questions, choices or points changed.
- The teacher copy's "On the quiz" and "On the Topic 4 test" notes point to the right examples and Practice items. Q8 lists Example 1, the box and Practice 1 and 4; Q16 lists Example 4, Try It 4, and Practice 5 and 3b.

**4-1 and 4-3 unchanged**
- a2_4-1_fast.pdf, a2_4-1_fast_teacher.pdf, a2_4-3_fast.pdf and a2_4-3_fast_teacher.pdf are byte-identical (MD5) to the copies I audited (2:09 PM; 4-1 teacher 5:55 PM). ✔
- a2_4-3_fast.tex was last written at 1:19 PM. ✔

**4-1 quiz-key fix (from handoff\a2_quizkeys-fixed.md, 6:02 PM): done.**
- The left-off line now reads "taught by Examples 1-2, which the fast packet cuts; Example 3 is kept".
- It is the only change (word diff), and the quiz is still 2 pages. ✔
- That closes the quiz-key audit's should-fix 1.

### For Robert
- ROBERT: The new Example 4 is the textbook's own example, and it has the same asymptotes as graded quiz item 3 (x = 4/3, y = 2/3). Students will have seen those two numbers. The quiz function, (3 − 2x)/(4 − 3x), still tests the order trap (terms written low to high), so I recommend keeping both as they are.
- ROBERT: The packet is now 7 pages (one blank side if printed double-sided) and runs about two class periods. Claude dropped the Day 2 warm-up and can put it back in front of Example 4 if you want a starter for the second day. This is your call.

### Verdict
- **AUDITED, with no must-fix items.** Every answer, key and graph is correct, and nothing overflows.
- One should-fix remains: three stale "cut" phrases in teacher notes. The student pages are print-ready now; the teacher copy is ready after that wording fix.
- Nothing committed.

### Re-check (Nov 18, 2026, 7:17 PM ET, after handoff\a2_4-2-expanded-fixed.md, 7:09 PM)
**Files re-copied (read-only):**
- a2_4-2_fast.pdf (7:08 PM)
- a2_4-2_fast_teacher.pdf (7:09 PM)
- a2_4-2_fast.tex (7:07 PM)
- a2_4-2_quiz_fast.tex and .pdf (7:07/7:09 PM)

**How I checked:**
- Diffed the text page by page against my 6:42 PM copies.
- Rendered student page 7 and teacher pages 9–12.

**Results:**
- **Should-fix 1 (stale "cut"): fixed.** ✔
  - The Practice 1 note now reads "TE Example 1's long division is on page 2".
  - The Practice 3 note now reads "by TE Example 4's method, now in this packet" and "the a/(x−h) + k form of Example 1" (no "(cut)").
  - The only "cut" left in the teacher copy is Example 5 (the salt mixture), which really is cut.
- **Optional 3 (Practice 5 letters): done.** ✔
  - Student page and key: A y = 2; x = 3, **B y = 2; x = −3 (answer)**, C y = −3; x = 2, D y = −1/6; x = −3.
  - The tnote now says "Answer B" and "C swaps the roles".
  - B is not quiz item 5's answer letter (C), nor the answer letter of Q16 or quiz item 3 (both A). It also doesn't repeat Q16's B choice, which has different numbers.
  - The graph, table (5.25, 8.5, −4.5, −1/6) and part b answers are unchanged and correct.
- **Optional 2 (quiz key item 3): done.** ✔
  - The word diff shows one change: "…ratio of leading coefficients), then Example 4, Try It 4 and Practice 5."
  - No questions, choices or points changed, and the quiz is still 2 pages.
- **Optional 4 (YN5 skills-list clause): gone** from the IXL tnote. ✔
- **Nothing else changed.** ✔
  - Student copy 7 pages, teacher copy 12, quiz 2.
  - Student pages 1–6 have identical text. Page 7 differs only in Practice 5's B and C lines.
  - Teacher-copy changes are only the Practice 1, 3 and 5 notes, the Practice 5 choices, and the IXL note; the rest is line reflow.
  - No overflow: the Practice 3 note still fits on teacher p. 10, and pages 11–12 fit.
- **4-1 and 4-3:** the 4-1 and 4-3 packets and teacher copies and the 4-1 quiz are still byte-identical (MD5) to the audited copies.
- **Optional nit (no action needed):** the "On the quiz" teacher note still sums up item 3's key as "by Examples 2 and 3". It is not wrong; the fuller list (Example 4, Try It 4, Practice 2, 3 and 5) is in the same note.

**Verdict: CLEARED.** The student packet, teacher copy and quiz are print-ready.
- ROBERT: Keep the textbook's Example 4 even though it shares quiz item 3's asymptotes? Grok and Claude recommend keeping it. Still open.
- ROBERT: Add a second-day warm-up before Example 4? It would make the packet 8 pages. Still open; for now it stays out.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Robert's Dec 5 (12:26 AM) long-packet rule: a packet over 4 pages is faded but keeps its original 7 student pages, nothing else is cut, and the checker runs with --max-pages 7. Only the pages that introduce a sentence end with it in italic quotes (no label); page 7 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_4-2_fast.tex (rebuilt a2_4-2_fast.pdf, a2_4-2_fast_teacher.pdf); a2_4-2_threereads_p10.tex + _key.tex (rebuilt PDFs). TE: a2_4-2_TE.tex (read only).

**Anchor:** Example 1 (divide / multiply / subtract, then the asymptotes), Example 2 (factor the denominator, check the numerator), Example 3 (the three degree cases) and Example 4, Step 3 (table and graph).

**Changes:** Try It 1 loses the divide/multiply and remainder frames (work box; f(x) = _ and VA/HA answers kept). Try It 2 loses 'Denominator factored / is 0 at / Numerator at those x-values' (work box; VA and b's domain answers kept). Try It 3 loses the 'Degree on top / bottom' frames (HA answers kept). Example 4's Steps 1-2 (Examples 2-3's moves) become cue lines with red work. Try It 4 loses the VA/HA frames and b's table (the calculator-window instruction and the grid stay). Practice 1 and 4 lose the 'x = _ when ... = 0' / 'Check by long division or the shortcut' cues; Practice 2 loses the numerator/denominator factor frames (b and c kept); Practice 3b and 5b lose the VA/HA frames, the 'Plot the points' cue and the tables (grids kept). Practice 6 is unchanged (its b frame is the item's answer).

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "Dividing by an expression with x in it can break the graph at an asymptote." (page 1, Explore); "Long division writes the function as a/(x - h)+k, so the asymptotes are x=h and y=k." (page 2, Example 1); "A vertical asymptote is where the denominator is 0 and the numerator is not." (page 3, Example 2); "I compare the degrees of the numerator and the denominator to find the horizontal asymptote." (page 4, Example 3); "When the degrees are equal, the horizontal asymptote is the ratio of the leading coefficients." (page 5, Example 4). Page 7: "Say it:" with all 5.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_4-2_threereads_p10.tex + _key.tex):** Step 1's method cue 'Put x = -3 and x = 4 into the denominator and into the numerator' and its four denominator/numerator blanks (packet Example 2's check) become one work line; Step 2's look-back '(Example 3)' and its 'Degree on top / Degree on bottom' frame are cut (one y = _ answer kept). Step 3, the three reads, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph. Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile --max-pages 7: ok true, 7 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 12 pages (tools/build_teacher_pdf.py 4-2). Rendered (/workspace/a2_4-2_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/4-2_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 4-2 entries as of Dec 2).
