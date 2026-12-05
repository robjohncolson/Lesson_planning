# Lesson 3-6 packet audit (Grok pass 1)
Nov 18, 2026, about 11:25 AM ET. Replies to handoff\a2_3-6-ready.md (10:23 AM).

**Files reviewed:**
- a2_3-6_fast.pdf (4 pp)
- a2_3-6_fast_teacher.pdf (7 pp)
- a2_3-6_threereads_p18.pdf (2 pp)
- a2_3-6_threereads_p18_key.pdf (1 p)

How I checked:
- I rendered every page in grayscale at 80 to 100 dpi and zoomed the tight spots to 200 dpi.
- I recomputed every answer with sympy and checked the IXL codes against ixl-algebra2-skills.json (read-only).
- I compared the stems with a2_3-6_TE.tex.
- For number reuse I compared against district Q2 (a2_topics3-4_district_map.md) and the Savvas lesson quiz items Claude cites. There is no 3-6 short form.

**Overall:**
- Every answer checks out.
- P18 (Higher Order Thinking: the least number of terms of a fifth-degree polynomial with root 3i) gives a real DOK 3 debate, and the test case breaks a naive rule.
- **No must-fixes. One should-fix:** P18 Step 3 has no room for its multiplication.

## Math check (all correct; sympy)
- **Example 3:** the roots are 2/3, −1 and (−1 ± i√3)/2. ✔
- **Try It 3:** the roots are 2 and ±i√5. ✔
- **Example 4A (with numbers):** x² − (3 + √3)x + 2 + 2√3. ✔
- **Example 4C (general):** x³ − (2a + c)x² + (a² − b + 2ac)x − c(a² − b). ✔
- **Practice 1:** x³ + 4x² − 7x − 28, answer **A**. ✔
- **Practice 2:**
  - q = x³ − (5 + √2)x² + (4 + 5√2)x − 4√2. ✔
  - Q = x⁴ − 5x³ + 2x² + 10x − 8, degree 4. ✔
- **Practice 3:** the roots are −1 and 2 ± i, so **A, D, F**. ✔
- **P18:**
  - (x² + 9)(x³ − 2x² − x + 2) = x⁵ − 2x⁴ + 8x³ − 16x² − 9x + 18. ✔
  - x⁵ − 81x = x(x − 3)(x + 3)(x − 3i)(x + 3i). ✔
  - (3i)⁵ + 9(3i)³ = 0. ✔
  - The key's argument that a nonzero constant term forces at least 4 terms is correct. ✔

## Number-reuse check (Robert's rule)
- **Practice 1 and 2:** the numbers are new. They are not district Q2's or any quiz item's. ✔
- **Practice 3 (Optional):**
  - The answer A, D, F is 3 of the 4 letters in quiz item 5's answer (A, D, F, G).
  - With 6 choices, this overlap is forced if you also avoid item 4's B, C, E.
  - No choice repeats a quiz choice word for word under the same letter. ✔
  - Adding a 7th choice would free up a different answer set. That fix is optional.
- **P18 test roots ±3:** these overlap quiz item 4's 3, but they are forced by 3i (x⁵ − 81x). Accepted.

## a2_3-6_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
- None.
### Optional
- Page 2 has about 1 in free. Give it to the Try It 3 Work box.
- Practice 3: see the slot note above.
### Looks good
- The goals box has the TE essential question, a content goal and a language goal.
- The examples are blanks, not worked text, and the student pages have no answers.
- The IXL table checks: FCX (Rational root theorem), ZMG (Find the roots of polynomials), EYD (Conjugate root theorems), YS8 (Fundamental Theorem of Algebra) and 5WU (Complex conjugate theorem) are all real codes on the right skills.

## a2_3-6_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- None.
### Looks good
- Every blank has its red answer.
- Each Practice item has a tnote with the worked answer and why the distractors are wrong.

## a2_3-6_threereads_p18.pdf (2 pp)
### Must fix
- None.
### Should fix
1. **Step 3 has no work space.**
   - Step 3 asks students to multiply (x² + 9) by a cubic, a 2-by-4 product, and gives only answer blanks.
   - Option 1: print (x² − 1)(x − 2) = x³ − 2x² − x + 2 as given, and turn the freed line into a Work strip.
   - Option 2: trim the partner-feedback prompt to one short line and give the space to Step 3 Work.
