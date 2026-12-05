# Lesson 6-7 Packet Audit: Geometric Sequences and Series (Grok, Nov 19, 2026, 9:40 AM ET)

Files: a2_6-7_fast (+teacher), a2_6-7_quiz_fast, Three Reads sheet and key; Topic 6 Form A/B from a2_T6_assessment_TE.tex; targets from a2_topics5-12_target_map.md.

Result: **0 must-fix, 1 should-fix.**

## Should fix
1. **Practice 4's n = 8 is Form A item 8's answer** ("find n" for 5 + 3⅓ + ... + 640/2187: 8). It is the same role (the number of terms, which Practice 4 asks students to find and show in the Work box). Form A 8 is protected though not a target. Drop-in that keeps a₁ = 27/32 and r = 4/3: **27/32 + 9/8 + 3/2 + ... + 32,768/2,187**, so n = 11 and S = 4,017,157/69,984 ≈ **57.401**. The "sum is more than the last term" check becomes 32,768/2,187 ≈ 14.983. (n = 11 matches Form A 9's x = 11 only as a small integer in a different role. A shorter option is a last term of 8/3: n = 5, S = 781/96 ≈ 8.135.) Update the key and the teacher note.

## Optional / notes
- Practice 5's hidden n = 7 equals Form A 15's n (a working value, not the answer). It is a small integer, so noted.
- Practice 1's answer letter C is also the answer to quiz items 3B and 4 (different items). Letter only.
- Form A 8 is not a target, but Example 5A, Try It 5a and Practice 3 teach it, and the teacher note says so.
- Problem 43 moves Parts A and B to page 2 as steps, the same layout as 6-6 (see the 6-6 note).

## Math and keys
Example 1 (r = 3; r = 0.8), Try It 1 (ratios 1.189, 1.159 and 1.137, so not geometric; r = −0.5), Example 2 and Try It 2, Example 4 (2,059/243 ≈ 8.473), Try It 4 (121/2; −728/243), Example 5A (n = 10), Try It 5a (n = 11), Practice 1 to 5 (C; 1,705 and B; n = 12, so A; S = 58,975/2,592 ≈ 22.753; 607.504, so D) and quiz items 1 to 4 (B; D; 189 and C; 9, so C) all check. Problem 43: a₁ = 580/1.04⁵ ≈ $476.72; price ≈ $3,162; the shortcut gives $3,170.16.

## Reuse
Apart from the should-fix, Practice avoids quiz items 1 to 4, Form A 15 (13.573, n = 7) and Form B 8 and 15 (10; 6.751).

## Checks that passed
- **Pages:** 8/14/2/2/1 (packet / teacher / Three Reads / Three Reads key), matching STATUS.md; the key is 1 page; no day sections; no overflow seen in the page renders.
- **Three Reads (2-1):** the textbook stem is copied word for word in plain type; only the debate question is bold; the steps collect evidence for both sides and no step settles the claim; the key grades the rule and its use, not which side the student picks.
- **Pointers:** the quiz key's "taught by / rehearsed by" lines and the teacher notes name the right Examples, Try Its and Practice items.

## ROBERT
- **ROBERT:** Example 6 (loan payments) is cut, so quiz item 5 is off. Quiz item 4 has no IXL skill (already in the ready file).

## Re-check (Nov 19, 2026, 10:26 AM ET, Grok)

Result: **cleared.** 0 must-fix, 0 should-fix remaining.

- Should-fix 1 (Practice 4): **fixed** with my shorter option: 27/32 + 9/8 + 3/2 + ... + 8/3, r = 4/3, n = 5, S = 781/96 ≈ 8.135; check line 8/3 ≈ 2.667. The manager did not use n = 11 because its last term's denominator 2,187 is Form A 8's. Accepted.

**Values and files:** n = 5 and 8.135 are no Topic 6 quiz or Form answer (Form A 8 n = 8, Form B 8 n = 10, quiz item 4 n = 9, quiz 3A n = 6). Slip values in the note check. PDFs rebuilt 9:53 after the 9:50 .tex. Pages 8/14/2/2/1, unchanged; no overflow.

## 2026-12-05 — Progressive fade at the same page count (Robert's request, Dec 5 12:26 AM)
- **Feedback source:** Ms. Bonnevie's scaffold-fading levels 1-4 (Dec 2026) and the approved 2-3 / 2-4 packet adjustments.
- **Backup (before):** `school/backups/6-7_prefade_2026-12-04/`.
- **Student pages:** 8 before → 8 after (checker run with `--max-pages 8`; no Examples, Try Its or Practice cut; freed space went to bigger work boxes).
- **What changed and why:** Dec 5 progressive-fade rebuild (teacher request, same rules as 2-3 / 2-4; page count kept at 8, no cuts): Anchors: Example 1A (ratio row, recursive definition), Example 2A (pattern to the explicit definition), Example 4A (sum formula derivation) and 4B (first use of the formula), Example 5 (number of terms). Example 1B loses the repeated ratio blanks; Example 2B loses the repeated 'a_1 = __ and r = __' line. Try It 1, 2, 4 and 5 = TE prompt (Try It 5 uses the packet's own numbers, as before) + open work box + answer lines (ratio frames, a_1 / r / n lines, the cases and sigma skeletons, the expanded-form fraction blanks and the checks are gone). Practice 1-5 lose their checks and a_1 / r / n frames (answer + Why lines). Every removed line is a \tnote (teacher PDF only). Labels (Dec 5, TE numbering): the continuation headings 'Example 2: Part B' and 'Example 4: Part B' now read 'Example 2, continued' / 'Example 4, continued' (the TE has one Example 2 and one Example 4), and 'Try It 5a' reads 'Try It 5' (TE Try It 5, part a). Quoted sentences (teacher addition, not TE), language-goal words common ratio, term, geometric sequence, geometric series, recursive definition, explicit definition, sum: 1. In a geometric sequence, I multiply each term by the common ratio to get the next term.  (page 2, Example 1) 2. The explicit definition is a_n = a_1 r^(n-1).  (page 3, Example 2) 3. The sum of a finite geometric series is S_n = a_1(1 - r^n)/(1 - r).  (page 4, Example 4) 4. To find the number of terms, I set the last term equal to a_1 r^(n-1) and solve for n.  (page 6, Example 5) Pre-fade backup: school/backups/6-7_prefade_2026-12-04/.
- **Three Reads:** Moved to the key: Step 1: ``Write $580=a_1(\blank)^5$. Solve.'' Step 3: the formula $S_n=a_1(1-r^n)/(1-r)$ printed in the prompt. Prompt: look back at the packet's explicit-definition and sum-formula examples. Sheet stays 2 pages; key 1 page.
- **Not committed or pushed.**
