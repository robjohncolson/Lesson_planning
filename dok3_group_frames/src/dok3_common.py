
import re
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, Flowable, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Rect, Circle, Ellipse, Polygon, Line, String, PolyLine, Group
pdfmetrics.registerFont(TTFont("DJ", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
W, H = letter
HEADFILL = colors.HexColor("#C1E4F5")
SYM = "−≥≤→∞√≈≠∈"
def fixsyms(s):
    return "".join('<font name="DJ">%s</font>' % ch if ch in SYM else ch for ch in s)
def M(s):
    """math string: italic single letters, ^n superscripts, minus signs, DejaVu for symbols"""
    s = s.replace("&", "&amp;")
    s = s.replace("->", "→").replace("-", "−")
    s = re.sub(r"\^(\{[^}]*\}|[-−]?[0-9a-z]+)", lambda m: "\x01" + m.group(1).strip("{}") + "\x02", s)
    out = []
    for ch in s:
        if ch.isalpha() and ch.isascii(): out.append("<i>%s</i>" % ch)
        elif ch == "<": out.append("&lt;")
        elif ch == ">": out.append("&gt;")
        else: out.append(ch)
    r = "".join(out).replace("\x01", '<super size="6.5" rise="3.5">').replace("\x02", "</super>")
    return fixsyms(r)
def T(s):
    """text with inline math in {{...}}; also **bold**"""
    s = re.sub(r"\{\{(.+?)\}\}", lambda m: M(m.group(1)), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return fixsyms(s) if "{{" not in s else s
def T2(s):
    parts = re.split(r"(\{\{.+?\}\})", s)
    out = []
    for p in parts:
        if p.startswith("{{"): out.append(M(p[2:-2]))
        else:
            p = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", p)
            p = re.sub(r"\^(\{[^}]*\}|[-−]?[0-9a-z]+)", lambda m: "<super>" + m.group(1).strip("{}") + "</super>", p)
            out.append(fixsyms(p))
    return "".join(out)
def P(s, st): return Paragraph(T2(s), st)
BASE = ParagraphStyle("b", fontName="Helvetica", fontSize=9.5, leading=12.5)
def sty(name="x", **kw):
    d = dict(fontName="Helvetica", fontSize=9.5, leading=12.5); d.update(kw)
    return ParagraphStyle(name, **d)
class Lines(Flowable):
    def __init__(self, n, gap=19, width=None):
        super().__init__(); self.n=n; self.gap=gap; self.w=width
    def wrap(self, aw, ah):
        self.aw = self.w or aw; return self.aw, self.n*self.gap
    def draw(self):
        c=self.canv; c.setLineWidth(0.5); c.setStrokeColor(colors.black)
        for i in range(self.n):
            y=(self.n-i-1)*self.gap+3; c.line(0,y,self.aw,y)
def box(flowables, width, pad=5, bg=None):
    t = Table([[flowables]], colWidths=[width])
    st = [("BOX",(0,0),(-1,-1),0.9,colors.black),("LEFTPADDING",(0,0),(-1,-1),pad),("RIGHTPADDING",(0,0),(-1,-1),pad),
          ("TOPPADDING",(0,0),(-1,-1),pad-1),("BOTTOMPADDING",(0,0),(-1,-1),pad)]
    if bg: st.append(("BACKGROUND",(0,0),(-1,-1),bg))
    t.setStyle(TableStyle(st)); return t
def header(title, sub, goal, width):
    ts = sty("t", fontName="Helvetica-Bold", fontSize=15, leading=18)
    ns = sty("n", fontSize=10, alignment=2)
    h = Table([[Paragraph(title, ts), Paragraph("Name ____________________ &nbsp; Period ______", ns)]], colWidths=[width*0.50, width*0.50])
    h.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"BOTTOM"),("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0)]))
    return [h, Spacer(1,3), P(sub, sty("s", fontName="Helvetica-Oblique", fontSize=8.5, leading=10.5)), Spacer(1,2),
            P("<b>Language goal:</b> "+goal, sty("g", fontSize=8.5, leading=10.5)), Spacer(1,4)]
def bank_pair(title12, fr12, title34, fr34, width, fs=9.3):
    fst = sty("f", fontSize=fs, leading=fs+3.2, spaceAfter=5.5)
    hs = sty("h", fontName="Helvetica-Bold", fontSize=9.5, leading=11.5)
    cw = width/2
    c1 = [P(f, fst) for f in fr12]; c2 = [P(f, fst) for f in fr34]
    t = Table([[Paragraph(title12, hs), Paragraph(title34, hs)],[c1, c2]], colWidths=[cw, cw])
    t.setStyle(TableStyle([("BOX",(0,0),(-1,-1),0.9,colors.black),("LINEAFTER",(0,0),(0,-1),0.9,colors.black),
        ("BACKGROUND",(0,0),(-1,0),HEADFILL),("LINEBELOW",(0,0),(-1,0),0.6,colors.black),
        ("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,0),3),("BOTTOMPADDING",(0,0),(-1,0),3),("TOPPADDING",(0,1),(-1,1),6),("BOTTOMPADDING",(0,1),(-1,1),1)]))
    return t
def selfcheck(rows, width):
    st = sty("sc", fontSize=8.5, leading=10.5)
    data = [[P("<b>Self-check</b> (circle one):  1 = not yet,  2 = with help,  3 = on my own", st), ""]]
    for r in rows: data.append([P(r, st), Paragraph("1 &nbsp;&nbsp; 2 &nbsp;&nbsp; 3", st)])
    t = Table(data, colWidths=[width-80, 80])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.6,colors.black),("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
    return t
def final_claim(width, hint):
    st = sty("fc", fontSize=10, leading=14)
    box_ = box([P("<b>Our group's final claim</b> (write it together)", sty("fch", fontName="Helvetica-Bold", fontSize=10.5, leading=13)),
                Spacer(1,2), P("<b>Claim:</b>", st), Lines(1, 18), P("<b>Because:</b>", st), Lines(2, 18)], width, pad=6)
    return box_
def build(path, story, margin=0.5*inch):
    doc = BaseDocTemplate(path, pagesize=letter, leftMargin=margin, rightMargin=margin, topMargin=margin, bottomMargin=margin)
    doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(margin, margin, W-2*margin, H-2*margin, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)])])
    doc.build(story)
CW = W - 1.0*inch
