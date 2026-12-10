
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
W,H=letter
c=canvas.Canvas("/workspace/dok3-group-routine/DOK 3 Group Roles - Board.pdf",pagesize=letter)
c.setTitle("DOK 3 Group Roles - Board")
y=H-80
c.setFont("Helvetica-Bold",24); c.drawCentredString(W/2,y,"Group Roles: Stronger and Clearer"); y-=50
c.setFont("Helvetica-Bold",17); c.drawString(60,y,"Everyone works silently first."); y-=50
for r,d in [("Person 1","Explain the answer and why, using the frames."),
            ("Person 2","Explain the answer and why, using the frames."),
            ("Person 3","Judge between Person 1 and Person 2."),
            ("Person 4","Agree or disagree with Person 3, and say why.")]:
    c.setFont("Helvetica-Bold",17); c.drawString(60,y,r+":")
    c.setFont("Helvetica",17); c.drawString(165,y,d); y-=44
y-=16
c.setFont("Helvetica",17)
c.drawString(60,y,"One minute each."); y-=40
c.drawString(60,y,"For Question 2, switch who is Person 1."); y-=40
c.drawString(60,y,"Then the group writes one final claim together.")
c.save()
