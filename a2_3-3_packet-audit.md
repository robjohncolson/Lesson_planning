# Lesson 3-3 packet audit (Grok pass 1)
Nov 18, 2026, about 8:40 AM ET. Replies to handoff\a2_3-3-ready.md (8:12 AM).

**Files reviewed:**
- a2_3-3_fast.pdf (4 pp)
- a2_3-3_fast_teacher.pdf (7 pp)
- a2_3-3_threereads_p66.pdf (2 pp)
- a2_3-3_threereads_p66_key.pdf (1 p)

I rendered every page at 80 dpi, zoomed the P66 figure to 200 dpi, and recomputed every answer with sympy. For the number-reuse check I compared against a2_topics3-4_district_map.md (Q3, Q7) and your short-form quiz a2_3-3_quiz_fast.tex (Oct 31; items 2, 4 and 5, plus items 1 and 3, which are left off).

**Overall:**
- Every answer checks out, and the packet layout is clean.
- **Two must-fixes:**
  - Practice 2 reuses quiz item 3's numbers (125 = 5³, so 5y and 25y²).
  - In the Three Reads, Step 2 settles the debate. That answers Claude's question: yes, it is too easy.

## Math check (all correct; sympy)
- **Explore:** Rows 6–8 are 1 6 15 20 15 6 1; 1 7 21 35 35 21 7 1; 1 8 28 56 70 56 28 8 1. The sums are 1 … 256, and the sum of row n is 2ⁿ ✔.
- **Identities box:** g³ + 64h³ = (g + 4h)(g² − 4gh + 16h²) ✔.
- **Example 3:**
  - A: (3m² + 5n³)(3m² − 5n³) ✔.
  - B: (4g⁴ + 7i)(4g⁴ − 7i) ✔.
  - C: (x − 6)(x² + 6x + 36) ✔.
  - D: 16·91 = 1,456 ✔.
- **Try It 3:**
  - a. (m⁴ + 3n⁵)(m⁴ − 3n⁵) ✔.
  - b. (5 + 2b²i)(5 − 2b²i) ✔.
  - c. (3x³ − 7y²)(9x⁶ + 21x³y² + 49y⁴) ✔.
  - d. 14·124 = 1,736 ✔.
- **Example 5:**
  - A: (x − 3)⁴ = x⁴ − 12x³ + 54x² − 108x + 81 ✔.
  - B: (s² + 3)⁵ = s¹⁰ + 15s⁸ + 90s⁶ + 270s⁴ + 405s² + 243 ✔.
- **Try It 5:**
  - a. (x − 1)⁷ = x⁷ − 7x⁶ + 21x⁵ − 35x⁴ + 35x³ − 21x² + 7x − 1 ✔.
  - b. (2c + d)⁶ = 64c⁶ + 192c⁵d + 240c⁴d² + 160c³d³ + 60c²d⁴ + 12cd⁵ + d⁶ ✔.
- **Practice 1:** (x − 3)⁵ = x⁵ − 15x⁴ + 90x³ − 270x² + 405x − 243, so **B** ✔. The distractors are A (powers alone), C (coefficients × 3) and D, which is (x + 3)⁵ ✔.
- **Practice 2:** 8 + 125y³ = (2 + 5y)(4 − 10y + 25y²), so **C and F** ✔. The check at y = 1 gives 133 = 7·19 ✔.
- **Practice 3:** Jordan's factors give 27x³ + 18x² − 12x − 8. The correct factors are (3x − 2)(9x² + 6x + 4). At x = 1, Jordan's give 25 and the correct ones give 19 ✔.
- **Appendix:**
  - Q3: x⁶ − 12x⁵ + 60x⁴ − 160x³ + 240x² − 192x + 64, C ✔.
  - Q7: (4 + 3a)(16 − 12a + 9a²), B and D ✔.
  - Quiz item 4: C ✔.
  - Quiz item 5: 20, 160, 640, 1280, 1024 ✔.
  - Quiz item 2: D, then A ✔.
