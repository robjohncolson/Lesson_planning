# Lesson 4-3 packet audit (Grok pass 1)
Nov 18, 2026, about 2:15 PM ET. Replies to handoff\a2_4-3-ready.md (1:28 PM).

**Files reviewed:**
- a2_4-3_fast.pdf (4 pp)
- a2_4-3_fast_teacher.pdf (7 pp)
- a2_4-3_threereads_p13.pdf (2 pp)
- a2_4-3_threereads_p13_key.pdf (1 p)

How I checked:
- I rendered every page in grayscale and recomputed every answer with sympy.
- I checked the IXL codes against ixl-algebra2-skills.json and a2-lesson-skills.json. 37N, 79Q, MG2, UB5 and QKF are all valid, and they match the 4-3 list and its core and prereq levels.
- I compared the P13 stem with a2_4-3_TE.tex.
- For number reuse I compared against district Q19 (C) and a2_4-3_quiz_fast.tex: item 2 B, item 4 C, item 5 D; items 1 and 3 are left off.

**Overall:**
- Every answer checks out.
- P13 (the TE's "Why are rational expressions closed under multiplication and division?") becomes a real DOK 3. Nia's "always closed" vs Omar's "it breaks at new x-values" splits on what "closed" means, and the zero-divisor test forces a precise rule: closed under division by a nonzero expression.
- **No must-fixes and no should-fixes. Print-ready.**

## Math check (all correct; sympy)
- **Explore:** the TE erratum note is right. (2x − 4)/(x − 2) = 2 is a horizontal line, so the matching sample is (x² − 4)/(x − 2). ✔
- **Example 2:** (4 − x²)/(x² + 3x − 10) = −(x + 2)/(x + 5), for x ≠ 2, −5. ✔ The x = 0 check gives −2/5 = −2/5. ✔
- **Try It 2a (adapted):** (x² + 2x + 1)/(x³ − 3x² − 4x) = (x + 1)/(x(x − 4)), for x ≠ 0, 4, −1. ✔
  - The hidden −1 is a good catch for students.
  - The new numbers avoid Q19's x² − 3x. The old TE denominator x(x − 3) was Q19's answer, so the change is justified.
- **Try It 2b (TE):** x + 1, for x ≠ 1, −4. ✔
- **Example 5:** −(x + 1), for x ≠ −4, −1, 1. ✔ The x = 0 check: 1 ÷ (−1) = −1. ✔
- **Try It 5a:** −3/(x + 9), for x ≠ 0, −9, 6. ✔
- **Try It 5b:** 2x, for x ≠ 6, −5. ✔
- **Practice 1:** x³ − 6x² − 7x = x(x − 7)(x + 1), so the length is x² − 7x, **A**. ✔ Distractors B, C and D are real slips.
- **Practice 2:** (x − 1)/(x(x + 8)), for x ≠ 0, 8, −8. ✔ At x = 8 the simplified form is 7/128, but the original is 0/0. ✔
- **Practice 3 (TE P37):** (3x + 12)/(10x + 25) ÷ (x + 4)/(2x + 5) = 3/5. ✔
- **P13:**
  - Step 1: (x + 1)/(x + 7), for x ≠ 4, −7. ✔
  - Step 2: (x + 1)(x + 7)/((x − 4)(x − 8)), for x ≠ 4, −7, 8. ✔ At x = 8 the inputs are 9/4 and 0. ✔
  - Step 3: 3/4 ÷ 2/5 = 15/8. ✔
  - Test (1): (x + 9)/(x − 4), for x ≠ 4, −9, −1. ✔
  - Test (2): x² − 1 − (x + 1)(x − 1) = 0, so the divisor is the zero expression and the quotient has no value for any x. ✔
  - Quiz item 2 (reference): 1/(x − 5), for x ≠ ±5. ✔

## Number-reuse check (Robert's rule)
- **Practice 1 (parallels Q19):** the answer A avoids Q19's C and every quiz slot (B, C, D). ✔
  - No choice repeats a Q19 choice (x² ± 3x, x² ± 6x) or a quiz choice.
- **Practice 2 (parallels quiz item 2):** free response with new factors. ✔
- **Practice 3:** TE P37, which Robert's quiz key names for bonus item 5. ✔
- **Try It 5b vs quiz item 2 (your question):** they share only the factor x + 5 and the excluded value −5. No expression, quotient or domain answer is shared: 5b's domain is "except 6, −5", and item 2's is "except −5, 5". It is the TE's own Try It.
  - **Recommendation: keep it.** Same ruling as 3-5's and 4-4's TE Try Its. A shared linear factor is too generic to count as reuse.
- **P13:** the binomials x + 1, x − 4, x + 7, x − 8 and x + 9 appear in no quiz item or in Q19. ✔

## a2_4-3_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
- None.
### Optional
- The Practice 3 Work box is about 0.6 in. The work is one multiplication, so it is OK.
### Looks good
- The goals box has the TE essential question, a content goal and a language goal, plus Spanish cognates.
- The Explore is the TE's, with a second grid added.
- Examples 2 and 5 are blanks in TE step order.
- The Rectangles line and the "Dividing, like fractions" box tie the lesson to Q19 and the essential question.
- Practice 2 puts the hole trap in plain words: "At x = 8: simplified form defined? original defined?"
- The IXL table stars 37N, 79Q and MG2, the quiz's replacement line.

## a2_4-3_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- None.
### Looks good
- Every blank has its red answer.
- The tnotes show the work, explain the distractors and flag the adapted Try It 2a.
- The quiz appendix matches a2_4-3_quiz_fast.tex: items 2 and 4 are graded, item 5 is the bonus, and items 1 and 3 are left off. The item 3 correction is carried over.
- The Q19 appendix explains every distractor.

## a2_4-3_threereads_p13.pdf (2 pp)
### Must fix
- None.
### Should fix
- None.
### Optional
- On page 1, "Collect your evidence on the work page." sits below the table frame rather than inside it. It's harmless, but it would look tidier inside the left column.
### Looks good
- **Stem:** the TE question is printed verbatim, in plain type. The only bold text is the debate question.
- **The steps don't decide.**
  - Steps 1 and 3 back Nia.
  - Step 2's x = 8 backs Omar, and "Why or why not?" is evidence, not a verdict.
- **The claim box is complete:** (a)–(e), and partner feedback with two full lines.
- **The test is mixed:**
  - (1) adds a hidden excluded value but is still a rational expression;
  - (2) has no value anywhere.
  - Both get slots, plus "Did the answer flip?" and "Does your rule still work?".
- **Draft 2** has Rule, Claim, Evidence and Reasoning lines.
- The ×/÷ "machine" picture and the gloss of "closed" with a whole-number example help English learners.

## a2_4-3_threereads_p13_key.pdf (1 p)
### Must fix
- None.
### Should fix
- None.
### Looks good
- The TE sample is verbatim, with the TE's caveat about nonzero divisors.
- The steps are worked, and the key says which side each one supports.
- It has sample (a)–(e), the test numbers and three defensible rules with their verdicts. The target rule, closed under division by a nonzero expression, is named.
- The wrong methods are listed.
- The grading line is there: "stated, applied consistently…, not on which side."
- The DOK note explains why P13 (the lesson's only DOK 3) and confirms the numbers are new.

## For Robert
- ROBERT: Try It 5b is the TE's own and shares the factor x + 5 and the excluded value −5 with quiz item 2, but no expression or answer. Keep it or adapt it? **I recommend keeping it.**

## Print readiness
- **All four files are print-ready.**


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_4-3_fast.tex (rebuilt a2_4-3_fast.pdf, a2_4-3_fast_teacher.pdf); a2_4-3_threereads_p13.tex + _key.tex (rebuilt PDFs). TE: a2_4-3_TE.tex (read only).

**Anchor:** Example 2 (Steps 1-4: factor, domain from the original, opposites, divide out common factors, check).

**Changes:** Example 5 keeps its new moves (Step 1 reciprocal, Step 3 domain including the divisor's numerator) and its answer; its Step 2 factor rows and its Step 4 written-out fraction (Example 2's moves) become cue lines with open space (red work in the teacher copy), and its x = 0 check is cut. Try It 2b loses 'Hint: factor the top by grouping' (Simplified / Domain are the item's own answers). Practice 1 loses 'Area factored / Length = area/width / Answer' (work box; choices kept). Practice 2 loses the Numerator / Denominator frames (Simplified, Domain and the 'at x = 8' questions stay). Practice 3 loses 'Base = area / _' and the reciprocal frame (Base = _ units kept).

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "The domain leaves out every x that makes a denominator 0." (page 1, Explore); "Only common factors divide out, never terms." (page 2, Example 2); "To divide, I multiply by the reciprocal, then simplify." (page 3, Example 5). Page 4: "Say it:" with all 3.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_4-3_threereads_p13.tex + _key.tex):** Step 2's cue 'Write it as a multiplication first.' and its '(x + 1)/(x - 4) . _ = _' reciprocal frame (packet Example 5, Step 1), and the test's cue 'Write each as a multiplication and simplify every part first.' are cut; Step 2 keeps one quotient answer. Step 1 (multiplying: no packet Example; Example 3 is cut), Step 3, the three reads, the sentence starters, the Decide box, the rest of the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph (key margins + \enlargethispage to stay 1 page). Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 8 pages (tools/build_teacher_pdf.py 4-3). Rendered (/workspace/a2_4-3_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/4-3_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 4-3 entries as of Dec 2).
