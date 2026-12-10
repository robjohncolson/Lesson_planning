# DOK 3 "Group Frames" (Algebra 2)

Added 2026-12-10 (Robert approved 10:15 AM). **From now on this is the DOK 3 routine for Algebra 2 packets; it replaces Three Reads.** The old Three Reads files (`a2_<L>_threereads_p<N>.tex/.pdf` and `_key`) stay in the repo as the archive: they are not deleted, renamed or rewritten. Public repo: no student names, scores, IDs or roster data in anything here. Priya, Malik, Rosa and Tyler are invented story characters, not students.

## What it is
One DOK 3 problem per lesson, worked by a group of four. The problem and its evidence steps stay; the Three Reads prompts (First/Second/Third Read, sentence starters per read, Stronger and Clearer drafts) are gone.

- **Student sheet, 2 pages.** Header (Lesson, Name/Period), a "Goes with Example ..." line, a language goal, a diagram, the stem (plus word glosses where needed), the two characters' claims, then "Collect your evidence" (Steps 1-3 with work space).
- **Two questions:** **Question 1: Decide** (who does the group agree with, and when would the other person be right?) and **Question 2: Test your rule** (apply the group's rule to a changed case; does the rule still work?).
- **Frame banks.** Each question has two banks of 3-5 frames: **Persons 1 and 2: Explain the answer and why**, and **Persons 3 and 4: Judge and respond**. Frames never contain numbers, signs, the rule, or which side is right. Frames are sentence starters with blanks only.
- **Ends with one short written group claim** (Claim / Because), plus a self-check line.
- **Roles are not on the handout.** They sit on a separate smartboard page, `DOK 3 Group Roles - Board.pdf`: everyone works silently first; Persons 1 and 2 explain the answer and why using the frames; Person 3 judges between 1 and 2; Person 4 agrees or disagrees with 3 and says why; one minute each; for Question 2 switch who is Person 1; then the group writes one final claim together.
- **Teacher key** (separate PDF, never on a student page): TE answers, the worked evidence steps, the defensible rules and the verdict each gives, sample strong responses for every frame, a sample final claim, "Watch for" misconceptions, and a DOK note. Grading: grade the rule, not the side; either side can earn full credit.
- **Provenance.** Stem and the TE answer come from the TE item analysis. The characters' lines, the evidence steps, the Question 2 test case and the frames are teacher additions, labeled "Added, not from the TE" in the key. Do not present them as book content.

## Rules that carry over
- Language goal avoids "orally": use "explain to a partner" or "write a sentence explaining" (these goals open "I can explain ... using the words ...").
- Scaffold-fade rules still apply (see `CURRICULUM_DESIGN_RULES.md`): never repeat a scaffold that appeared in an earlier example, no look-back cues on the sheet; steps removed from the student page go in the teacher key.
- Never include student names, scores or roster data.
- Nothing here goes live (Schoology, OneNote, print) without Robert's approval of that specific file.

## Files
| File | What |
|---|---|
| `pdf/2-6 DOK 3 - Problem 36 - Group Frames.pdf` | 2-6 student sheet, 2 pages (TE Practice & Problem Solving item 36, with Examples 3 and 5; Mars rock, `h(t) = -6t^2 + 24t + 6`) |
| `pdf/2-6 DOK 3 - Problem 36 - Group Frames - Answer Key.pdf` | 2-6 teacher key, 2 pages |
| `pdf/3-1 DOK 3 - Problem 15 - Group Frames.pdf` | 3-1 student sheet, 2 pages (TE item 15, with Example 2; revenue model `f(x) = -2x^5 + 6x^4 - x^3 + 5x^2 + 6x + 50`) |
| `pdf/3-1 DOK 3 - Problem 15 - Group Frames - Answer Key.pdf` | 3-1 teacher key, 2 pages |
| `pdf/DOK 3 Group Roles - Board.pdf` | one-page smartboard roles sheet, shared by every Group Frames sheet |
| `src/build_student.py` | builds both student sheets (all text, frames, steps and the Question 2 cases live here) |
| `src/build_keys.py` | builds both teacher keys |
| `src/build_roles.py` | builds the Board roles page |
| `src/dok3_common.py`, `src/dok3_figs.py` | shared layout helpers and the diagrams |

## Rebuilding
The sources are Python (ReportLab) and were written on a Linux box: they register DejaVu Sans from `/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf` and write to `/workspace/dok3-group-routine/`. Before running them on Athena, change the font path and the output folder (`out=` in `build_student.py` and `build_keys.py`, the canvas path in `build_roles.py`). Put `dok3_common.py` and `dok3_figs.py` next to the builders on the import path. To add a lesson, add a new problem to `build_student.py` and its key to `build_keys.py`, verify every answer with a script, render with `pdftoppm -r 60` and look at every page.