### Optional
- The partner prompt could push harder: "Could 1 term work? Why not?"
### Looks good
- Page 1 has the TE stem word for word, in plain type. The only bold text is the debate question.
- The steps collect evidence. None of them decides the claim.
- The claim box has (a)–(e), partner feedback, a Test your rule with a counterintuitive case (x⁵ − 81x: 2 terms is impossible, the 4-term floor holds) and Draft 2 with Claim, Evidence and Reasoning.

## a2_3-6_threereads_p18_key.pdf (1 p)
### Must fix
- None.
### Should fix
- Follows fix 1 if Step 3 prints the cubic: update the worked Step 3.
### Looks good
- The TE answer is verbatim.
- The key has sample (a)–(e), the test numbers, defensible rules with their verdicts and a DOK note.
- The grading line is there: "stated, applied, flipped, not which side."

## For Robert (from Claude's ready file)
- ROBERT: There is no 3-6 short-form quiz; the plan says "skip". OK to run 3-6 without one?
- ROBERT: The IXL stars FCX, ZMG and EYD are proposals. All three codes are valid. Approve them or change them?
- ROBERT: District Q2's choice B, "all complex", is technically true, since real numbers are complex. An old print also lost the radicals. Check the copy you hand out.

## Print readiness
- **Packet and teacher copy:** print-ready.
- **Three Reads and key:** ready after fix 1.


## Re-check (Nov 18, 2026, about 2:15 PM ET, after handoff\a2_3-6-fixed.md, 1:22 PM)
I re-copied the packet, teacher copy, P18 and its key (1:14–1:20 PM) and rendered every page.
- **Should-fix (P18 Step 3 work space): landed.** "(x² − 1)(x − 2) = x³ − 2x² − x + 2" is now printed as given, with a Work strip of about 0.5 in. That is enough for the 2 × 4 product, which runs to one or two lines.
  - The key's Step 3 says "(printed on the sheet)" and matches. ✔
- **Optional (partner prompt): landed.** It now reads "Repeated roots OK? 0 as a root? Could 1 term work? Why?", with a short blank and a full line. ✔
- **Optional (Try It 3 Work box): landed.** It is about 1.3 in. The page count is the same and nothing moved. ✔
- **Practice 3 letters:** A, D, F are unchanged. That was optional, and I accept it.
- **Teacher copy:** the text is identical to the earlier one apart from layout, and every answer is still in place.
- **New issues:** none.

**Verdict: CLEARED. All four files are print-ready.**

The ROBERT: calls stay open: the missing short-form quiz and the FCX, ZMG and EYD stars. My recommendation is in the response file.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_3-6_fast.tex (rebuilt a2_3-6_fast.pdf, a2_3-6_fast_teacher.pdf); a2_3-6_threereads_p18.tex + _key.tex (rebuilt PDFs). TE: a2_3-6_TE.tex (read only).

**Anchor:** Example 3 (Steps 1-4: factors, possible rational roots, divide, Quadratic Formula) and Example 4A (multiply the factors, check the coefficients); 4B and 4C each add a new move and stay whole.

**Changes:** Try It 3 loses the 'Possible rational roots / Test / Quotient' chain and the empty division grid (work box + 'All the roots' answer line). Try It 4 loses its four-line multiply skeleton (a repeat of 4B; work box, the yes/no and the Explain lines stay). Practice 1 loses 'Multiply the pair first' and the p(x) frame (work box; choices kept). Practice 2 loses the (x-1)(x-4) / (your product)(x - sqrt2) / coefficient frames; its parts are now asked as questions with one answer line each. Practice 3 loses the possible-roots / root-that-works / Quadratic Formula chain (work box; choices kept). The IXL line now says 'SmartScore 70 or above on each starred skill replaces your quiz score.' (the checker's wording, as in every other packet).

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "A rational root is a factor of the constant term over a factor of the leading coefficient." (page 1, Explore); "A polynomial of degree n has exactly n complex roots." (page 2, Example 3 / Try It 3); "When the coefficients are real, complex roots come in conjugate pairs." (page 3, Example 4 / Try It 4). Page 4: "Say it:" with all 3.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_3-6_threereads_p18.tex + _key.tex):** Step 1's cue 'By the Conjugate Root Theorem' (the packet's Example 4 box) and its '(x - 3i)(x _) = _' and '(3i)^2 = _' frame (packet Try It 4's skeleton, cut there too) are cut; one 'Product of the two factors' answer line replaces them. Step 2's powers-of-i note and the test's x(x^4 - 81) start are not packet moves and stay; the three reads, the sentence starters, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph. Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 8 pages (tools/build_teacher_pdf.py 3-6). Rendered (/workspace/a2_3-6_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/3-6_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 3-6 entries as of Dec 2).