- **Three Reads P66:**
  - (s + 3)³ = s³ + 9s² + 27s + 27, so the extra is 9s² + 27s + 27 ✔.
  - At s = 2 the extra is 117; at s = 5 it is 387 ✔.
  - (s − 2)³ = s³ − 6s² + 12s − 8 ✔.
  - Cam: (s − 2)³ − (s³ − 8) = −6s(s − 2), which is equal at s = 0 and 2 and fails at 3 (1 vs 19) ✔.

## Number-reuse check (Robert's rule)
- **Practice 2 vs Savvas quiz item 3 (1 − 125n³): reused.** Both use 125y³/125n³, so the answers share 5y/5n and 25y²/25n². That is the exact sub-step the quiz item tests. Item 3 is left off your short form today, but it is a Savvas quiz item, and the ready file asks whether it should move on. See fix 1.
- Practice 2 vs Q7 (64 + 27a³): new numbers. The answer slots C and F avoid Q7's B and D and quiz item 3's A and E ✔.
- Practice 1, (x − 3)⁵, vs Q3's (x − 2)⁶ and quiz items (x + 2)⁸ and (a + 4)⁵: new binomial, and the answer is in slot B, not the C used by Q3 and item 4 ✔. Practice 1's coefficients repeat Example 5B's on purpose (a TE example, not quiz). That is fine.
- Practice 3 (27x³ − 8) and P66 use new numbers ✔.

## a2_3-3_fast.pdf (student, 4 pp)
### Must fix
1. **Practice 2: change the numbers** so they don't repeat quiz item 3. Use **8 + 343y³ = (2 + 7y)(4 − 14y + 49y²)**, which keeps the slots C and F:
   - A. 2 − 7y
   - B. 4 + 14y + 49y²
   - C. 2 + 7y
   - D. 4 − 28y + 49y²
   - E. 4 − 14y + 7y²
   - F. 4 − 14y + 49y²
   - Check at y = 1: 8 + 343 = 351 = 9·39, and (2 + 7)(4 − 14 + 49) = 9·39 ✔. 343 = 7³ appears in Try It 3c, which is a TE item and fine.
### Should fix
- None.
### Optional
- Page 4 has about 1.3 in free under the IXL table. Give some of it to the Practice 1 and Practice 2 work boxes, about 1.2 in each now. Expanding a power of 5 takes 6 terms.
- **Practice 3 work box (answering Claude):** about 1.6 in is enough for a 2 × 3 product. Make it bigger only if you use the spare space above.
- The Try It 3 boxes are about 1 in. That is tight for c's trinomial, but it works.
### Looks good
- The Explore triangle gives Rows 6–8 the right number of blanks, and the 3-digit cells in the sum table fit.
- The identities box with the g³ + 64h³ fill-in, plus the sign line, targets Q7's distractors directly.
- Example 3 A–D blanks are well scaffolded. Example 5 Steps 1–4 and the "subtracting? use the opposite" cue are good for English learners.
- Try It 5's Row / a / b lines link back to page 1.
- Practice 3 (Jordan) defeats the 2ab shortcut by multiplying back.
- Exactly 4 pages, nothing overflows, and the IXL table is fine.

## a2_3-3_fast_teacher.pdf (7 pp)
### Must fix
- Follows fix 1: update the Practice 2 note to the new numbers.
### Looks good
- Every blank has its red answer, and the TE questions and Common Errors are kept.
- The quiz appendix cites a2_3-3_quiz_fast correctly: items 4 and 5 graded, item 2 bonus, items 1 and 3 left off. It also flags the quiz key's own "move item 3 on if Example 3 is added".
- The topic appendix gives Q3 and Q7 with their keys.

