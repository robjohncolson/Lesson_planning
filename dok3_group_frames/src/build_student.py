
import sys
from dok3_common import *
from dok3_figs import rocket_fig, board_fig
B = "__________"; b = "_____"; BB = "_______________"
body = sty("body", fontSize=9.8, leading=13)
bold = sty("bold", fontName="Helvetica-Bold", fontSize=9.8, leading=13)
small = sty("small", fontSize=8.6, leading=11)
def part(paras, pad=5): return [box(paras, CW, pad=pad), Spacer(1,5)]

# ---------- shared frame banks ----------
Q1_P12 = lambda rule: [
    f"I think {B} is right because {BB}.",
    f"My evidence is {B}, which shows {B}.",
    f"My rule for {rule} is {BB}, because {B}.",
    f"Using my rule, {B} is right because {B}.",
    f"{B} would be right if {BB}.",
]
Q1_P34 = [
    f"I agree / disagree with Person {b} because {B}.",
    f"Person {b} made a mistake when {BB}.",
    f"It would be clearer to say {BB}.",
    f"I agree / disagree with Person 3 because {BB}.",
    f"We can check by {BB}.",
]
Q2_P34 = [
    f"I agree / disagree with Person {b} because {B}.",
    f"Person {b} made a mistake when {BB}.",
    f"Person 1 and Person 2 got the same / different {B} for {B}.",
    f"I agree / disagree with Person 3 because {BB}.",
    f"We can check by {BB}.",
]
T12 = "Persons 1 and 2: Explain the answer and why"
T34 = "Persons 3 and 4: Judge and respond"
def qhead(txt): return Paragraph(txt, sty("qh", fontName="Helvetica-Bold", fontSize=11.5, leading=14, spaceBefore=2, spaceAfter=3))

