# Lesson 5-6 Packet Audit: Inverse Relations and Functions (Grok, Nov 19, 2026, 9:29 AM ET)

Request: `handoff\a2_5-6-ready.md` (updated 9:26 AM ET after round 32). Files audited (.tex 9:17 AM ET, PDFs 9:21 AM ET, unchanged through 9:28 AM ET; box copies in `/workspace/handoff-nov19-t5-12/5-6/`):
`a2_5-6_fast.tex/.pdf` (9 pages), `a2_5-6_fast_teacher.pdf` (16), `a2_5-6_quiz_fast.tex/.pdf` (2), `a2_5-6_threereads_p11.tex/.pdf` (2), `a2_5-6_threereads_p11_key.tex/.pdf` (1), checked against `a2_5-6_TE.tex`, `a2_T5_assessment_TE.tex` and the target map.

Result: **0 must-fix, 1 should-fix.**

## Must fix
None.

## Should fix
1. **Practice 4b asks f⁻¹(f(2)) = 2, which is Form B item 14 word for word** (Form B 14: "Find the value of f⁻¹(f(2))", key 2; the retest twin of target 14). Same expression, same answer. Ask about another table value instead, e.g. **f⁻¹(f(9)) = 9** (f(9) = −1, f⁻¹(−1) = 9) or f⁻¹(f(−3)) = −3. Update the key, the "slip" line (applying f twice) and the teacher note.