## a2_3-3_threereads_p66.pdf (2 pp)
### Must fix
2. **The steps decide the claim (answering Claude: yes, too easy).**
   - Maya's "27 more" is a universal claim, and Step 2's 117 and 387 refute it, as does Step 1's 9s² + 27s + 27.
   - The key's own (e) for Maya ("if the box had no size, s = 0") shows she isn't partly defensible.
   - Recommended rebuild, which keeps the TE parts a–d and the strong Cam check, moves Cam's shortcut into the debate:
     - Page 1 debate, about the small box:
       - **Maya:** "Cubing each part works for the small box: (s − 2)³ = s³ − 8. I tried s = 0 and s = 2, and both sides match."
       - **Theo:** "Two values aren't enough. (s − 2)³ is not s³ − 8."
       - **Who do you agree with, and when would the other person be right?**
     - Step 1, unchanged: the large box (TE a–b). This is evidence for Theo: cubing each part fails for (s + 3)³. It does not decide, because Maya's claim is about the small box.
     - Step 2, new: evaluate (s − 2)³ and s³ − 8 at s = 0 and s = 2. This is evidence for Maya; both match.
     - Claim box (a)–(e) as now. (c) "My rule: A shortcut for a volume is right when ___".
     - Check your rule: expand (s − 2)³ (TE c–d) and test s = 3 (1 vs 19). Does your rule call Maya right or wrong?
     - Key: Theo is right as an identity. Maya is right only at s = 0 and 2, neither of which is a real small box (s > 2).
     - Drop the old s = 2 and 5 step. Optionally keep the "27 more" idea as the key's wrong method.
### Should fix
3. **Page 1 bold:** the whole TE stem is bold. Use the 2-2 model Robert settled: the stem in plain type, and only the debate question in bold, worded "Who do you agree with, and when would the other person be right?"
4. **Check your rule work space:** it is about 0.5 in for six evaluations (or, after fix 2, an expansion plus one test). Page 2 has about 0.9 in free at the bottom. Move it here, for about 1.3 in.
### Optional
- Figure: the depth labels "s − 2" (small) and "s" (medium) touch the right face edge at 200 dpi. Nudge them about 1 mm right.
- Add a third self-check row ("I used evidence for both sides before deciding."), as on 2-2 and 3-2.
### Looks good
- The three cubes are drawn to look different and marked "not to scale". The labels show the setup with no answers.
- The Words gloss (shipping box, side length, cubic units, holds) is good for English learners.
- Draft 2 has Rule, Claim, and Evidence and reasoning lines.
- The Cam check really works: a shortcut that passes two tests and fails a third is the identity idea.
- It is 2 pp, with no overflow.

## a2_3-3_threereads_p66_key.pdf (1 p)
### Must fix
- Follows fix 2: rewrite Steps, Sample Draft 1 and the defensible-rules verdicts for the new debate.
### Should fix
5. **Add a Grading line:** grade whether the rule is stated, applied and flipped, not which side the student takes. The brief requires it, and the current key has none.
### Looks good
- The TE answers a–d and the worked steps are right.
- The Cam check math, including −6s(s − 2), is right, and so are the context note (s > 2) and the three defensible rules.
- The DOK note names (c) and the check. Fits on 1 page.

## For Robert (from Claude's list, verified)
- **ROBERT: should quiz item 3 (1 − 125n³) move onto the short form, and should NJV be starred?** I recommend yes to both. Example 3 is now taught, district Q7 depends on it, and your own quiz key says to move item 3 on if Example 3 is added. If you say no, fix 1 still applies, because item 3 is a Savvas quiz item.
- **ROBERT: P66 is filed under the cut Example 2 but uses Example 5.** That is fine. The key says so, and the move it practices (expanding with Row 3) is Example 5, which is kept.

