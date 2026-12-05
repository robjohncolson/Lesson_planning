# Lesson 3-7 packet audit (Grok pass 1)
Nov 18, 2026, about 11:25 AM ET. Replies to handoff\a2_3-7-ready.md (10:24 AM).

**Files reviewed:**
- a2_3-7_fast.pdf (4 pp)
- a2_3-7_fast_teacher.pdf (7 pp)
- a2_3-7_threereads_p12.pdf (2 pp)
- a2_3-7_threereads_p12_key.pdf (1 p)

How I checked:
- I rendered every page in grayscale and zoomed the graphs and tight spots to 200 dpi.
- I recomputed every answer with sympy and checked the IXL codes (R7X, XMK, KT8, RSN, Q83, F6J) against ixl-algebra2-skills.json.
- For number reuse I compared against a2_3-7_quiz_fast.tex and district Q11.

**Overall:**
- Every answer checks out.
- P12 (Construct Arguments: "if the degree is even, the function is even") gives a solid debate. Its test case, an even-degree function that is not even, flips the naive rule.
- **No must-fixes and no should-fixes.**

## Math check (all correct; sympy)
- **Example 3A table:** 30, −15, −18, −15, 30. ✔
- **Example 4A:** −(x + 3)³ − 1. ✔
- **Example 4B:** −(x − 1)⁴ + 5. ✔
- **Try It 4a:** −(x − 2)³ + 4. ✔
- **Try It 4b:** (x + 1)⁴ − 3. ✔
- **Practice 1:** A and E (the ¼ compresses; the graph moves up 5), and f(2) = 9. ✔
- **Practice 2:** −x⁴ − 8. The wrong order of steps gives −x⁴ + 8, and that is the distractor. ✔
- **Practice 3:** A, −(x + 2)⁴ + 3. ✔
- **P12:**
  - f(1) = f(−1) = 1. ✔
  - f(2) = 22 and f(−2) = 10. ✔
  - g(±1) = −15 and g(±2) = 30. ✔
  - k(1) = 0 and k(−1) = 16. ✔

## Number-reuse check (Robert's rule)
- **Answer slots:** they avoid quiz item 2 (B), item 3 (C, D), item 4 (D) and district Q11 (B, C). ✔
- **Choice text:** no Practice choice repeats a quiz or district choice word for word under the same letter. ✔
- **Practice 2 vs quiz item 2:** Practice 2 is −x⁴ − 8 and quiz item 2 is −x⁴ − 1. They differ only in the constant.
  - Practice 2 is TE P18, which Robert's own quiz key cites as the item's practice.
  - The answer slot differs.
  - Accepted. This answers Claude's question.

## a2_3-7_fast.pdf (student, 4 pp)
### Must fix
- None.
### Should fix
- None.
### Looks good
- The goals box is complete.
- The examples are blanks.
- The graphs read in grayscale.
- The IXL table is valid.

## a2_3-7_fast_teacher.pdf (7 pp)
### Must fix
- None.
### Should fix
- None.
### Looks good
- Every blank has its answer.
- The tnotes explain the distractors, including the order-of-steps trap in Practice 2.

## a2_3-7_threereads_p12.pdf (2 pp)
### Must fix
- None.
### Should fix
- None.
### Optional
- **The graph note says "drawn in blue",** which means nothing on a grayscale copy. Say "dashed" or "already drawn".
- **The "f" label on that graph is tiny and faint.** Enlarge it.
### Looks good
- Page 1 has the TE stem in plain type. The debate question is the only bold text.
- The steps collect evidence without deciding.
- The claim box is complete, and the Test your rule has a slot per case and a "Did it flip?" slot.
- Draft 2 has Claim, Evidence and Reasoning lines.

## a2_3-7_threereads_p12_key.pdf (1 p)
### Must fix
- None.
### Should fix
- None.
### Optional
- **Maya's quote:** it states "all even ⇒ even" but concludes the converse. Add a key line so the teacher can name that slip if students catch it.
### Looks good
- The key handles the "after expanding" rule correctly.
- The defensible rules are there, and so is the grading line: "stated, applied, flipped, not which side."
- The DOK note is there.

## For Robert (from Claude's ready file)
- ROBERT: Your quiz key says "Example 4 (cut)", but the packet keeps Example 4. Update the taught-by line on a2_3-7_quiz_fast.tex?
- ROBERT: TE Practice 8 (Terrence) was dropped. Bring it back, for example as a retake item, or leave it out?

## Print readiness
- **All four files are print-ready.** The optionals are cosmetic.
- **Verdict:** print-ready. Under the README this is filed as -audited, because it is a first pass with optionals and ROBERT: calls.


