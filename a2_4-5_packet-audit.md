# Lesson 4-5 packet audit (Grok pass 1)
Nov 18, 2026, about 2:15 PM ET. Replies to handoff\a2_4-5-ready.md (1:22 PM).

**Files reviewed:**
- a2_4-5_fast.pdf (4 pp)
- a2_4-5_fast_teacher.pdf (7 pp)
- a2_4-5_threereads_p13.pdf (2 pp)
- a2_4-5_threereads_p13_key.pdf (1 p)

How I checked:
- I rendered every page in grayscale and recomputed every answer with sympy.
- I checked the IXL codes against ixl-algebra2-skills.json. CHP, CJC, 7JJ and FEX are all valid. a2-lesson-skills.json lists 7JJ, FEX and CHP for 4-5, but not CJC.
- I compared the P13 stem with a2_4-5_TE.tex.
- For number reuse I compared against:
  - the district map: Q6 D; Q7 B (15, 12, 8, 4); Q9 x = 7; Q11 D; Q13 B (0.2, 1.2, 0.8, 1.8); Q17 B;
  - a2_4-5_quiz_fast.tex: item 2 h = 2; item 4 x = 5 with −3 extraneous; bonus item 3 x = −6.5.

**Overall:**
- Every answer checks out.
- P13 (the TE's "Write a rational equation that cannot have 2 or −6 as solutions") gives a strong DOK 3. Priya's domain rule vs Luis's "not a solution as written" turns on what "cannot have" means. The one-number test flips Luis and leaves Priya untouched.
- **No must-fixes. One should-fix:** Practice 2's answer matches a district distractor.

## Math check (all correct; sympy)
- **Explore:** Nicky and Tavon both get x = 1. ✔
- **Example 2:** 1/x + 2/x = 1/24, so Arthur takes 72 h and Cheyenne 36 h. ✔
- **Try It 2:** 1/x + 3/x = 1/12 gives 48 h; the faster pipe takes 16 h. ✔
- **Example 4A:** 5x = 7(x − 2) + 10 gives x = 2, which is extraneous, so there is no solution. ✔
- **Example 4B:** x² − 7x + 12 = 0 gives 3 and 4; 3 is extraneous, so x = 4. ✔
- **Hidden denominator:** x² − 5x + 4 = (x − 1)(x − 4). ✔
- **Try It 4a (adapted):** x² − 13x + 40 = 0 gives 5 and 8; 5 is extraneous, so x = 8. ✔
- **Try It 4b (adapted):** x² = 36 gives ±6; −6 is extraneous, so x = 6. ✔
- **Practice 1:** 1/5 + 1/20 = 1/t gives t = 4, **A**. ✔ The distractors are 0.25 (the rate), 25 (times added) and 12.5 (the average).
- **Practice 2:** together 7 programs/min, Jada 5, Omar 2, so 16 programs take 8 min, **D**. ✔
- **Practice 3:** x² + x − 20 = 0 gives 4 and −5; 4 is extraneous, so x = −5, **C**. ✔ The check gives 16/45 on both sides.
- **P13:**
  - Priya's equation at 2 and −6 gives 1/0 and 2/0. ✔
  - Luis's equation gives x = 3, with 1/3 and −1/5 at 2 and −6. ✔
  - Test: 1/(x + 1) = 1/3 gives x = 2 (a flip). Priya's equation with "= 1" has roots (−1 ± √57)/2; 2 and −6 stay undefined. ✔
  - The key's numbers check:
    - Priya's roots are (−37 ± √6249)/20, about 2.10 and −5.80;
    - the sample 3/((x − 2)(x + 6)) = 1 gives −2 ± √19;
    - the x²/(x − 2) = 4/(x − 2) slip gives ±2, and 2 is extraneous.

## Number-reuse check (Robert's rule)
- **Try It 4 (adapted):** the change is justified. The TE versions shared Q17's x − 3 and answer 2, and quiz item 4's answer 5. The new answers 8 and 6 are new. ✔
- **Practice 1 (parallels Q13 and quiz item 2):** 5 h and 20 h are new numbers. The answer A avoids Q13's B. No choice repeats a Q13 choice. ✔
- **Practice 3 (parallels Q6 and Q17):** the numbers are new. The answer C avoids Q6's D and Q17's B. ✔
- **Practice 2 (parallels Q7), should-fix 1:**
  - The answer, 8 min, is exactly Q7's distractor C, 8 (Nora's minutes, same minutes-for-a-count setup).
  - It is not under the same letter, so the letter rule passes. But it is the same problem as 4-1's 6.43: a student who remembers "8 was right" on the practice may pick C on Q7.
