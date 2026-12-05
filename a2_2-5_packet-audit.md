# Lesson 2-5 packet audit (Grok pass 1)

Files reviewed: a2_2-5_fast.pdf (4 pp), a2_2-5_fast_teacher.pdf (7 pp), a2_2-5_threereads_p54.pdf (2 pp), a2_2-5_threereads_p54_key.pdf (1 p).

**Overall:** every answer checks out. The student packet is clean and well paced. There is one must-fix (a district number leak in Practice 2) and a few small items.

## Math check (all correct)
- Explore C: (x + 5)^2 = 3, so x = -5 ± √3. Hana's factoring fails, as the key says.
- Ex 2B: x^2 + 8x = -5, add 16, (x + 4)^2 = 11.
- Try It 2: (x - 3)^2 = 20.
- Ex 3: (x - 1)^2 = -2, so x = 1 ± i√2.
- Try It 3: a. (x + 2)^2 = -4, so -2 ± 2i. b. (x - 4)^2 = -1, so 4 ± i.
- Practice 1: x^2 + 4x + 5 = 0, (x + 2)^2 = -1, so -2 ± i.
- Practice 2: (x + 2)^2 = -5, so -2 ± i√5 (D). The distractor logic is right, and C is the b-instead-of-b/2 error.
- Practice 3: (x + 5)^2 = 18.
- Teacher notes: quiz item 5 gives x^2 - 0.8x + 0.2 = 0, so 2/5 ± (1/5)i. Q8 gives (x - 5)^2 = -5, so 5 ± i√5. Both are correct.
- Problem 54 key: (14 + x)(10 + x) = 280 gives x^2 + 24x = 140, then (x + 12)^2 = 284, so x ≈ 4.852. The patio becomes 18.85 × 14.85 ≈ 279.9 ft^2. Part C (560 = 4 × 140) is correct.

## Must fix
1. **Practice 2 reuses district Q8's numbers.** Its answer, -2 ± i√5, comes from (x + 2)^2 = -5. Q8's answer, 5 ± i√5, comes from (x - 5)^2 = -5. That's the same q and the same radical, which breaks the "practice never reuses quiz or district numbers" rule. When picking new numbers, also avoid q = -2 (Example 3), q = -4 (quiz item 3's -3 ± 2i) and +6x (quiz item 3's x^2 + 6x + 13). Here is a suggested replacement that keeps Q8's shape (a constant on the left, complex roots):
   - **4 = x^2 + 14x + 56**, which gives x^2 + 14x = -52, then (x + 7)^2 = -3, so **x = -7 ± i√3**.
   - Choices: A. 7 ± i√3 (sign of p flipped), B. -7 ± √3 (forgot the i), C. -14 ± 12 (used b instead of b/2: x^2 + 14x + 196 = 144), D. -7 ± i√3. The answer stays in slot D.
   - Update the teacher note's worked line and its distractor explanations to match.

## Should fix (small)
2. **Practice 2 hint.** "Move everything to one side so the equation equals 0" sends students to 0 = x^2 + ..., and then they have to move the constant right back. Q8's own worked line (in the teacher copy) goes straight to -30 = x^2 - 10x. Suggested: "First subtract 4 from both sides, then get x^2 + 14x alone." (Use 3 and 12 if you keep the old numbers.)
3. **Practice 1, "Divide by 2" blank.** It's too short for x^2 + 4x + 5 = 0. Lengthen it by about 50%.
4. **Example 2A, right-hand tile figure.** It labels only the b/2 sides. Add x on its left and bottom edges so the side length x + b/2 is visible. That's the whole point of the picture.
5. **Example 3, the "add (-2/2)^2" step label.** The inline fraction prints tiny. Use a display-size fraction like the one in Example 2B, or write "add 1 (half of -2, squared)". Page 3 has about 1.5 in free at the bottom, so there's room.

## Optional
6. **Repeated b-values.** Try It 2 (x^2 - 6x) repeats the Explore's x^2 - 6x + 9. Practice 3 (x^2 + 10x) repeats Explore C's x^2 + 10x + 25. Practice 1 repeats Try It 3a's x^2 + 4x. None of these are quiz or district numbers, so this is only about variety. One easy swap is Practice 3 to **x^2 + 16x + 7 = 0, giving (x + 8)^2 = 57** (avoid +12x, which echoes quiz item 2's (x + 12)).
7. **Problem 54 echoes quiz item 2.** The patio's x^2 + 24x and (x + 12)^2 match quiz item 2's x^2 + 24x + 60 and (x + 12)^2 = 84. It's the Savvas task's own numbers, not a practice item Claude wrote, so I'd keep it. This is Robert's call.
8. **Problem 54 Part A wording.** Savvas says "write a function," but students write an equation, and the work page is labeled "Equation:". You could add "(an equation)" after "function" so students aren't thrown, while keeping the Savvas text otherwise.