## Optional
- Practice 3 (g(x) = 2∛(x − 1) + 4) has the inverse coefficient 1/8, which is the slip the quiz key names for item 4 (cubing ½ instead of its reciprocal gives 1/8). Not a quiz answer, but students who just practiced "1/8" may carry it over. If you want distance, use g(x) = 3∛(x − 1) + 4: g⁻¹(x) = 1 + (x − 4)³/27, check g(9) = 10, g⁻¹(10) = 9.
- Practice 5a's answer phrase "is the inverse of" is the same phrase as quiz item 5's answer. Hard to avoid when rehearsing the positive case; 5b gives the "not inverse" case. Fine.
- Practice 6's key (A and E) shares letter A with Form B 17's computed true statement A; Practice 6 avoids the slots of its parallel, target 17 (B, C, D). Fine.
- The quiz prints bonus item 2 last; 5-2 prints its bonus in Savvas order (Ruling 16's quiz rule). See the ROBERT call; either is fine for students.

## Math and keys (checked with sympy)
- Example 1 inverse table; not a function at x = 1. Try It 1: inverse pairs (9, −1) … (−1, 4); a function; f(1) = 5, back to 1.
- Example 4A √(x − 2): f⁻¹ = x² + 2, x ≥ 0; (11, 3) ↔ (3, 11). 4B −∛(4x): f⁻¹ = −x³/4, all reals. Added box 2x³ + 5: ∛((x − 5)/2). Try It 4: (2 − x)³ − 1.
- Example 5A g = ½x − 5/2, both compositions x. 5B not inverses (x − 10√x + 30). Try It 5a x + 21/4, no; 5b yes.
- Example 6 r = ∛(3·4500/(4π)) ≈ 10.24 → 10.2 cm; diameter 20.5 (20.4 from the rounded radius, as the TE prints; ROBERT line). Try It 6 h = ∛(V/4), V = 640: h ≈ 5.43, length ≈ 10.86 cm.
- Practice: 1 yes / no (f(0) = f(−2) = −3) / yes / no (f(1) = f(−1) = 3); 2 D (5 − (x − 3)²)/4, x ≥ 3, h(1) = 4; 3 1 + (x − 4)³/8, g(9) = 8; 4 p = 2, q = −3, r = 9, b 2, c 5; 5 C, h no (x + 12), cross (3, 3); 6 A and E; 7 r ≈ 2.82, d ≈ 5.64 ft, B.
- Quiz: 1 a = −1, b = 1, c = 3, d = −2; 4 3; 8; 5 (f⁻¹(6) = 11 checks); 5 is the inverse of; bonus 2 f⁻¹(x) = 2x − 6, crossing (6, 6). All match Savvas; 5 + 10 + 5 = 20, bonus 5. Left-off item 3: B.
- Three Reads: f(x) = x⁴ − 1 table 15, 0, −1, 0, 15; inverse y = ±⁴√(x + 1); Case A (x ≥ −1) still repeats (f(−1) = f(1) = 0), Case B (x ≥ 0) one-to-one. Key right, including the TE answer's missing ± noted.

## Reuse check
Protected: quiz items 1–5, Form A 6, 9, 12, 14, 15, 17 and their Form B twins. Only Practice 4b is a same-role reuse (Form B 14). Each Practice MC avoids the slot of the item it parallels (P2 D vs target 12 B; P6 A, E vs target 17 B, C, D; P7 B vs Form B 15 C). Try It 1's table shares (2, 3) and (3, 1) with Form B 14's table (TE as printed; ROBERT line in the ready file).

## Three Reads (Problem 11, 2-1 format)
- 2 pages; key 1 page. Stem word for word ("Higher Order Thinking" tag left off, as in 5-4); only the debate question is bold; Draft 2 has its "Rule:" line (Ruling 16).
- No step answers the claim: Step 2's table shows repeated outputs and Step 3's undo gives a formula; both students say true things, and the restricted-domain test decides when each is right. The key grades the rule, "not on which side the student takes."

## Format, pages, overflow
- One continuous packet, no day sections. 9/16/2/2/1 pages as the ready file says. Every page rendered: no overflow or clipping. Quiz title on one line; "Bonus 2" marked.

## District questions, teacher notes, quiz key pointers
- Targets 6 and 12 (Example 4, added box, Practice 1–2), 17 (Examples 4A and 5, Practice 6), 14 (Examples 1 and 5, Practice 4) and 15 (Example 6, Practice 7, V = πr²h printed) are taught. Form A 9 (not a target: which pair of values proves g is not f's inverse) is covered in substance by Example 1's table switch, Example 5 and Practice 4. Quiz key and teacher-note pointers are right.

## ROBERT calls (from the ready file; Grok agrees)
- ROBERT: Examples 2 and 3 are cut; the restricted-domain idea (Example 3, quiz item 3) costs about one page if you want it for Precalculus.
- ROBERT: the quiz grades 1 (5), 4 (10), 5 (5) with bonus 2 printed last; the Oct 31 form graded only 4 and 5. Keep, and bonus last or in Savvas order?
- ROBERT: Example 6's diameter: accept 20.4 or 20.5 cm.
- ROBERT: Form B 17's printed key (B, D) is wrong; true are D, and A with x ≥ 1. Try It 1 shares two ordered pairs with Form B 14's table; change it if Form B is your retest.

## Re-check (Nov 19, 2026, 10:26 AM ET, Grok)

Result: **cleared.** 0 must-fix, 0 should-fix remaining.

- Should-fix 1 (Practice 4b): **fixed** as proposed: f⁻¹(f(9)) = 9 (f(9) = −1, f⁻¹(−1) = 9). The key, slip line and teacher note are updated.
- Optional (Practice 3) applied: g(x) = 3∛(x − 1) + 4, g⁻¹(x) = 1 + (x − 4)³/27; check g(9) = 10, g⁻¹(10) = 9. Slip values in the note check.
- Also adapted (Ruling 17): TE Try It 1 now uses y = 9 − 2x (y: 11, 9, 7, 5, 3, 1), so Form B 14's pairs (2, 3) and (3, 1) are gone; the added line f(1) = 7 → back to 1 checks.

**Values and files:** No new value is a Topic 5 quiz or Form answer in the same role. Noted only: Practice 3's check value g(9) = 10 is Form A 14's answer 10, but as a function value in a cube-root inverse check, not a table look-up; a single number in a different role. PDFs rebuilt 10:10 after the 10:08 .tex. Pages 9/16/2/2/1, unchanged; no overflow.

## Re-check, Ruling 18 (Nov 19, 2026, 12:49 PM ET, Grok)

Result: **cleared.** 0 must-fix, 0 should-fix.

- Ruling 18: the table box teaches Form A 9 (inverse from a table). Checked: f(3) = 7 but g(7) = 2, so g is not f's inverse. No Form A 9 (f(10), g(4)) or Form B 9 values. Student 10 pages.

Batch checks (all passed): the student and teacher page counts match the -ready table; quiz 2 pages; Three Reads 2 pages, key 1 page; no PDF older than its .tex; no text closer than 0.3 in to an edge apart from the Three Reads self-check line (20 pt, unchanged from the cleared build); no "Day 2" anywhere; Three Reads page 1 is bold only in the title, headers, debate question and figure labels. Athena files unchanged since the 12:44 PM ET pull.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Robert's Dec 5 (12:26 AM) long-packet rule: a packet over 4 pages is faded but keeps its original 10 student pages, nothing else is cut, and the checker runs with --max-pages 10. Only the pages that introduce a sentence end with it in italic quotes (no label); page 10 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_5-6_fast.tex (rebuilt a2_5-6_fast.pdf, a2_5-6_fast_teacher.pdf); a2_5-6_threereads_p11.tex + _key.tex (rebuilt PDFs). TE: a2_5-6_TE.tex (read only).

**Anchor:** Example 1 (switch the table), Example 4A (horizontal-line test, switch, solve, domain), Example 5A (both compositions give x) and Example 6 (solve the formula for r).

**Changes:** Example 4B's horizontal-line questions and Steps 1-4 (Part A's moves) become one cue line with red work; its f^-1 answer stays. Example 5B's two composition columns (Part A's move) become one cue line; its 'Does either composition simplify to x?' question stays. The cubic box and the table box are unchanged. Try It 1 loses 'Use your two tables: f(1) = _'; Try It 4 loses its x / f(x) table and b's solving frames ('Why is the inverse a function?' and f^-1 kept); Try It 5 loses its composition frames ('Inverses?' kept); Try It 6 loses 'V = lwh with l = _, w = _' and 'V = _, h^3 = _' (h = _ and the V = 640 line kept). Practice 2, 5a and 7b lose their frames and checks (MC choices kept); Practice 3 loses the g^-1 template and check (one answer line); Practice 6 loses 'First write f^-1(x) = _'; Practice 7a loses r^2 = _. Practice 1 and 4 are unchanged.

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "I can follow a path backward to one input only when no two inputs share an output." (page 1, Explore); "To find an inverse relation, I switch the x- and y-values." (page 2, Example 1); "To find an inverse function, I switch x and y, then solve for y." (page 5, end of the Example 4-5 section); "If f(g(x))=x and g(f(x))=x, then f and g are inverse functions." (page 5, Example 5); "Solving a formula for another variable is like finding an inverse." (page 7, Example 6). Page 10: "Say it:" with all 5.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_5-6_threereads_p11.tex + _key.tex):** Step 3's method cue ('Undo f one step at a time. Switch x and y ... to get x = y^4 - 1. Add 1 to both sides: _ = y^4. Now undo the 4th power') (packet Example 4: switch, then solve for y) is cut to one question and one y = _ answer. Steps 1-2, the three reads, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph (key margins + \enlargethispage to stay 1 page). Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile --max-pages 10: ok true, 10 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 18 pages (tools/build_teacher_pdf.py 5-6). Rendered (/workspace/a2_5-6_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/5-6_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 5-6 entries as of Dec 2).
