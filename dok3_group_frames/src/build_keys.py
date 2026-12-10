
from dok3_common import *
from dok3_figs import *
ks = sty("k", fontSize=8.7, leading=11.2)
kh = sty("kh", fontName="Helvetica-Bold", fontSize=10.2, leading=12.5, spaceBefore=5, spaceAfter=2, textColor=colors.HexColor("#0B3C5D"))
kt = sty("kt", fontName="Helvetica-Bold", fontSize=14, leading=17)
def K(s): return P(s, ks)
def H_(s): return Paragraph(s, kh)
def frames_table(rows, w=CW):
    """rows: list of (frame text, sample)"""
    fs = sty("ft", fontSize=8.2, leading=10.3)
    data=[[Paragraph("<b>Frame</b>", fs), Paragraph("<b>Sample strong response</b>", fs)]]
    for a,b_ in rows: data.append([P(a, fs), P(b_, fs)])
    t=Table(data, colWidths=[w*0.36, w*0.64])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,colors.grey),("BACKGROUND",(0,0),(-1,0),HEADFILL),("VALIGN",(0,0),(-1,-1),"TOP"),
        ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4)]))
    return KeepTogether([t])
def kheader(title, src):
    h = Table([[Paragraph(title, kt), Paragraph("Teacher Key", sty("tk", fontName="Helvetica-Bold", fontSize=14, leading=17, alignment=2))]], colWidths=[CW*0.7, CW*0.3])
    h.setStyle(TableStyle([("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0)]))
    return [h, Spacer(1,3), K(src)]
def tbl(data, widths, hdr=True):
    t=Table(data, colWidths=widths)
    st=[("GRID",(0,0),(-1,-1),0.5,colors.black),("ALIGN",(0,0),(-1,-1),"CENTER"),("TOPPADDING",(0,0),(-1,-1),1.5),("BOTTOMPADDING",(0,0),(-1,-1),1.5)]
    if hdr: st.append(("BACKGROUND",(0,0),(-1,0),HEADFILL))
    t.setStyle(TableStyle(st)); return t
TS_ = sty("tc", fontSize=8.7, leading=11, alignment=1)

# ========================= 2-6 =========================
def key26():
    st=[]
    st += kheader("Lesson 2-6: DOK 3 – Problem 36 (Group Frames)",
      "Savvas enVision Algebra 2 (2024), Lesson 2-6 Practice &amp; Problem Solving item 36: Make Sense and Persevere, DOK 3 in the TE item analysis (the move is Examples 3 and 5). <b>From the TE:</b> the stem; TE part a is Step 3. <b>Added, not from the TE:</b> the astronaut’s “higher than 30 feet” claim, the Priya and Malik lines, Steps 1–2 (with h(0)), the Decide question, the 24-ft test, and the frames. <b>Routine:</b> Stronger and Clearer Each Time (MLR 1), run as a group: roles on the board; Question 1 and Question 2 each get a frame bank for Persons 1–2 and one for Persons 3–4; the group ends with one written claim. Frames never contain numbers or answers, so every sample below is what <u>students</u> fill in.")
    st += [H_("TE answers (all five parts, for reference)"),
      K("a. (30 ft above the surface) 2 seconds; b. (10 ft) about 0.2 and 3.8 seconds; c. (back to the surface) about 4.2 seconds; d. (Earth, g(t) = −16t² + 24t + 6, hits the ground) about 1.72 seconds; e. (Mars’ gravity to Earth’s) 3 : 8.")]
    st += [H_("Evidence steps, worked"),
      K("<b>Step 1:</b> {{h(0) = 6}}: the rock leaves the astronaut’s hand 6 ft above the surface. {{-6t^2 + 24t + 6 = 30}}, so {{-6t^2 + 24t - 24 = 0}}: {{a = -6}}, {{b = 24}}, {{c = -24}} (or {{t^2 - 4t + 4 = 0}}). <b>Step 2:</b> {{24^2 - 4(-6)(-24) = 576 - 576 = 0}}: one real solution. <b>Step 3:</b> {{t = (-24 ± 0)/(2(-6)) = 2}} seconds (TE part a). Common slip: keeping {{c = 6}} (not subtracting 30) gives {{576 + 144 = 720}}, the discriminant of {{h(t) = 0}} (the ground), and a wrong “yes, twice”.")]
    st += [H_("Question 1: Decide, Priya or Malik (what the group’s rule can be)"),
      K("<b>Evidence for Priya:</b> Step 3 gives a real time, {{t = 2}}, when {{h = 30}}; the rock really is 30 ft up; just before, {{h(1.9) = 29.94}}, it is still rising. <b>Evidence for Malik:</b> {{h(0) = 6}}, so the toss lifts the rock only {{30 - 6 = 24}} ft; and the discriminant is 0, so the rock is at 30 ft only once and is never above it. <b>Defensible rules</b> and the verdict each gives:"),
      K("• <b>Higher than H (above the surface)</b> means {{h(t) = H}} has two real solutions ({{b^2 - 4ac > 0}}: up past H, then down past it). {{D = 0}}, so the astronaut is wrong: Malik’s side, though not his reason. Priya would be right if the claim were “as high as 30 feet”, or the toss a little faster (with {{bt}} in place of {{24t}}, {{D = b^2 - 576 > 0}} when {{b > 24}})."),
      K("• <b>Reaching counts</b> ({{b^2 - 4ac ≥ 0}}, “at least 30”). Priya is right. Malik would be right if “higher than” means strictly above."),
      K("• <b>Measure the toss from the hand</b> (higher than 30 ft above the hand means {{h(t) = 36}}): {{-6t^2 + 24t - 30 = 0}}, {{D = 576 - 720 = -144 < 0}}, never. Malik is right; Priya would be right if height is measured from the surface and reaching counts."),
      K("<b>Grade the rule, not the side.</b> Look at the group’s final claim: is a rule stated, is it applied consistently, and does the group say when the other person would be right? Either Priya or Malik can earn full credit.")]
    st += [H_("Question 1: sample strong frames"),
      K("<b>Persons 1 and 2.</b> Person 1 takes Malik’s side with the strict rule; Person 2 would take Priya’s side with “reaching counts”, e.g. frame 1 “Priya is right because…”, frame 3 “…‘higher than’ means ‘at least’…”."),
      frames_table([
       ("I think ____ is right because ____.","Malik is right because the discriminant for {{h(t) = 30}} is 0, so the rock is at 30 ft only once."),
       ("My evidence is ____, which shows ____.","My evidence is {{b^2 - 4ac = 0}} and {{t = 2}}, which shows the rock touches 30 ft at 2 seconds and never goes above it."),
       ("My rule for “higher than” is ____, because ____.","My rule for “higher than” is that {{h(t) = H}} has two real solutions, because the rock has to go up past H and come back down."),
       ("Using my rule, ____ is right because ____.","Using my rule, Malik’s side is right (the astronaut is wrong) because {{D = 0}} means only one time at 30 ft."),
       ("____ would be right if ____.","Priya would be right if “higher than” meant “as high as”, so that reaching 30 counts."),
      ]), Spacer(1,3),
      K("<b>Persons 3 and 4.</b> Person 3 judges Person 1 against Person 2; Person 4 responds to Person 3."),
      frames_table([
       ("I agree / disagree with Person __ because ____.","I agree with Person 1 because “higher than 30” has to be above 30, and the rock only touches 30."),
       ("Person __ made a mistake when ____.","Person 2 made a mistake when they said reaching 30 is the same as going higher than 30."),
       ("It would be clearer to say ____.","It would be clearer to say “the rock reaches 30 ft at 2 seconds, but it never goes above it.”"),
       ("I agree / disagree with Person 3 because ____.","I agree with Person 3 because {{h(1.9) = h(2.1) = 29.94}}, both below 30."),
       ("We can check by ____.","We can check by trying a time near 2, like {{h(1.9) = 29.94}}."),
      ])]
    st += [H_("Question 2: Test your rule (24 ft)"),
      K("<b>Surface:</b> {{-6t^2 + 24t + 6 = 24}}, so {{-6t^2 + 24t - 18 = 0}} (or {{t^2 - 4t + 3 = 0}}); {{b^2 - 4ac = 576 - 432 = 144 > 0}}; {{t = 1}} and {{t = 3}}: higher than 24 ft (between 1 s and 3 s). <b>Hand:</b> 24 ft above the hand is {{h(t) = 30}}, Step 2’s equation: {{b^2 - 4ac = 0}}, reaches but is never higher. Mixed: the same 24 gives “yes” measured from the surface and “only touches” measured from the hand. A strict surface rule says yes; a strict hand rule says no; a “reaching counts” rule says yes both ways. A rule that never said where height is measured from has to be revised. Students write: Surface {{144}}, {{t = 1}} and {{3}}, higher? yes; Hand {{0}}, higher? no (only touches); the answer changed.")]
    st += [frames_table([
       ("I set h(t) equal to ____ and wrote ____ = 0.","I set {{h(t)}} equal to 24 and wrote {{-6t^2 + 24t - 18}} = 0."),
       ("The discriminant is ____, so there are __ real solutions.","The discriminant is 144, so there are 2 real solutions, {{t = 1}} and {{t = 3}}."),
       ("Measured from the surface, I found ____. Measured from the hand, I found ____.","Measured from the surface, I found the rock is above 24 ft between 1 s and 3 s. Measured from the hand, I found {{D = 0}}: it only touches."),
       ("When I changed where I measured from, ____ because ____.","When I changed where I measured from, the discriminant went from 144 to 0 because 24 ft above the hand is 30 ft above the surface, the top of the toss."),
       ("I would keep / change my rule because ____.","I would change my rule because it never said where height is measured from; now it says “height above the surface”."),
      ]), Spacer(1,3),
      frames_table([
       ("I agree / disagree with Person __ because ____.","I agree with Person 1 because the discriminants, 144 and 0, fit the rule: two solutions means higher, one means it only touches."),
       ("Person __ made a mistake when ____.","Person 2 made a mistake when they used {{h(t) = 24}} for the hand check instead of {{h(t) = 30}}."),
       ("Person 1 and Person 2 got the same / different ____ for ____.","Person 1 and Person 2 got different discriminants for the two ways of measuring: 144 and 0."),
       ("I agree / disagree with Person 3 because ____.","I agree with Person 3 because 24 ft above the hand is 30 ft above the surface, so the hand check has to use 30."),
       ("We can check by ____.","We can check by plugging in {{t = 2}}: {{h(2) = 30}}, exactly 24 above the hand."),
      ])]
    st += [H_("Sample final claim (Claim / Because)"),
      K("<b>Claim:</b> The astronaut’s toss does not go higher than 30 ft (height above the surface); it only reaches 30 ft. <b>Because:</b> {{h(t) = 30}} has discriminant 0, so the rock is at 30 ft once, at 2 seconds, and never above it. Priya would be right if “higher than 30” counted just reaching 30. <i>(An equally strong claim: “Priya is right, because we decided reaching counts: {{D ≥ 0}}; Malik would be right if it must be strictly higher.”)</i>"),
      H_("Self-check (student page)"),
      K("Lines 1–2 unchanged. Line 3 now reads: “My group wrote a rule for ‘higher than,’ tested it with numbers, and wrote one claim.”"),
      H_("Watch for"),
      K("“Right, it gets to 30 at 2 seconds and was still going up” (it is the top: {{h(1.9) = h(2.1) = 29.94}}); “{{D = 0}} means no solution”; a student who finds the vertex {{(2, 30)}} from {{t = -b/(2a)}} has a correct second argument (Lesson 2-2). Extension (the TE’s Earth function from part d): {{g(t) = 30}} gives {{D = -960 < 0}}; Earth’s top is {{g(0.75) = 15}} ft."),
      H_("DOK note"),
      K("Steps 1–3 are DOK 1–2 evidence gathering and may stay scaffolded; no step says whether the rock goes higher. The DOK 3 is the group’s rule in Question 1 (students create the criterion for “higher than” and say when the other side is right) and Question 2, where the same height gives two verdicts depending on where it is measured from. That is Example 5’s and district Q9’s idea (the discriminant counts solutions) in a context.")]
    return st

# ========================= 3-1 =========================
def key31():
    st=[]
    st += kheader("Lesson 3-1: DOK 3 – Problem 15 (Group Frames)",
      "Savvas enVision Algebra 2 (2024), Lesson 3-1 Practice &amp; Problem Solving item 15: Reason, DOK 3 in the TE item analysis, filed under Example 3; the move is Example 2’s end behavior. <b>From the TE:</b> the stem and its question, verbatim. <b>Added, not in the TE:</b> the Rosa and Tyler lines; “Who do you agree with…”; the word gloss; Steps 1–2; the test model {{g}}; the frames. <b>Routine:</b> Stronger and Clearer Each Time (MLR 1), run as a group: roles on the board; Question 1 and Question 2 each get a frame bank for Persons 1–2 and one for Persons 3–4; the group ends with one written claim. Frames never contain numbers or answers, so every sample below is what <u>students</u> fill in.")
    st += [H_("TE answer"), K("No; the end behavior of the function when {{x}} approaches infinity is negative infinity. The revenue earned by the company will be negative.")]
    st += [H_("Evidence steps, worked"),
      K("<b>1.</b> Leading term {{-2x^5}} (greatest exponent, not the largest coefficient {{6x^4}}): degree 5, odd; leading coefficient {{-2}}, negative; as {{x -> ∞}}, {{f(x) -> −∞}}. &nbsp; <b>2.</b> {{f(0) = 50}}, {{f(1) = 64}}, {{f(2) = 106}}, {{f(3) = 86}}, {{f(4) = -422}}. Years 0–3 are inside the data’s range; year 4 is a prediction. (The TE gives only the model, no data; treating {{f}} as matching the data in years 0–3 is an added assumption.) Peak near {{x ≈ 2.48}}, {{f ≈ 119.7}}; {{f}} turns negative near {{x ≈ 3.35}}.")]
    st += [H_("Question 1: Decide, Rosa or Tyler (what the group’s rule can be)"),
      K("<b>Evidence for Rosa:</b> {{f}} is positive in years 0–3 and ends above the start (50 to 86); year 4 is outside the data, and three years is very little data for a degree-5 model. <b>Evidence for Tyler:</b> the leading term {{-2x^5}} sends {{f(x) -> −∞}}; the revenue already fell from 106 to 86; {{f(4) = -422}}. <b>Defensible rules</b> and the verdict each gives:"),
      K("• <b>Trust the model’s end behavior: for large {{x}} the leading term wins.</b> Tyler is right on the direction (the TE’s answer: no). Rosa would be right if the model were wrong, or if the CEO cared only about the years in the data."),
      K("• <b>Trust a model only inside its data, or a little past it.</b> Rosa is right that the model cannot promise anything for year 10 (though year 3 already dipped). Tyler would be right if more years of data kept fitting the model."),
      K("• <b>Trust a model only while its predictions make sense in context</b> (TE Example 5’s Study Tip: limit the domain). Revenue cannot be {{-422}}, so Tyler’s number is not real and “out of business” goes too far; but the model does say revenue is falling soon after year 2, so expect trouble, not success. A split verdict."),
      K("<b>Grade the rule, not the side.</b> Look at the group’s final claim: is a rule stated, applied consistently, and does the group say when the other person would be right? Either Rosa or Tyler can earn full credit. Push on a rule with no limit in it (“when it fits the data”): <i>every</i> model here fits the data.")]
    st += [H_("Question 1: sample strong frames"),
      K("<b>Persons 1 and 2.</b> Person 1 takes Tyler’s side with the end-behavior rule; Person 2 would take Rosa’s side with “trust a model only inside its data”."),
      frames_table([
       ("I think ____ is right because ____.","Tyler is right because the leading term {{-2x^5}} makes {{f(x)}} go to {{−∞}} as {{x}} gets large."),
       ("My evidence is ____, which shows ____.","My evidence is {{f(4) = -422}} and a leading term with odd degree and negative coefficient, which shows the revenue keeps falling."),
       ("My rule for when to trust a model is ____, because ____.","My rule is: if the model is right, trust its end behavior, because for large {{x}} the leading term wins."),
       ("Using my rule, ____ is right because ____.","Using my rule, Tyler is right because the revenue already fell from 106 to 86 and {{f(4) = -422}}."),
       ("____ would be right if ____.","Rosa would be right if the model were wrong, or if the CEO only cared about years 0 to 3."),
      ]), Spacer(1,3),
      K("<b>Persons 3 and 4.</b> Person 3 judges Person 1 against Person 2; Person 4 responds to Person 3."),
      frames_table([
       ("I agree / disagree with Person __ because ____.","I agree with Person 1 because the leading term decides what happens for large {{x}}."),
       ("Person __ made a mistake when ____.","Person 2 made a mistake when they only looked at years 0 to 3: {{f(3) = 86}} is already lower than {{f(2) = 106}}."),
       ("It would be clearer to say ____.","It would be clearer to say “if the model is right, the revenue goes to {{−∞}}; the data only cover years 0 to 3.”"),
       ("I agree / disagree with Person 3 because ____.","I agree with Person 3 because 106 to 86 shows the revenue is already falling inside the data."),
       ("We can check by ____.","We can check by finding {{f(4)}} and {{f(5)}}: {{-422}} and {{-2420}}."),
      ])]
    st += [H_("Question 2: Test your rule, the second model g"),
      K("{{g(x) = x^5 - 6x^4 - 4x^3 + 53x^2 - 30x + 50 = f(x) + 3x(x-1)(x-2)(x-3)(x+2)}}, so {{g}} matches {{f}} in years 0–3:"),
      tbl([["x","0","1","2","3","4","5"],["f(x)","50","64","106","86","−422","−2420"],["g(x)","50","64","106","86","10","100"]], [50]+[44]*6),
      Spacer(1,3),
      K("Leading term {{x^5}}: {{g(x) -> ∞}}. {{g}} dips to about 1.7 near {{x ≈ 4.28}}, then grows. Mixed and counterintuitive: the same three years give the opposite future. {{g(4) = 10}} looks like Tyler’s “keeps falling”, then {{g(5) = 100}} turns it around. A rule that trusts the leading term must now add “if the model is right”; a rule built on the data alone cannot pick between {{f}} and {{g}}. That is Rosa’s point, and it does not make Tyler wrong about {{f}}. Students write: {{g(2) = 106}}, {{g(3) = 86}}, {{g(4) = 10}}, {{g(5) = 100}}, {{g(x) -> ∞}}; same future as {{f}}? no."),
      Spacer(1,3),
      frames_table([
       ("I found g(__) = __ and g(__) = __.","I found {{g(2) = 106}} and {{g(3) = 86}}; also {{g(4) = 10}}."),
       ("Models f and g are alike in years __ and different in years __.","Models {{f}} and {{g}} are alike in years 0 to 3 and different in years 4 and later."),
       ("As x gets large, g(x) goes to ____ because ____.","As {{x}} gets large, {{g(x)}} goes to {{∞}} because the leading term {{x^5}} has odd degree and a positive coefficient."),
       ("If the model is f, the prediction is ____; if the model is g, the prediction is ____.","If the model is {{f}}, the year-5 prediction is {{-2420}}; if the model is {{g}}, it is 100."),
       ("I would keep / change my rule because ____.","I would change my rule because “it fits the data” is not enough: both models fit the data but disagree about the future."),
      ]), Spacer(1,3),
      frames_table([
       ("I agree / disagree with Person __ because ____.","I agree with Person 1 because {{g(4) = 10}} and {{g(5) = 100}} really do show the opposite future from {{f}}."),
       ("Person __ made a mistake when ____.","Person 2 made a mistake when they said {{g}} keeps falling like {{f}}; {{g(5) = 100}} is higher than {{g(4) = 10}}."),
       ("Person 1 and Person 2 got the same / different ____ for ____.","Person 1 and Person 2 got the same values for {{g(2)}} and {{g(3)}}: 106 and 86."),
       ("I agree / disagree with Person 3 because ____.","I agree with Person 3 because the leading term {{x^5}} is positive, so {{g}} goes to {{∞}}, the opposite of {{f}}."),
       ("We can check by ____.","We can check by plugging 4 and 5 into {{g}} again, or by looking at the leading term."),
      ])]
    st += [H_("Sample final claim (Claim / Because)"),
      K("<b>Claim:</b> If {{f}} is the right model, Tyler is right: the CEO should not expect success. <b>Because:</b> the leading term {{-2x^5}} gives end behavior {{−∞}} and {{f(4) = -422}}; but {{g}} matches the same three years and goes to {{∞}}, so Rosa is right that three years of data cannot show which model is true. <i>(An equally strong claim can take Rosa’s side with a stated limit, e.g. “trust a model only a little past its data”.)</i>"),
      H_("Self-check (student page)"),
      K("Lines 1–2 unchanged. Line 3 now reads: “My group wrote a rule for when to trust a model, tested it with numbers, and wrote one claim.”"),
      H_("DOK note"),
      K("Steps 1–2 are DOK 1–2 evidence (end behavior as in Try It 2, district Q5’s idea; evaluating a polynomial) and may stay scaffolded; no step says what the numbers mean for the company. The DOK 3 is the group’s rule in Question 1 and the test, where the same data give two futures. Watch for the TE Common Error ({{6x^4}} as the leading term), which gives “both ends up”.")]
    return st

if __name__=="__main__":
    out="/workspace/dok3-group-routine/"
    build(out+"2-6 DOK 3 - Problem 36 - Group Frames - Answer Key.pdf", key26(), margin=0.5*inch)
    build(out+"3-1 DOK 3 - Problem 15 - Group Frames - Answer Key.pdf", key31(), margin=0.5*inch)