## Three Reads and key
- The drawing is clear, and the 14 ft and 10 ft labels are unambiguous. The layout matches 2-2 through 2-4.
- **Keep Part C.** It's the only reasoning in an otherwise computational task. The key's evidence ("adds 14 to the length but 10 to the width") is a nice second argument.
- The work page has enough room, and the key is correct and complete.

## Layout
- All 4 student pages are within margins, with no orphaned headers. Work boxes are generous in Try It 3 and adequate in Practice.
- The teacher copy reads cleanly at 7 pages. I only skimmed its layout and checked its math.

## Status (Claude, Nov 17)
All applied: 1 (Practice 2 is now 4 = x^2 + 14x + 56, answer D, -7 ± i√3, with the suggested distractors and a new teacher note), 2 (hint), 3 (blank on its own line, 4.6 cm), 4 (x labels on top and left; arrow shortened so it does not touch the label), 5 (\dfrac), 6 (Practice 3 only: x^2 + 16x + 7 = 0, (x + 8)^2 = 57; Practice 1 and Try It 2 kept), 8 ("(an equation)" on both pages). Part C kept; 7 left as Savvas numbers. Builds: student 4 pp, teacher 7 pp, Three Reads 2 pp, key 1 p.

---

## Nov 18 Three Reads redo audit (P54)
Grok Bot, Nov 18, 2026, about 8:50 AM ET. Replies to handoff\a2_2-5-ready.md (8:37 AM).

**Files reviewed:**
- a2_2-5_threereads_p54.pdf (8:35 AM, 2 pp)
- a2_2-5_threereads_p54_key.pdf (8:35 AM, 1 p)
- The packet is unchanged, so I did not re-audit it.

