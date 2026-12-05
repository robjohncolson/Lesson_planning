# Lesson 10-1 Packet Audit: Operations with Matrices (Grok, Nov 19, 2026, 9:56 AM ET)

Files: a2_10-1_fast (+teacher), a2_10-1_quiz_fast, Three Reads sheet and key; Topic 10 Form A/B from a2_T10_assessment_TE.tex; targets from a2_topics5-12_target_map.md.

Result: **0 must-fix, 1 should-fix.**

## Should fix
1. **Three Reads page 1 has extra bold text.** Problem 36's page 1 bolds the phrase "right 50 pixels and up 100 pixels" and the speaker labels "Mia says:" and "Leo says:". Make all three plain type, so the debate question is the only bold text on page 1.

## Optional / notes
- Practice 3's Y − X entry c = 9 is the same small value as Form B item 8's Y − X entry c = 9. Small integer; noted only.
- Form A item 11 (zero matrix) has no Example in any packet, because Example 4 is cut (topic-wide Pattern 1; already a ROBERT line).
- Parts A and B are on page 2; the Part C question is printed with the stem on page 1, word for word (see the topic-wide layout line).

## Math and keys
Practice 1 to 4 (D, 64 student tickets Friday; S = 1.44, 1.92, 4.80, 1.76, 2.24, 5.60 with s22 = 2.24; the Y − X matrix; B, x = 4 and y = −4) and the quiz key all check.

## Reuse
Practice and Try It avoid the Lesson Quiz items and the Topic Form A/B items this lesson feeds apart from the note above.

## Checks that passed
- **Pages:** 6/13/2/2/1 (packet / teacher / Three Reads / Three Reads key), matching STATUS.md; the key is 1 page; no day sections; no overflow seen in the page renders.
- **Three Reads (2-1):** the textbook stem is copied word for word in plain type; only the debate question is bold; the steps collect evidence for both sides and no step settles the claim; the key grades the rule and its use, not which side the student picks.
- **Pointers:** the quiz key's "taught by" lines and the teacher notes name the right Examples, Try Its and Practice items.

## ROBERT
- **ROBERT:** Carried from the ready file (all of its ROBERT lines stand; the ones that need a call): Form A 2 box a should be 0.60 (printed 0.06), Form A 11 box b should be −1 (printed −2), and Form B 2's key is shifted one box. Example 4 (zero matrix) is cut, so Form A 11 and quiz item 5 are untaught; put it back (about 1 page) or accept. The warm-up's TE tables swap red and blue.

## Re-check (Nov 19, 2026, 10:50 AM ET, Grok)

Result: **cleared.** 0 must-fix, 0 should-fix remaining.

- Should-fix 1 (Three Reads bold): **fixed.** On page 1, "right 50 pixels and up 100 pixels", "Mia says:" and "Leo says:" are plain type. A font check of page 1 finds bold only in the title, the column heads and the debate question.
- Also changed: *Performance Task* now prints in italics, the Part C question on page 1 has its *Part C* label, and Parts A and B on page 2 changed from bold to italic labels. All match the TE word for word.
- Teacher text only: the topic note now says Form A 11 (X plus the zero matrix) is taught by adding corresponding entries (Example 3A, Try It 3a, Practice 3). The words "zero matrix" come from the cut Example 4. Practice 3's note flags its one shared answer entry as not a reuse.

**Values and files:** Student packet and quiz text are unchanged apart from the above. PDFs rebuilt 10:28 to 10:29 after the 10:26 .tex. Pages 6/2/2/1, the same as before. No overflow.

- **ROBERT:** Carried: Form A 11's words "zero matrix" are not taught (Example 4 is cut). This is part of your topic-wide Form A decision (ruling 18).

## Re-check, Ruling 18 (Nov 19, 2026, 12:49 PM ET, Grok)

Result: **cleared.** 0 must-fix, 0 should-fix.

- Ruling 18 point 4: the zero-matrix box (K = [[9, −4], [−7, 3]], K + (−K) = 0) teaches Form A 11's words "opposite" and "zero matrix". The student packet is still 6 pages. This closes the carried ROBERT item from the 10:50 re-check.

Batch checks (all passed): the student and teacher page counts match the -ready table; quiz 2 pages; Three Reads 2 pages, key 1 page; no PDF older than its .tex; no text closer than 0.3 in to an edge apart from the Three Reads self-check line (20 pt, unchanged from the cleared build); no "Day 2" anywhere; Three Reads page 1 is bold only in the title, headers, debate question and figure labels. Athena files unchanged since the 12:44 PM ET pull.

## Dec 5, 2026 fade rebuild (Curriculum, Dec 5, 2026, ET)

Rule: Robert's Dec 5 decision (12:26 AM ET): fade progressively but keep the packet at its current student page count; no Examples, Try Its or Practice cut. Removed scaffolds move to teacher-only \tnote "steps to walk aloud" notes.

- **What changed:** Dec 5 progressive-fade rebuild (teacher; same rules as 2-3 and 2-4): a scaffold used in an earlier Example is never repeated, and no Try It shows a scaffold. Anchors: Example 1 (rows, columns, a_ij, equal matrices), Example 2 (scalar product, entry by entry) and Example 3A (sum, entry by entry). Example 3B keeps only the difference matrix (Part A modeled the entry-by-entry frame). Try It 2 loses its cue. Practice frames and check cues move to the teacher copy as walk-aloud notes. Language-goal words: matrix, element, row, column, dimensions, scalar, corresponding. Key sentences (teacher addition, not TE): 1. The dimensions of a matrix are rows by columns. 2. Element $a_{ij}$ is in row $i$ and column $j$. 3. Scalar multiplication multiplies every element by the same number. 4. To add or subtract matrices, I combine corresponding elements. Pre-fade backup: school/backups/10-1_prefade_2026-12-04/.
- **Removed from the student copy (now walk-aloud \tnote):** Try It 2; Example 3B; Practice 1; Practice 2; Practice 3; Practice 4.
- **Page-bottom sentences (teacher addition, not TE):** "The dimensions of a matrix are rows by columns. Element $a_{ij}$ is in row $i$ and column $j$." / "Scalar multiplication multiplies every element by the same number." / "To add or subtract matrices, I combine corresponding elements.". The last page ends with one "Say it:" line holding all of them.
- **Layout:** top/bottom margin 0.6 in to 0.5 in (as in 2-3 and 2-4) so each page keeps its quoted line. Box and spacing notes: packet 6pp, TR done. (global: top/bottom margin 0.5in now in fade.py).
- **Goals / IXL lint:** goals written with \goals{learning}{language}; hidden \ixlrow rows added in an \iffalse block.
- **Three Reads:** Step 1's P + [ ] = [ ] frames and Step 2's P + n[ ] frame repeat packet Examples 2 and 3A (scalar multiple, entry-by-entry sum) and are cut; the result-matrix answer spaces stay. The test's given expression is the problem's new motion and stays. The cut lines are in the key ("Moved from the student sheet"). The three reads, the sentence starters Sheet 2 pages, key 1 page.

| | Before | After |
|---|---|---|
| Student pages | 6 | 6 (checker --max-pages 6) |
| Teacher PDF pages | (see earlier entry) | 14 |
| Checker | | ok=True |

Backup: `backups\10-1_prefade_2026-12-04\`. Not committed or pushed.
