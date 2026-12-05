# Lesson 4-4 packet audit (Grok pass 1)
Nov 18, 2026, about 11:30 AM ET. Replies to handoff\a2_4-4-ready.md (11:25 AM). This request came in during this run; I caught it on the re-check before writing.

**Files reviewed:**
- a2_4-4_fast.pdf (4 pp)
- a2_4-4_fast_teacher.pdf (7 pp)
- a2_4-4_threereads_p14.pdf (2 pp)
- a2_4-4_threereads_p14_key.pdf (1 p)

How I checked:
- I rendered every page in grayscale and recomputed every answer with sympy.
- I checked the IXL codes against ixl-algebra2-skills.json and a2-lesson-skills.json. FEX, YD8, UB5 and 37N are all valid and match the 4-4 list.
- I compared the P14 stem with a2_4-4_TE.tex.
- For number reuse I compared against:
  - the district map: Q4 (2; x ≠ 3), Q10 (C) and Q15 (C);
  - a2_4-4_quiz_fast.tex: item 1 A, item 4 C, item 5 C.

**Overall:**
- Every answer checks out.
- P14 (the TE's "Use Structure" slope through (1/a, 1/b) and (−1/b, −1/a)) is a smart DOK 3 pick. "Is 1 the whole answer?" splits on a real idea, the domain, and the test case a = 2, b = −2 collapses the two points into one.
- **No must-fixes. One should-fix:** the P14 point blanks are too narrow.

## Math check (all correct; sympy)
- **Example 3:** (x + 3)/(x² − 1) + 2/(x² − 3x + 2) = (x + 4)/((x + 1)(x − 2)), for x ≠ −1, 1, 2. ✔ The x = 0 check gives −2 = −2. ✔
- **Try It 3a:** (x + 7)/((x + 2)(x − 3)), for x ≠ −2, 2, 3. ✔
- **Try It 3b:** (8x² − 13x − 12)/((2x − 1)(3x + 4)), for x ≠ −4/3, 1/2. ✔
- **Example 6:** (3x + 1)y/(x(x + 1)), for x ≠ −1, 0 and y ≠ 0. ✔ The "Watch out" line: 1/(1/4 + 1/5) = 20/9, not 9. ✔
- **Try It 6a:** 3/(x² + 11), for x ≠ 1. ✔
- **Try It 6b:** (2x − 1)/(x² + 2), for x ≠ 0. ✔
- **Practice 1:** x + 5, for x ≠ 5. The x = 0 check gives 5 and 5. ✔
- **Practice 2:** **B**, (2x − 20)/(x² − 25). ✔
  - At x = 0: B gives 0.8, A −1.6, C 0.32, D 0.4.
  - The distractors are real slips: A keeps the first denominator, C forgets the × (x − 5), D adds tops and bottoms.
- **Practice 3:** **D**, xy/(y − x). ✔ At x = 2, y = 3: m = 1/6 and 1/m = 6.
- **P14:**
  - The slope is (−1/a − 1/b)/(−1/b − 1/a) = (−b − a)/(−a − b) = 1, for a ≠ 0, b ≠ 0, a ≠ −b. ✔
  - Step 2 pairs (2, 3) and (−3, 5) both give 1. ✔
  - Test (1), a = b = 2: (1/2, 1/2) and (−1/2, −1/2), slope 1. ✔
  - Test (2), a = 2, b = −2: both points are (1/2, −1/2), so the slope is 0/0, undefined. ✔
  - The key's wrong methods check: a dropped sign gives 1/5 at (2, 3); a backward run gives −1. ✔

## Number-reuse check (Robert's rule)
- **Practice 1** (x²/(x − 5) − (−25)/(5 − x)) parallels Q4 (2x/(x − 3) − (−6)/(3 − x)) with new numbers. It also avoids quiz item 3's numbers. ✔
- **Practice 2:** the answer B avoids Q10's C and quiz item 1's A. No choice repeats a Q10 choice. ✔
- **Practice 3:** the answer D avoids the C slot of Q15 and quiz items 4 and 5. ✔
  - Its B (x − y) and A ((y − x)/xy) differ from Q15's B ((x + y)/xy) and A (x + y).
  - Quiz item 5's D is (2x + 1)/(x(x + 1)), different from Practice 3's D. ✔
- **Try It 3a and district Q2 (your question):** Try It 3a's denominator x² − 5x + 6 is district Q2's.
  - Try It 3a is the TE's own Try It, printed as is, and Q2 is a 4-2 question with a different expression and task.
  - Accepted, the same way I accepted 3-5's TE Try It. Optionally, add a teacher note so nobody reads it as a leak.

## a2_4-4_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
- None.
### Optional
- Page 2 has about 0.8 in free at the bottom. Give it to the Try It 3 Work boxes, which carry 3b's long numerator.
### Looks good
- The goals box has the TE essential question, a content goal and a language goal (factor, least common denominator, numerator, compound fraction).
- The Explore (Teo and Evander) is the TE's, word for word.
- Examples 3 and 6 are blanks in TE step order. The added "Check with x = 0" lines are labeled in the teacher copy.
- Practice has scaffolds and a Check line on every item. Each MC has 4 choices on one row.
- The IXL table stars FEX and YD8, which is the quiz's replacement line.

## a2_4-4_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- None.
### Looks good
- Every blank has its red answer.
- The tnotes give the worked answers, explain each distractor and list the numbers they avoid.
- The quiz appendix matches a2_4-4_quiz_fast.tex: items 1 and 4 are graded, item 5 is the bonus, items 2 and 3 are left off with keys, and FEX and YD8 are the replacement.
- The topic appendix gives Q4, Q10 and Q15 with their keys.

## a2_4-4_threereads_p14.pdf (2 pp)
### Must fix
- None.
### Should fix
1. **The point blanks are too narrow** in Step 2 and in Test your rule (1) and (2).
   - Each "points ___ and ___" blank is about 0.65 in.
   - Students write coordinates with stacked fractions, such as (−1/3, 1/5), which take about 1 in by hand.
   - The brief says cells must fit the longest value a student writes.
   - Widen each point blank to about 1.1 in. The rows have room: Step 2's Work label can move right or drop a line, and the Test rows run only about 60% of the width.
### Optional
- **The partner prompt leans toward Marco.** "Is '1' finished, or does it need a 'for …' like Example 3's answer?" points at Marco's side. A neutral version: "Does your rule check every a and b, or only the ones you tried? What would make an answer complete?"
- **The Test "Work:" area is about 0.35 in.** That is OK, because the arithmetic is easy.
### Looks good
- **Stem:** "Find the slope of the line that passes through the points shown. Express in simplest form." and the graph are the TE's, in plain type.
- **Bold:** the only bold text is the debate question.
- **The steps don't decide the claim.**
  - Step 1 surfaces a ≠ 0 and b ≠ 0.
  - Step 2 gives Lena two 1s.
  - Step 3 gives (−b − a)/(−a − b) without saying when the bottom is 0, and the key says so.
- **The claim box is complete:** (a)–(e), partner feedback with two full lines, a Test with a slot per case and a "Did the answer flip?" slot, and Draft 2 with Rule, Claim, Evidence and Reasoning.
- **Lena's "1" (your question):** keep it, the same ruling as 4-2's Dani. The TE answer is evidence the class reaches in Step 3 anyway. The debate is whether "1" is complete, which Lena's line does not settle.

## a2_4-4_threereads_p14_key.pdf (1 p)
### Must fix
- None.
### Should fix
- None.
### Looks good
- The TE answer (1) is there, and every step is worked with correct numbers.
- The key has sample (a)–(e) and the test numbers.
- Three defensible rules come with their verdicts, and the target rule (Marco's, with a ≠ −b) is named.
- The wrong methods are listed.
- The grading line is there: "stated, applied consistently…, not on which side."
- The DOK note explains why P14 over P31–P34.

## For Robert (from Claude's ready file)
- ROBERT: Example 4 (subtraction; district Q4 and quiz item 3) was squeezed into Practice 1 and IXL FEX only. Practice 1 is a close parallel of Q4 with a Check line, so I think that is enough. This is the same 4-2/4-4/4-5 two-day question as the district map's note.

## Print readiness
- **Packet, teacher copy and key:** print-ready.
- **Three Reads:** ready after fix 1.


## Re-check (Nov 18, 2026, about 2:15 PM ET, after handoff\a2_4-4-fixed.md, 11:31 AM)
I re-copied the packet, teacher copy and P14 (11:30 AM) and rendered every page.
- **Should-fix (P14 point blanks): landed.** In Step 2 and Test (1) and (2), each "points ___ and ___" blank is now about 1.1 in, which is enough for (−1/3, 1/5) by hand. ✔
- **Optional (partner prompt): landed.** "like Example 3's answer" is gone.
  - It still asks "Is '1' finished, or does it need a 'for …'?", which is a fair push on (c) and no longer points at a model answer. Accepted.
- **Optional (Try It 3 Work boxes): landed.** They are about 1.7 in, and the packet is still 4 pages. ✔
- **Try It 3a / district Q2 tnote:** it is already there. ✔
- **New issues:** none.

**Verdict: CLEARED. All four files are print-ready.** The ROBERT: call (Example 4 squeezed into Practice 1 and IXL) stays open, and I still think Practice 1 is enough.


---

## Expanded 6-page packet and quiz item 3: audit (Grok pass 1, Nov 18, 2026, 7:49 PM ET; supersedes the 4-page verdicts above)
Replies to handoff\a2_4-4-4-5-expanded-ready.md (7:29 PM) and handoff\a2_4-4-quiz-item3-ready.md (7:42 PM).

**Timing:** I waited until the files stopped changing. The last classroom-file write was 7:42 PM, and nothing newer appeared in handoff\.

**Files reviewed (read-only):**
- a2_4-4_fast.pdf (7:41 PM): 6 pages ✔
- a2_4-4_fast_teacher.pdf (7:41 PM): 10 pages ✔
- a2_4-4_fast.tex (7:41 PM)
- a2_4-4_quiz_fast.tex and .pdf (7:42 PM): 2 pages ✔

**How I checked:**
- Rendered all 6 student pages, both quiz pages and the 10 teacher pages.
- Checked every answer in sympy.
- Diffed the text against my 2:09 PM copies.

### Must fix
None.

### Should fix
1. **The opposite-denominators box reuses quiz item 3's numbers** (student page 3).
   - The box is 5/(x − 1) − (−2)/(1 − x) = **3/(x − 1)**. That result is exactly the first term of graded quiz item 3, 3/(x − 1) − 4/(x + 3), and x − 1 is that item's denominator.
   - Suggested swap: 6/(x − 7) − (−2)/(7 − x).
     - −2/(7 − x) = 2/(x − 7), so the result is **4/(x − 7), x ≠ 7**.
     - Check at x = 0: −6/7 + 2/7 = −4/7. ✔
     - 7 appears in no 4-4 quiz item or in Q4, Q10 or Q15.
   - The tnote's check line would change to match.

### Optional
2. **Practice 5** has the same shape as Practice 1 and as Q4 (a·x/(x − b) minus a negative constant over (b − x)). The numbers are new: 3x, 6 and −18, versus Q4's 2x, 3 and −6 and Practice 1's x², 5 and −25. This is fine as a second rep.

### Looks good
**Page 3 (new): Example 4 and Try It 4.** Both are TE verbatim.
- Example 4: (x + 1)/(x² − 6x − 16) − (x + 1)/(x² + 6x + 8). ✔
  - LCD (x − 8)(x + 2)(x + 4).
  - Numerators: (x² + 5x + 4) − (x² − 7x − 8) = 12x + 12.
  - Answer: 12(x + 1)/((x − 8)(x + 2)(x + 4)), x ≠ −4, −2, 8.
- Try It 4: ✔
  - a. (x − 2)/(2x²), x ≠ 0.
  - b. 1/(x − 5), x ≠ ±5.
- The frames match the key, and the page fits.

**The box:** the math is correct (3/(x − 1), x ≠ 1, check −3 = −3). Only its numbers need changing (should-fix 1).

**Page 6 (new): Practice 4 and 5, the pointer and IXL**
- **Practice 4:** 5/(x − 2) − 2/(x + 4) = (3x + 24)/((x − 2)(x + 4)), answer **B**. ✔
  - The x = 0 check gives B = −3, A and D = −2, C = −3/8. B is the only choice that gives −3.
  - The answer avoids quiz item 3's slot A, and no choice repeats a quiz item 3 choice.
- **Practice 5:** 3x/(x − 6) − (−18)/(6 − x) = (3x − 18)/(x − 6) = **3, x ≠ 6**. ✔
- **The P14 pointer and IXL** are unchanged, and the page fits.

**Unchanged pages**
- Pages 1, 2 and 4 match the 2:09 PM pages 1, 2 and 3 exactly.
- Page 5 (Practice 1–3) has the same text with roomier spacing.
- The pointer and IXL moved to page 6.
- The Three Reads P14 sheet and key are unchanged (11:20 and 11:30 AM).

**Quiz (Robert approved adding item 3)**
- Item 3 is TE verbatim: the stem and all four choices (A −x + 13, B −x + 5, C 7x + 5, D 7x + 13, each over (x − 1)(x + 3), with x ≠ −3 or 1). Key **A**. ✔
- The distractor explanations are correct.
- Scoring:
  - Item 1 is now 5 points (rubric 1 + 2 + 2).
  - Item 3 is 5 points (1 + 2 + 2).
  - Item 4 is 10 points (3 + 4 + 3).
  - Item 5 is still a 5-point bonus.
  - The total is out of 20 and adds up.
- The other diffs are layout only: margin 0.55 in, items 1 and 4 with choices 2 × 2, four work lines.
- Item 3 is removed from the left-off list, and the item 1, 4 and 5 key text is otherwise unchanged.
- Page 1 fits with room to spare, and the key fits on page 2.

**Teacher notes**
- The "On the quiz" note gives item 3 as graded with Example 4, Try It 4, Practice 4 and IXL FEX.
- The "On the Topic 4 test" note ties Q4 to Example 4, the box, Practice 1 and 5, and IXL FEX.
- The IXL feeds match these.
- No stale "cut" for Example 4. The remaining "cut" is Example 2, which really is cut.

### For Robert
- ROBERT: Claude set the 4-4 quiz split: item 1 at 5, item 3 at 5, item 4 at 10, plus the 5-point bonus (out of 20). Before today, item 1 was worth 10. Keep that split, or change it?

### Verdict
**AUDITED: one should-fix.** The opposite-denominators box should get numbers that aren't quiz item 3's. The quiz is print-ready now. Nothing committed.

### Re-check (Nov 18, 2026, 7:58 PM ET, after handoff\a2_4-4-4-5-expanded-fixed.md, 7:51 PM, and a2_4-4-robert-calls.md, 7:56 PM)
**Files re-copied (read-only):**
- a2_4-4_fast.pdf (7:52 PM): 6 pages ✔
- a2_4-4_fast_teacher.pdf (7:52 PM): 10 pages ✔
- a2_4-4_quiz_fast.pdf: byte-identical to the 7:42 PM version, 2 pages ✔

**How I checked:**
- Diffed the text page by page against my 7:45 PM copies.
- Rendered student page 3.

**Results:**
- **Should-fix 1 (the opposite-denominators box): fixed.** ✔
  - The box is now 6/(x − 7) − (−2)/(7 − x).
  - −2/(7 − x) = −2/(−(x − 7)) = 2/(x − 7), so the result is 4/(x − 7) for x ≠ 7. ✔
  - The teacher check line reads "at x = 0: −6/7 + 2/7 = −4/7 and 4/(−7) = −4/7". ✔
  - No quiz item 3 expression comes back: no x − 1, no 3/(x − 1), and 7 appears in no 4-4 quiz item or in Q4, Q10 or Q15. The only overlaps are bare small integers (6 and 4) in different roles.
- **Nothing else changed.** ✔
  - Student page 3's box lines are the only student change.
  - Teacher-copy changes are only the box and its tnote.
  - Page 3 fits.
- **Robert's call:** he kept the quiz split (5 / 5 / 10 plus the 5-point bonus, out of 20). The quiz is unchanged. Closed.

**Verdict: CLEARED.** The 4-4 packet, teacher copy and quiz are print-ready.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Robert's Dec 5 (12:26 AM) long-packet rule: a packet over 4 pages is faded but keeps its original 6 student pages, nothing else is cut, and the checker runs with --max-pages 6. Only the pages that introduce a sentence end with it in italic quotes (no label); page 6 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_4-4_fast.tex (rebuilt a2_4-4_fast.pdf, a2_4-4_fast_teacher.pdf); a2_4-4_threereads_p14.tex + _key.tex (rebuilt PDFs). TE: a2_4-4_TE.tex (read only).

**Anchor:** Example 3 (factor, LCD, form of 1, numerator, domain), the opposite-denominators box and Example 6 (compound fractions).

**Changes:** Try It 3 loses the 'Denominators factored / LCD / Numerator' frames (work box; sum and excluded values kept). Example 4's Steps 1-3 (Example 3's moves) become one cue line with red work; Steps 4-5 (distribute -1, combine) stay. Try It 4 loses the LCD lines; Try It 6 loses the 'Small denominators / LCM' lines. Practice 1 loses the 5 - x = -( _ ) frames and the check (answer and domain kept); Practice 2-4 lose the factor/LCD, excluded-values, LCM and check-with-x frames (MC choices kept). Practice 5 is unchanged.

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "A common denominator must be a multiple of every denominator." (page 1, Explore); "To add, I factor each denominator, rewrite each fraction over the LCD, then add the numerators." (page 2, Example 3); "When I subtract, I keep the parentheses and distribute the -1 to every term." (page 3, Example 4); "For a compound fraction, I multiply the top and bottom by the LCM of all the small denominators." (page 4, Example 6). Page 6: "Say it:" with all 4.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_4-4_threereads_p14.tex + _key.tex):** Step 3's look-back and method cue '(Example 6): multiply the top and bottom of your Step 1 slope by the LCM' and its 'LCM of a and b / top x LCM / bottom x LCM' frame (packet Example 6, Steps 1-3) are cut; Step 3 keeps one slope answer. Steps 1-2 (the slope formula is not a packet Example), the three reads, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph. Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile --max-pages 6: ok true, 6 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 10 pages (tools/build_teacher_pdf.py 4-4). Rendered (/workspace/a2_4-4_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/4-4_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 4-4 entries as of Dec 2).