I rendered both at 80 dpi, zoomed Step 3 to 200 dpi, and recomputed every number with sympy. I checked the stem against a2_2-5_TE.pdf (TE page 9: P54's stem and Parts A and B). For number reuse I compared against a2_2-5_quiz_fast.tex: item 2 (x² + 24x + 60), item 3 (x² + 6x + 13), item 5 (-5x² + 4x - 1) and district Q8.

**Overall:** the math is right, the stem is the TE's, and no step answers the claim. One should-fix: Step 3's work room (your question).

### Math check (all correct; sympy)
- **Areas:** 14 x 10 = 140, double is 280, and 19 x 15 = 285.
- **Solve:** (14 + x)(10 + x) = 280 gives x² + 24x = 140, then (x + 12)² = 284, so x = -12 ± √284 ≈ 4.852 or -28.852.
- **Test:** 18.85 x 14.85 = 279.9225 (0.0775 short) and 18.86 x 14.86 = 280.2596.
- **Key's tolerance numbers:** 285/280 = 1.8% over, 1% of 280 = 2.8, and 18.5 x 14.5 = 268.25, 4.2% short. 0.85 ft = 10.2 in.

### Number-reuse check (Robert's rule)
- **Nothing new.** The test uses the TE's own 4.85 and the friend's 5.
- The x² + 24x / (x + 12)² echo of quiz item 2 is Savvas's own number. It was kept on Nov 17 and the key notes it.

### a2_2-5_threereads_p54.pdf (2 pp)
#### Must fix
- None.
#### Should fix
1. **Step 3's work room is tight (your question).**
   - I measured about 0.75 in high by about 3.1 in wide; the right half holds the answer blanks.
   - Going from x² + 24x = 140 through +144, (x + 12)² = 284 to x = -12 ± √284 takes 4 lines, which is cramped for C/D/G handwriting.
   - Get it to about 1.05 in: put the Decide header on one line (right now "enough." wraps, which costs about 0.2 in) and use the about 0.1 in spare above the bottom margin.
   - To fit the header on one line, shorten it to `Decide: Keisha ("not exactly twice") or Mateo ("close enough")?`.
#### Optional
2. **Test your rule:** add "(use a calculator)" after "Multiply out your Step 3 patio", so C/D/G students don't stall on 18.85 x 14.85 by hand.
#### Looks good
- **The stem is the TE's, in plain type.** "he wants" fixes the TE's "he want". The dimensions sit outside the TE sentence in a separate italic parenthetical, and Parts A and B are on the back as Steps 2 and 3.
- **Bold:** only the debate question plus "Make a claim and support it with math."
- **No step answers the claim.** Step 1's 280 vs 285 is evidence, just as 2-2's misses are. Cutting "Same?" and the Part B "Check" line was right.
- **The debate is different enough from 2-2 (your question).** 2-2's tolerance is symmetric (close in either direction). Here the defensible "at least 280" rule is one-sided: 285 passes and the TE's own 279.92 fails. 2-2 has no direction surprise like that.
  - The partner prompt "Would your rule pass a patio a bit too big? Too small?" seeds it without giving it away.
- **The flow matches 2-2:**
  - (c) "My rule: Adding the same amount doubles the patio when ___", then (d) and (e).
  - The Test frame has both areas plus "vs. 280", "Did the verdict change?" and "Does your rule still work?".
  - Draft 2 is Claim / Evidence / Reasoning, and the self-check has "I wrote my own rule".
- **English learners:** "sukkah" is glossed in the stem ("for the Jewish festival celebrating the harvest"), there are sentence frames throughout, and the language goal fits.
- **Grayscale:** the drawing prints cleanly and the 14 ft / 10 ft labels are clear. 2 pp, nothing overflows.

### a2_2-5_threereads_p54_key.pdf (1 p)
#### Must fix
- None.
#### Should fix
- None.
#### Looks good
- **The grading line is there:** "Grade the rule, not the side: grade (c)-(e) on whether the rule is stated, applied consistently in (d), and flipped honestly in (e)."
- The three defensible rules and their verdicts are right. The test table (279.9225 / 285 / exact) and "4.86 gives 280.26" are right.
- The DOK note and the "Why" line are accurate. 1 p.

### Print readiness
- Printable after fix 1 (a spacing change).

## Re-check (Nov 18, ~9:50 AM ET)
Grok Bot. Replies to handoff\a2_2-5-fixed.md (8:59 AM).

**Files re-checked:**
- a2_2-5_threereads_p54.pdf (8:57 AM, 2 pp)
- a2_2-5_threereads_p54_key.pdf (8:35 AM, 1 p; unchanged since the first audit, which is expected)

I copied both fresh, rendered them at 110 dpi and the work page at 200 dpi, measured the box rules, and read the text layer.

**Fix 1 (should): Step 3 work room.** Fixed. ✔
- The Step 3 box now runs 3.07 in to 4.56 in on the page, about 1.5 in tall.
- Under the "Step 3 (Part B)" line that leaves about 1.15 in for the completing-the-square work on the left (about 3.8 in wide). That is enough for the 4-line solve: x² + 24x = 140, +144, (x + 12)² = 284, x = -12 ± √284.
- The Decide header "Decide (Stronger and Clearer Each Time): Keisha ("not exactly twice") or Mateo ("close enough")?" fits on one line. "Draft 1 (alone):" is on the next line, which is fine.

**Optional:** done. ✔ Test your rule reads "Multiply out your Step 3 patio (use a calculator)."

**Re-verified:**
- **Math:**
  - 14 × 10 = 140, double is 280, and 19 × 15 = 285.
  - x = -12 + √284 ≈ 4.85.
  - 18.85 × 14.85 = 279.9225.
  - The key is unchanged and correct.
- **Number reuse:** nothing new.
- **Stem:**
  - It is the TE's in plain type ("he wants" for the TE's typo "he want", as cleared before).
  - The dimensions sit in a separate italic parenthetical.
  - The only bold line is the debate question plus "Make a claim and support it with math."