def lesson26():
    st = []
    st += header("Lesson 2-6: DOK 3 – Problem 36", "Goes with Examples 3 and 5: what the discriminant tells you. Work with your group; the roles are on the board.",
        "I can explain what the discriminant tells me about a height using the words <i>standard form</i>, <i>discriminant</i>, <i>real solution</i> and <i>highest point</i>.", CW)
    d = rocket_fig(); d.hAlign = "CENTER"; st += [d, Spacer(1,5)]
    prob = [P("In a Mars trip simulation, an astronaut tosses a rock straight up. The function {{h(t)}} gives the rock’s height {{h}} (in feet) after {{t}} seconds. {{h(t) = -6t^2 + 24t + 6}} gives the rock’s height above the surface.", body),
            Spacer(1,3), P("The astronaut says, “On Mars, I can toss this rock higher than 30 feet.”", body), Spacer(1,3),
            P("Priya says: “The astronaut is right. The rock makes it all the way up to 30 feet, and that counts.”", body), Spacer(1,3),
            P("Malik says: “The astronaut is wrong. The rock leaves the astronaut’s hand 6 feet up, so the toss doesn’t carry it 30 feet.”", body), Spacer(1,4),
            P("<b>Who do you agree with, and when would the other person be right? Make a claim and support it with math.</b>", body), Spacer(1,3),
            P("<i>Collect your evidence on this page. Then work through Question 1 and Question 2 with your group.</i>", small)]
    st += part(prob, 6)
    st += part([P("<b>Collect your evidence. Step 1.</b> Find {{h(0)}} and say in a sentence what it means. Then set the height equal to 30 and write the equation in standard form, {{at^2 + bt + c = 0}}.", body), Spacer(1,8),
        P("{{h(0)}} = ________, which means ____________________________________________________________", body), Spacer(1,10),
        P("____________________ = 30 &nbsp;&nbsp; so &nbsp;&nbsp; ____________________ = 0", body), Spacer(1,2)])
    work = Table([[ [P("<i>Work:</i>", body), Spacer(1,135)], [P("Step 2: &nbsp;{{b^2 - 4ac}} = ____________", body), Spacer(1,13), P("Number of real solutions: ______", body), Spacer(1,13), P("Step 3:", body), Spacer(1,5), P("{{t}} = ____________ seconds", body)] ]], colWidths=[CW*0.56-10, CW*0.44-10])
    work.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),0)]))
    st += part([P("<b>Step 2. The discriminant.</b> Find {{b^2 - 4ac}} for your Step 1 equation. How many real solutions does it have?", body),
                P("<b>Step 3. When?</b> After how many seconds will the rock be 30 feet above the surface?", body), Spacer(1,4), work])
    st.append(PageBreak())
    # ---- page 2
    st += [qhead("Question 1: Decide")]
    st += part([P("<b>Priya or Malik?</b> Priya: “Right: it reaches 30.” &nbsp; Malik: “Wrong: it starts 6 ft up.”", body),
                P("Who do you agree with, and when would the other person be right? Use your numbers from Steps 1–3.", body), Lines(3, 17)], 5)
    st += [bank_pair(T12, Q1_P12("“higher than”"), T34, Q1_P34, CW), Spacer(1,9)]
    st += [qhead("Question 2: Test your rule")]
    st += part([P("<b>Test your group’s rule from Question 1.</b> Does the rock go higher than 24 feet? Set {{h(t) = 24}}, find {{b^2 - 4ac}} and solve. Then measure from the astronaut’s hand instead (24 feet above the hand is {{h(t)}} = ____).", body),
                Spacer(1,3), P("<i>Work:</i>", body), Spacer(1,40),
                P("Surface: &nbsp;{{b^2 - 4ac}} = ________, &nbsp;{{t}} = _____ and _____, &nbsp;higher? _____ &nbsp;&nbsp;&nbsp; Hand: &nbsp;{{b^2 - 4ac}} = ________, &nbsp;higher? _____", body), Spacer(1,6),
                P("Did the answer change? ______________ &nbsp;&nbsp; Does your rule still work? ________________________________", body)], 5)
    q2_12 = [
        f"I set {{{{h(t)}}}} equal to {B} and wrote {B} = 0.",
        f"The discriminant is {B}, so there are {b} real solutions.",
        f"Measured from the surface, I found {BB}. Measured from the hand, I found {BB}.",
        f"When I changed where I measured from, {BB} because {B}.",
        f"I would keep / change my rule because {BB}.",
    ]
    st += [bank_pair(T12, q2_12, T34, Q2_P34, CW), Spacer(1,8)]
    st += [final_claim(CW, ""), Spacer(1,6)]
    st += [selfcheck(["I can set a height equal to a number and write the equation in standard form.",
                      "I can use the discriminant to tell how many solutions there are.",
                      "My group wrote a rule for “higher than,” tested it with numbers, and wrote one claim."], CW)]
    return st