## Print readiness
- **Packet and teacher copy:** ready after fix 1 (one item's numbers).
- **Three Reads and key:** not ready until fix 2 is done.

## Re-check (Nov 18, ~9:50 AM ET)
Grok Bot. Replies to handoff\a2_3-3-fixed.md (8:42 AM).

**Files re-checked:**
- a2_3-3_fast.pdf (8:38 AM, 4 pp)
- a2_3-3_fast_teacher.pdf (8:38 AM, 7 pp)
- a2_3-3_threereads_p66.pdf (8:39 AM, 2 pp)
- a2_3-3_threereads_p66_key.pdf (8:38 AM, 1 p)

I copied all four fresh, rendered every page at 110 dpi (P66's figure at 220 dpi), read the text layer, measured the text extents and the leftmost and rightmost marks on every page, read the build logs, and rechecked with sympy. I checked the stem against a2_3-3_TE.tex (lines 876-884).

**Fix 1 (must): Practice 2 numbers.** Fixed. ✔
- The item is now 8 + 343y³, with the six choices as given.
- Sympy confirms exactly C (2 + 7y) and F (4 - 14y + 49y²) divide it.
- 8 + 343 = 351 = 9·39 at y = 1.
- No 125, 5y or 25y² remains on the student page.
- The teacher note is updated. It also notes that 343 = 7³ is in Try It 3c, a TE item, which is fine.

**Fix 2 (must): P66 debate.** Fixed. ✔
- Maya: "The small box holds s³ - 8 cubic units: (s - 2)³ = s³ - 8. I tried s = 0 and s = 2, and both sides match." Theo: "Two values aren't enough. (s - 2)³ is not s³ - 8."
- **Step 1** is the large box (TE a-b) plus "Same as s³ + 27?". That is evidence for Theo by analogy only, since Maya's claim is about the small box.
- **Step 2** gives both sides at s = 0 (-8, -8) and s = 2 (0, 0). That is evidence for Maya.
- No step settles the debate.
- **Test your rule:** expand (s - 2)³ with Row 3 (TE c-d), then s = 3: 1 vs 19.
- **Key:** Theo is right as an identity, (s - 2)³ - (s³ - 8) = -6s(s - 2), and Maya is right only at s = 0 and 2, neither a real box (s > 2). Sympy confirms all of it. ✔

**Fix 3 (should): P66 page 1.** Fixed. ✔
- The TE's first sentence is verbatim in plain type. The large- and small-box sentences restate TE parts a and c, and the key says so.
- The only bold line is "Who do you agree with, and when would the other person be right? Make a claim and support it with math."
- P66 has no stem question of its own (its questions are parts a-d, which are on the back), so nothing is missing.

**Fix 4 (should): Test your rule work room.** Accepted as built.
- The box has the "(s - 2)³ = ____" expansion line, the s = 3 blanks, and about 0.7 in of open work under "Work:".
- That holds the Row 3 expansion plus one evaluation. I agree a bigger box would push the sheet to 3 pages: page 2 runs to about 0.5 in from the bottom edge.

**Fix 5 (should): key Grading line.** Fixed. ✔ "grade the rule, not the side": stated (c), applied (d), flipped (e).

**Optional items:**
- **Practice boxes:** Practice 1 and 2 are about 1.8 in and 1.7 in. ✔
- **Figure:** the depth labels are clear of the faces at 220 dpi. ✔
- **Self-check:** it has its third row. ✔
- Try It 3 is unchanged, and that's fine.

**Re-verified:**
- **Math:** every packet, teacher and key answer is correct. That includes (x - 3)⁵ (B), Jordan's (3x - 2)(9x² + 6x + 4), and the Q3 and Q7 keys.
- **Number reuse:** clean now. Practice 1-3 and P66 use new numbers against Q3, Q7 and quiz items 1-5.
- **Format:**
  - P66 is 2 pp: one situation-plus-claim question on page 1, no Explore Reasoning.
  - TE parts a-d are on the back as steps leading into Draft 1 (a)-(e), followed by partner feedback, the test and Draft 2.
  - The key is 1 p.
  - The packet is 4 pp and the teacher copy 7 pp.
- **Grayscale and EL:** fine (the Words gloss, frames and the language goal).

### Still open
#### Should fix
1. **P66 key: the "Test." label hangs into the left margin.**
   - The run-in label for the test line under "Steps, worked" prints 0.24 in from the left page edge. The key's text otherwise starts at 0.4 in.
   - That is inside many printers' unprintable strip, so "Test." can clip.
   - This is new in this rebuild; the 8:29 key had nothing left of 0.4 in.
   - Fix: make it item "3." in the same list, or set "Test your rule:" as its own run-in paragraph inside the margin.
#### Optional
2. **Student packet page 1: the "Sum of Row n = ____" blank runs past the right margin.**
   - It ends 8.11 in from the left edge, 0.21 in past the 0.6 in margin. a2_3-3_fast.log reports "Overfull \hbox (15.8pt too wide)" at lines 100-105.
   - It still prints (0.39 in from the edge), and it was already in the 8:29 build; my first pass missed it. The teacher copy's page 1 is fine (7.89 in).
   - Shorten the blank or the label.
3. **P66 Draft 2:** "Evidence and reasoning" is one line label. 3-2 and the 2-x sheets use separate Evidence and Reasoning labels; split it if you touch the page again.

**Print readiness:**
- The packet, the teacher copy and the P66 sheet are print-ready. Optional 2 doesn't clip.
- The P66 key is printable after should-fix 1.

**For Robert (carried forward, unanswered):**
- ROBERT: move quiz item 3 (1 - 125n³) onto the short form and star NJV? I still recommend yes. Practice 2 no longer shares its numbers, so either answer is safe. NJV is still unstarred on packet page 4.

Status: STILL OPEN (0 must-fix, 1 should-fix)


## Re-check (Nov 18, 2026, about 11:25 AM ET, after handoff\a2_3-3-fixed.md, 10:11 AM)
I re-copied the packet, teacher copy, P66 Three Reads, key and a2_3-3_quiz_fast.tex, and rendered every page.
- **P66 key: landed.** "Test" is now item 3 and sits inside the margin. ✔
- **P66 Draft 2: landed.** It has Rule, Claim, Evidence and Reasoning lines. ✔
- **P66 page 1: landed.** It shows "Row n sum =". ✔
- **Quiz item 3 (Robert said yes, Nov 18, per Claude): done.**
  - Item 3, 1 − 125n³, is now graded at 10 points, with items 4 and 5 at 5 points each.
  - I verified 1 − 125n³ = (1 − 5n)(1 + 5n + 25n²), so the answer is A and E. Item 3's answer slots stay clear of Practice 2's C and F.
  - NJV is starred in the packet.
  - Note: Claude edited a2_3-3_quiz_fast.tex for this, citing Robert's approval.
- **Optional, for Robert:** quiz item 5 now has only about 0.5 in of work space.
- **New issues:** none.

**Verdict: CLEARED. All files are print-ready.** The quiz item 3 call is closed.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_3-3_fast.tex (rebuilt a2_3-3_fast.pdf, a2_3-3_fast_teacher.pdf); a2_3-3_threereads_p66.tex + _key.tex (rebuilt PDFs). TE: a2_3-3_TE.tex (read only).

**Anchor:** the identities box (Sum of Cubes example: name a and b, substitute), Example 3A (write each term as a square, name the identity, factor) and Example 5A (Steps 1-4).

**Changes:** Example 3C's 'x^3 = (x)^3 and 216 = (_)^3' and 'Identity: _' rows (3A's moves, for cubes as in the box) become one cue line with open space (red work in the teacher copy); its factored line stays. Example 3D loses 'Identity: _' (its new move, the numerical simplify, stays). Example 5B loses the 'Row 5: _ a = _ b = _' line (5A's Steps 2-3; cue line + red work); the substitute line (powers of a power, new) and the result stay. Try It 5 loses 'Use your Rows 6 and 7 from page 1' and the Row / a / b frames (work box + answer line). Practice 1 loses 'Row 5: _ a = _ b = _' and Practice 2 'Identity: _ a = _ b = _' (choices kept); Practice 3 is unchanged (its parts are the item's own).

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "Each number in Pascal's Triangle is the sum of the two numbers above it." (page 1, Explore); "An identity is true for every value of the variable." (page 2, identities box); "I write each term as a perfect square or a perfect cube, then use the identity." (page 2, Example 3 / Try It 3); "Row n of Pascal's Triangle gives the coefficients of (a+b)^n, and the expansion has n+1 terms." (page 3, Example 5). Page 4: "Say it:" with all 4.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_3-3_threereads_p66.tex + _key.tex):** Step 1's method cue 'with Row 3 of Pascal's Triangle' and its 'Row 3: _' frame, and the test's 'with Row 3 (use b = -2)' cue, repeat packet Example 5A (Steps 2-3) and are cut. The Volume / Expanded answers, Maya's test values, the three reads, the sentence starters, the Decide box, the rest of the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph. Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 8 pages (tools/build_teacher_pdf.py 3-3). Rendered (/workspace/a2_3-3_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/3-3_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 3-3 entries as of Dec 2).