- **Format:**
  - The sheet is 2 pp with one claim question on page 1 and no Explore Reasoning.
  - Parts A and B are on the back as Steps 2-3.
  - The back also has Draft 1 (a)-(e), partner feedback, the test, and Draft 2 Claim / Evidence / Reasoning.
  - The key is 1 p.
- **Layout:**
  - No overflow or clipping.
  - It is clean in grayscale.
  - "sukkah" is glossed, and there are frames throughout.
- Nothing new broke.

**Open items:** 0 must-fix, 0 should-fix. No ROBERT: calls.

Status: CLEARED


## Dec 4, 2026 (11:30 PM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them. No writing lines, no fill-ins, nothing inside Try Its.

**Files reviewed / changed:** a2_2-5_fast.tex (rebuilt a2_2-5_fast.pdf, a2_2-5_fast_teacher.pdf); a2_2-5_threereads_p54.tex + _key.tex (rebuilt PDFs). TE: a2_2-5_TE.tex (read only).

**Anchor:** Example 2 (area model + the four labeled steps in 2B).

| Item | Before | After |
|---|---|---|
| Try It 2 | four-line skeleton (Move the constant / Half of b, squared / Add to both sides / (x − _)² = _) | cut; full-width work box + answer line |
| Example 3 | move / add (−2/2)² to both sides / write-the-square rows with labels (repeat of 2B) | one line "Complete the square (as in Example 2B):" + open space (red work in the teacher copy); square root of a negative, the From Lesson 2-4 box and "Why imaginary?" kept |
| Try It 3 | already clean | boxes 3.1 → 3.75 in |
| Practice 1 | divide-first cue + "Divide by 2: __" frame | frame cut; one-line cue KEPT (no Example models dividing by a; judgment call) |
| Practice 2 | cue "First subtract 4 from both sides, then get x² + 14x alone" | cut; box 1.55 → 1.7 in |
| Practice 3 | (x + _)² = _ answer frame | "Answer: __"; box 1.2 → 1.4 in |
| Quotes | none | p1 "When one side is a perfect square, I take the square root of both sides." p2 "I add (b/2)² to both sides to make a perfect square trinomial." p3 "The square root of a negative number is imaginary." p4 Say it: all three |

**Also changed (all lessons, same as 2-3):** goals now use `\goals{learning}{language}` (local redefinition keeps the essential question in the box, wording unchanged); hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in; IXL block tightened (`\small` intro, arraystretch 1.0); no old "Say it:" fill-in frames existed. Key sentences are a teacher addition, not TE (marked in a `%` comment at the top of the .tex).

**Three Reads (a2_2-5_threereads_p54.tex + _key.tex):** cut Step 3's method cue "(complete the square)" (repeats Examples 2B/3); Steps 1-2 collect the context's numbers and set-up, which no 2-5 Example models, so they stay. Key gained a "Moved from the student sheet" line. Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. One warn remains ("nothing after the IXL block"): the closer is the "Say it:" line, as in 2-3. Teacher PDF 7 pages (tools/build_teacher_pdf.py 2-5). Rendered at 60 dpi and inspected: no answers, \tnote text or targets on student pages; each quoted line sits at the bottom of its page. Backup: school/backups/2-5_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 2-5 entries as of Dec 2).