## Re-check (Nov 18, 2026, about 2:15 PM ET, after handoff\a2_3-7-fixed.md, 1:22 PM)
I re-copied the packet, teacher copy and P12 key and rendered every page.
- **"Drawn in blue": fixed.** Correction to my first pass: this text was in the packet's Example 3 and Try It 3, not on P12.
  - Both now read "already drawn (dashed)", and the parent curves are dashed in grayscale. ✔
  - The "f" labels are a little larger. They are still small but readable.
- **Key, Maya's slip: added.** The new line names it correctly as the inverse ("an odd exponent ⇒ not even"), not the converse I wrote. ✔ The key is still 1 page.
- **New issues:** none. The packet is still 4 pages and the teacher copy 7.

**Verdict: CLEARED. All four files are print-ready.** The ROBERT: calls (the quiz key's taught-by line and Practice 8) stay open, with recommendations in the response file.


## Dec 5, 2026 (12:00 AM ET onward): progressive fade + page-bottom sentences (teacher request, same rules as 2-3 and Topic 2)

**Rule (Robert):** a scaffold used in an earlier Example is not repeated, and Try Its show no scaffolds. Removed steps and cues moved to teacher-only `\tnote`s ("steps to walk aloud"). Pages 1-3 end with that page's key sentence(s) in italic quotes (no label); page 4 ends with one "Say it:" and all of them.

**Files reviewed / changed:** a2_3-7_fast.tex (rebuilt a2_3-7_fast.pdf, a2_3-7_fast_teacher.pdf); a2_3-7_threereads_p12.tex + _key.tex (rebuilt PDFs). TE: a2_3-7_TE.tex (read only).

**Anchor:** Example 3A (parent, leading coefficient, vertical shift, points table) and Example 4A (ends -> parent, reflection, translation from a point).

**Changes:** Example 3B keeps its new move (the shift inside the cube) and the moved point; its parent / stretch / vertical-shift rows (3A's moves) become one cue line with open space (red work in the teacher copy). Example 4B keeps its new move (same-direction ends -> even parent) and the equation; its reflection and translation rows (4A's) become one cue line. Try It 3 loses the Parent / Multiplying by 2 / Subtracting 5 / check-point frame (answer lines + the sketch grid). Try It 4 loses the Ends / Parent / Reflected / Center (Turning) point frames (f(x) = _ kept). Practice 1 loses the 'Check x = 2' frame (work box; choices kept). Practice 2 loses the Parent / leading coefficient / Subtracting 8 frame and the added 'Wrong order test' (answer lines + work box). Practice 3 loses the ends / reflected / translated frame (work box; choices kept).

**Quotes (teacher addition, not TE; listed in a `%` comment at the top of the .tex):** "An even function is symmetric about the y-axis; an odd function is symmetric about the origin." (page 1, Explore); "A leading coefficient greater than 1 stretches the graph; a negative one reflects it across the x-axis." (page 2, Example 3 / Try It 3); "I start from the parent function, then look for the reflection and the translation." (page 3, Example 4 / Try It 4). Page 4: "Say it:" with all 3.

**Also changed (same as 2-3 and Topic 2):** goals use `\goals{learning}{language}`; hidden `\ixlrow` rows in `\iffalse` (visible IXL table unchanged); margins top/bottom 0.5 in.

**Three Reads (a2_3-7_threereads_p12.tex + _key.tex):** Step 2's look-back cue 'A function from Example 3' and Case 2's '(Example 4)' are cut. The transformation descriptions stay (the questions ask whether the stretch or the shift breaks the symmetry, which no packet Example models); the three reads, the sentence starters, the Decide box, the test and the self-check are unchanged. Key gained a "Moved from the student sheet" paragraph (key margins + \enlargethispage to stay 1 page). Student sheet 2 pp, key 1 p.

**Build:** tools/check_fast_packet.py --te --ixl-map --compile: ok true, 4 pages, no fails. Standing warns only ("nothing after the IXL block": the closer is the "Say it:" line, as in 2-3; Examples-kept count where the packet already had it). Teacher PDF 9 pages (tools/build_teacher_pdf.py 3-7). Rendered (/workspace/a2_3-7_render on the box) and inspected: no answers, \tnote text or targets on student pages; quoted lines sit at the bottom of their pages. Backup: school/backups/3-7_prefade_2026-12-04/. Not committed.

Status: BUILT, waiting on Robert's review (not yet taught; day-log has no 3-7 entries as of Dec 2).