def lesson31():
    st = []
    st += header("Lesson 3-1: DOK 3 – Problem 15", "Goes with Example 2: end behavior from the degree and the leading coefficient. Work with your group; the roles are on the board.",
        "I can explain when to trust what a model predicts using the words <i>leading term</i>, <i>end behavior</i>, <i>model</i> and <i>prediction</i>.", CW)
    d = board_fig(); d.hAlign = "CENTER"; st += [d, Spacer(1,5)]
    prob = [P("An analyst for a new company used the first three years of revenue data to project future revenue for the company. The analyst predicts the function {{f(x) = -2x^5 + 6x^4 - x^3 + 5x^2 + 6x + 50}} will give the revenue after {{x}} years. Should the CEO expect the company to be successful? Explain.", body), Spacer(1,4),
            P("Rosa says: “Yes. The first three years look good: the revenue grew. A model made from three years of data can’t see that far ahead.”", body), Spacer(1,3),
            P("Tyler says: “No. The model says the company makes {{-422}} in year 4 and keeps losing more. It will go out of business.”", body), Spacer(1,4),
            P("<b>Who do you agree with, and when would the other person be right? Make a claim and support it with math.</b>", body), Spacer(1,4),
            P("<i>Words:</i> analyst = a person who studies data; revenue = the money a company takes in; project = predict from data; CEO = the head of the company.", small), Spacer(1,3),
            P("<i>Collect your evidence on this page. Then work through Question 1 and Question 2 with your group.</i>", small)]
    st += part(prob, 6)
    st += part([P("<b>Collect your evidence. Step 1.</b> The leading term of {{f}} and what it tells you.", body), Spacer(1,3), Lines(3, 24), Spacer(1,6),
                P("Leading term ________ &nbsp;&nbsp; degree ______ (odd / even) &nbsp;&nbsp; leading coefficient ______ (positive / negative)", body), Spacer(1,9),
                P("As {{x -> ∞}}, &nbsp;{{f(x) -> }} ____________", body), Spacer(1,2)])
    st += part([P("<b>Step 2.</b> Use a calculator to find {{f(0)}}, {{f(1)}}, {{f(2)}}, {{f(3)}} and {{f(4)}}, and write them in a sentence. Which of these years are inside the three years of data, and which are predictions?", body), Spacer(1,3), Lines(5, 24)])
    st.append(PageBreak())
    st += [qhead("Question 1: Decide")]
    st += part([P("<b>Rosa or Tyler?</b> Who do you agree with, and when would the other person be right? Use your numbers from Steps 1–2.", body), Lines(3, 17)], 5)
    st += [bank_pair(T12, Q1_P12("when to trust a model"), T34, Q1_P34, CW), Spacer(1,9)]
    st += [qhead("Question 2: Test your rule")]
    st += part([P("<b>Test your group’s rule from Question 1.</b> A second analyst’s model, {{g(x) = x^5 - 6x^4 - 4x^3 + 53x^2 - 30x + 50}}, gives the same revenue as {{f}} in years 0 to 3. Check {{g(2)}} and {{g(3)}}. Then use your rule.", body),
                Spacer(1,3), P("<i>Work:</i>", body), Spacer(1,38),
                P("{{g(2)}} = ______, &nbsp;&nbsp; {{g(3)}} = ______, &nbsp;&nbsp; {{g(4)}} = ______, &nbsp;&nbsp; {{g(5)}} = ______, &nbsp;&nbsp; as {{x -> ∞}}, &nbsp;{{g(x) -> }} ________", body), Spacer(1,6),
                P("Same future as {{f}}? ______________ &nbsp;&nbsp; Does your rule still work? ________________________________", body)], 5)
    q2_12 = [
        f"I found {{{{g(}}}}{b}{{{{)}}}} = {b} and {{{{g(}}}}{b}{{{{)}}}} = {b}.",
        f"Models {{{{f}}}} and {{{{g}}}} are alike in years {B} and different in years {B}.",
        f"As {{{{x}}}} gets large, {{{{g(x)}}}} goes to {B} because {BB}.",
        f"If the model is {{{{f}}}}, the prediction is {B}; if the model is {{{{g}}}}, the prediction is {B}.",
        f"I would keep / change my rule because {BB}.",
    ]
    st += [bank_pair(T12, q2_12, T34, Q2_P34, CW), Spacer(1,8)]
    st += [final_claim(CW, ""), Spacer(1,6)]
    st += [selfcheck(["I can find the leading term, the degree and the leading coefficient, and the end behavior.",
                      "I can evaluate a polynomial to check what a model predicts.",
                      "My group wrote a rule for when to trust a model, tested it with numbers, and wrote one claim."], CW)]
    return st

if __name__ == "__main__":
    out = "/workspace/dok3-group-routine/"
    build(out + "2-6 DOK 3 - Problem 36 - Group Frames.pdf", lesson26())
    build(out + "3-1 DOK 3 - Problem 15 - Group Frames.pdf", lesson31())