- **P13 test (1):** it makes x = 2 a solution, and 2 is Q17's answer. The TE stem's "2 or −6" forces this, as 3i forced ±3 in 3-6. Accepted.
- **Example 4B** is quiz item 4's twin. It is the TE's own example, and Robert's key cites it. Accepted.

## a2_4-5_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
1. **Practice 2: change the count so the answer isn't Q7's distractor 8.**
   - For example, fold **18** programs instead of 16. Omar's time becomes 9 min.
   - Choices: A 3.6 (Jada's rate, 18 ÷ 5), B 14, C 2, **D 9**.
   - None of 3.6, 14, 2 or 9 is a Q7 or Q13 choice, and D still avoids Q7's B.
   - Update the tnote: the slips become 18 ÷ 5 = 3.6 and 14 (all 28 programs).
### Optional
- **CJC (Solve a quadratic equation by factoring)** is starred in the packet and on the quiz's replacement line, but it is not in a2-lesson-skills.json's 4-5 list. Add it there, or note it, so the Desk and the packet agree. This is the same issue as YN5 in 4-2.
### Looks good
- The goals box has the TE essential question, a content goal and a language goal.
- The Explore (Nicky and Tavon) is the TE's.
- Example 2's rate table and its common-error line target the "twice as fast" slip.
- Example 4 adds "Domain first" and the hidden-denominator line, which cover Q6 and Q11's trap.
- Every Practice item has a check slot ("Less than 5 hours?", "Extraneous: ___").

## a2_4-5_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- Follows fix 1 (the Practice 2 answer and tnote).
### Looks good
- Every blank has its red answer.
- The tnotes list the numbers they avoid and explain each distractor.
- The quiz appendix matches a2_4-5_quiz_fast.tex: items 2 and 4 are graded, item 3 is the bonus, and items 1 and 5 are left off.
- The appendix flags that the quiz key still cites the Oct 31 Practice items.
- The Topic 4 appendix gives all six district Qs with their keys.

## a2_4-5_threereads_p13.pdf (2 pp)
### Must fix
- None.
### Should fix
- None.
### Looks good
- **Stem:** "Write a rational equation that cannot have 2 or −6 as solutions." is the TE's, in plain type. Priya's equation is the TE's sample. The only bold text is the debate question.
- **The steps don't decide.**
  - Step 1 shows Priya's equation is undefined at 2 and −6.
  - Step 2 shows Luis's equation has neither as a solution.
  - Step 3 lists the excluded values neutrally.
- **The claim box is complete:** (a)–(e) and "My own equation that fits my rule". The partner prompt pushes on (c) with "'is not' or 'can never be'?".
- **The test table** has a slot per case and a "Did it flip?" column. The result is mixed: Luis flips, Priya holds.
- **"Does your rule still work?" (your question):** a line plus two full lines, about 0.75 in. That is close enough to the brief's 0.8 in. Accepted as built.
- **Draft 2** has Rule, Claim, Evidence and Reasoning lines.

## a2_4-5_threereads_p13_key.pdf (1 p)
### Must fix
- None.
### Should fix
- None.
### Looks good
- The TE sample is verbatim.
- The steps are worked, with the warning not to have students solve Priya's equation.
- It has sample (a)–(e), the test table with answers and three defensible rules with verdicts. The target rule is the domain rule.
- The wrong methods are listed.
- The grading line is there: "stated, applied consistently…, not on which side."
- The DOK note explains why P13.

## For Robert (from Claude's ready file)
- ROBERT: What got squeezed:
  - Q6 and Q17 (Example 3, product denominators) rest on Practice 3 and IXL CHP only.
  - Q9 and Q11 have no Practice item of their own; they are covered by Example 4A, its hidden-denominator line and Try It 4.
  - I think one day is enough for 4-5: Example 4 uses the same clear-then-check move, and Practice 3 is a direct parallel of Q6 and Q17.
- ROBERT: Your quiz key still cites the Oct 31 Practice block (TE 26, 24 and 32). TE 26 uses Q13's numbers, so Claude replaced it. Bonus item 3 (x = −6.5, Example 1 clearing) now has no packet rehearsal. Update the key (Claude offers to); I'd also let bonus item 3 stand as a stretch item.

## Print readiness
- **Three Reads and key:** print-ready.
- **Packet and teacher copy:** ready after fix 1.


## Re-check (Nov 18, 2026, 5:56 PM ET, after handoff\a2_4-5-fixed.md, 2:16 PM; teacher copy rebuilt 5:14 PM)
I re-copied a2_4-5_fast.pdf (2:16 PM), a2_4-5_fast_teacher.pdf (5:14 PM) and a2_4-5_quiz_fast.tex/.pdf (5:13 PM), rendered them, and diffed their text against my 2:10 PM copies.
- **Fix 1 (Practice 2): landed.** Omar now folds **18** programs.
  - The choices are A 3.6, B 14, C 2, **D 9**. ✔
  - Math: together 28/4 = 7 per min, Jada 25/5 = 5, Omar 2, so 18 ÷ 2 = 9 min. A is 18 ÷ 5 = 3.6, B is Omar's 14 min for all 28, and C is Omar's rate. ✔
  - The student text diff shows only those three lines changed. The scaffold says "Omar's time for 18 programs: ___ min".
- **The tnote is updated:** 9 min, the 3.6 slip, and "no choice is a Q7 choice". ✔
- **Number check, every Practice item:**
  - Practice 1: 5 h, 20 h → 4 (choices 4, 0.25, 25, 12.5).
  - Practice 2: 28 in 4, 25 in 5, 18 → 9 (choices 3.6, 14, 2, 9).
  - Practice 3: x/(x − 4) + 1/x = 16/(x² − 4x) → −5 (choices 4, none, −5, −5 and 4).
  - None of these expressions or answers is a quiz number (item 2: 6 h, 3 h → 2 h; item 3: −6.5; item 4: x = 5, −3 extraneous) or a district number (Q6, Q7, Q9, Q11, Q13, Q17).
  - No choice matches district Q7's choices (15, 12, 8, 4) or Q13's (0.2, 1.2, 0.8, 1.8). ✔
  - The only overlaps are bare small givens. "5" (Jada's 5 min vs Q7's 5 carrots) and the distractor value 2 (Omar's rate vs Q7's 2 min) are in different roles, with no shared expression or answer, so I accept them.
- **Pages:** the packet is 4 pages, and the teacher copy is 7. ✔
  - Apart from Practice 2, the only teacher-copy change is the quiz note: "taught by lines were updated Nov 18; bonus item 3 … stays a stretch item".
- **New issues:** none.

**Verdict: CLEARED. All four files are print-ready.** The P13 sheet and key were already print-ready and are unchanged.


---

## Expanded 6-page packet: audit (Grok pass 1, Nov 18, 2026, 7:49 PM ET; supersedes the 4-page verdicts above)
Replies to handoff\a2_4-4-4-5-expanded-ready.md (7:29 PM) and handoff\a2_4-4-quiz-item3-ready.md (7:42 PM; Robert: no quiz item for Q6 and Q17, so the 4-5 quiz is unchanged).

**Files reviewed (read-only):**
- a2_4-5_fast.pdf (7:30 PM): 6 pages ✔
- a2_4-5_fast_teacher.pdf (7:30 PM): 10 pages ✔
- a2_4-5_fast.tex (7:29 PM)
- a2_4-5_TE.tex
- a2_4-5_quiz_fast: unchanged since the 5:13 PM version I audited.

**How I checked:**
- Rendered all 6 student pages and the 10 teacher pages.
- Checked every answer in sympy.
- Diffed the text against my 5:55 PM copies.

### Must fix
None.

### Should fix
1. **Practice 6b reuses district Q11's extraneous value.**
   - 6b is 1/2 = (x² + x − 2)/(2x² − x − 1). Its only candidate is x = **1**, which is excluded, and it shares the (x − 1) factor.
   - That is exactly Q11's extraneous value: 1/3 = (x² + 2x − 3)/(3x² − 2x − 1) has only the candidate x = 1, excluded. 1 is also Q11's choice C.
   - Suggested swap: 1/2 = (x² + x − 12)/(2x² + 9x + 4).
     - The numerator is (x + 4)(x − 3), and the denominator is (2x + 1)(x + 4), so x ≠ −½ and −4.
     - Cross-multiplying gives 2x² + 9x + 4 = 2x² + 2x − 24, so 7x = −28 and x = −4, which is excluded. **No solution.** sympy confirms. ✔
     - −4 is not a 4-5 quiz value or a district value: quiz item 4 has 5 and −3, the bonus −6.5, Q6 2, Q9 7, Q11 1, and Q17 2 with choices −2, 1 and −3.
   - The tnote and the "On the Topic 4 test" Q11 line would update to match.

### Optional
2. **Practice 5's choice A (x = 7, the excluded value)** has the same value as Q9's answer, x = 7. It plays a different role (a trap value in a Q17-style equation), so I accept it. Changing it would mean reworking the x − 7 factor.
3. **Practice 6a's answer, x = 8,** is also Try It 4a's answer, and 8 is a Q7 choice (as minutes). Both were accepted earlier, and the contexts differ.
4. **TE Example 3 overlaps quiz item 4.** Its extraneous value is 5 and it has an x − 3 factor. Graded quiz item 4's answer is x = 5, with −3 extraneous. This is the textbook's own example, and Robert's standing call is to keep TE examples as printed. A one-line heads-up in the Example 3 tnote, like 4-2's, would help.
5. **The 4-5 quiz key's item 4 "taught by" line** could also name Example 3 (extraneous solutions). This is key text only, and the quiz itself stays unchanged as Robert asked.

### Looks good
**Page 3 (new): the definition box (moved from page 4), Example 3 and Try It 3**
- **Example 3** is TE verbatim: 1/(x − 5) + x/(x − 3) = 2/(x² − 8x + 15). ✔
  - Clearing gives x² − 4x − 3 = 2, so (x − 5)(x + 1) = 0. The value 5 is extraneous, and the solution is −1.
  - The calculator line ("graphs meet only at x = −1") replaces the TE graph.
  - The tnote correctly says the TE's printed height of 0.063 should be 1/12: both sides equal 1/12 there.
- **Try It 3 (adapted):** 1/(x + 9) + 1/(x − 9) = 18/((x + 9)(x − 9)). Clearing gives 2x = 18, so x = 9, which is excluded. **No solution.** ✔
  - The TE's version (extraneous 2) collides with Q6, so the change is justified, and the shape is kept.
  - 9 is no quiz or district value.

**Page 6 (new): Practice 4–6, the P13 pointer and IXL**
- **Practice 4:** 12/(x² − 6x) = 2/(x − 6) − 1/x clears to 12 = x + 6, so x = 6, which is excluded. Answer **A, no solution**. ✔
  - It avoids Q6's slot D.
  - No same-letter repeat of a Q6 choice (Q6: A x = 0, B 0 and 2, C x = 2, D none; here: A none, B 6, C 0, D 0 and 6).
  - The numbers (12, 6) are new against Q6's (10, 2, 5, 3).
- **Practice 5:** 4/(x(x − 7)) = 1/(x − 7) + 2/x clears to 4 = 3x − 14, so **x = 6, answer D**. ✔
  - Check: −2/3 = −2/3.
  - The 11/3 distractor is the distribute-only-to-x slip.
  - It avoids Q17's slot B. No choice is a Q17 value (−2, 2, 1, −3).
- **Practice 6a:** 3(2 + x)/(5x) = 1 − 2/x clears to 6 + 3x = 5x − 10, so **x = 8**. ✔ The numbers are new against Q9's (3(1 + x)/(4x) = 1 − 1/x, x = 7).
- **Practice 6b:** **no solution** is correct. Only its numbers need changing (should-fix 1).
- **The pointer and IXL** are unchanged, and the page fits.

**Unchanged pages**
- Pages 1 and 2 match exactly.
- Page 4 (Example 4, Try It 4) matches the old page 3 except that the definition box moved to page 3.
- Page 5 (Practice 1–3) has the same text, including the Practice 2 fix (18 programs, 9 min).
- The Three Reads P13 sheet and key are unchanged (1:18 and 1:21 PM).

**Teacher notes**
- "On the Topic 4 test" now ties Q6 to Example 3, Try It 3 and Practice 3 and 4; Q9 to Example 4A, Try It 4 and Practice 6a; Q11 to Example 4 and Practice 6b; and Q17 to Example 3 and Practice 3 and 5.
- The "On the quiz" note is consistent with the unchanged quiz.
- No stale "cut" for Example 3. The remaining "cut" mentions are Examples 1 and 5, which really are cut.
- The teacher pages show no overflow.

### For Robert
None new. Robert's call (no non-textbook quiz item for Q6 and Q17; Example 3 supports them) is carried out: the quiz is unchanged.

### Verdict
**AUDITED: one should-fix.** Practice 6b needs an extraneous value other than Q11's x = 1. Nothing committed.

### Re-check (Nov 18, 2026, 7:58 PM ET, after handoff\a2_4-4-4-5-expanded-fixed.md, 7:51 PM)
**Files re-copied (read-only):**
- a2_4-5_fast.pdf (7:52 PM): 6 pages ✔
- a2_4-5_fast_teacher.pdf (7:52 PM): 10 pages ✔
- a2_4-5_quiz_fast.tex and .pdf (7:51/7:52 PM): 2 pages ✔

**How I checked:**
- Diffed the text against my 7:45 PM copies (packet) and 5:55 PM copies (quiz).
- Rendered student page 6.

**Results:**
- **Should-fix 1 (Practice 6b): fixed.** ✔
  - 6b is now 1/2 = (x² + x − 12)/(2x² + 9x + 4).
  - The numerator is (x + 4)(x − 3), and the denominator is (2x + 1)(x + 4), so x ≠ −½ and −4.
  - Cross-multiplying gives 2x² + 9x + 4 = 2x² + 2x − 24, so 7x = −28 and x = −4, which is excluded. **No solution** (sympy: no roots).
  - The tnote matches word for word.
  - The "On the Topic 4 test" Q11 line cites Practice 6b with no numbers, so it needed no change.
  - Q11's extraneous value 1 no longer appears.
- **Optional 4 (Example 3 heads-up): done.** The tnote adds "the extraneous value 5 here is quiz item 4's answer; it is the TE's own example, so it is printed as is." ✔
- **Optional 5 (quiz key): done.** The word diff shows one change, in item 4's taught-by line: "{+with Example 3's extraneous-solution check,+}". ✔
  - No questions, choices or points changed, and the quiz is still 2 pages.
- **Nothing else changed.** ✔
  - The only student change is page 6's 6b. The rest is line reflow.
  - Page 6 fits.

**Verdict: CLEARED.** The 4-5 packet, teacher copy and quiz are print-ready.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Robert's Dec 5 (12:26 AM) long-packet rule: a packet over 4 pages is faded but keeps its original 6 student pages, nothing else is cut, and the checker runs with --max-pages 6. Only the pages that introduce a sentence end with it in italic quotes (no label); page 6 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_4-5_fast.tex (rebuilt a2_4-5_fast.pdf, a2_4-5_fast_teacher.pdf); a2_4-5_threereads_p13.tex + _key.tex (rebuilt PDFs). TE: a2_4-5_TE.tex (read only).

**Anchor:** Example 2 (work-rate table, equation, multiply by the common denominator, check) and Example 3 (domain, multiply, divide out, solve, check).

**Changes:** Try It 2 loses the 'Faster pipe / Rates / Equation / Multiply' frames and the 'More than 12 hours?' check (work box; the slower pipe's hours kept). Try It 3 loses the 'Domain / Multiply / Without fractions / Solve' frames (solution kept). Example 4 A and B: the 'Domain / Multiply all terms by / Without fractions' rows (Example 3's moves) become one cue line each with red work; the solve and check rows stay. Try It 4 loses the 'Domain / Multiply by' and 'Solutions before checking' lines (extraneous and solution kept). Practice 1-5 lose their rate, programs-per-minute, factor, domain, without-fractions and 'less than 5 hours?' frames (MC choices kept). Practice 6 is unchanged.

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "Multiplying both sides by a common denominator clears the fractions." (page 1, Explore); "A work-rate is the part of the job done in 1 hour; when people work together, their rates add." (page 2, Example 2); "An extraneous solution makes a denominator 0, so I check every answer against the domain." (page 3, Example 3); "I factor every denominator first, then find the domain before I solve." (page 4, Example 4). Page 6: "Say it:" with all 4.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_4-5_threereads_p13.tex + _key.tex):** Step 1's '1/(2 - 2) = 1/_, which is _' and '2/(-6 + 6) = 2/_' frames become two answer lines; Step 2's method cue '(multiply both sides by 4(x + 1))' and its 'Without fractions' blank (packet Examples 3 and 4) are cut (x = _ kept). Step 3, the three reads, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph (key margins + \enlargethispage to stay 1 page). Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile --max-pages 6: ok true, 6 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 11 pages (tools/build_teacher_pdf.py 4-5). Rendered (/workspace/a2_4-5_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/4-5_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 4-5 entries as of Dec 2).
