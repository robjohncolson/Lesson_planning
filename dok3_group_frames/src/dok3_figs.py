
from dok3_common import *
import math
def interp(pts, n=12):
    out=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        for i in range(n):
            t=i/n; u=(1-math.cos(math.pi*t))/2
            out.append((x0+(x1-x0)*t, y0+(y1-y0)*u))
    out.append(pts[-1]); return out
def arrow(d, x0,y0,x1,y1, s, dash=True, w=1.2):
    ln=Line(x0*s,y0*s,x1*s,y1*s, strokeColor=colors.black, strokeWidth=w)
    if dash: ln.strokeDashArray=[3,2]
    d.add(ln)
    ang=math.atan2(y1-y0,x1-x0); a=0.35*s
    for da in (2.6,-2.6):
        pass
    p1=(x1*s, y1*s)
    p2=(x1*s - a*math.cos(ang-0.4), y1*s - a*math.sin(ang-0.4))
    p3=(x1*s - a*math.cos(ang+0.4), y1*s - a*math.sin(ang+0.4))
    d.add(Polygon([*p1,*p2,*p3], fillColor=colors.black, strokeColor=colors.black, strokeWidth=0.5))
def rocket_fig():
    s=16; d=Drawing(17*s, 10.6*s)
    oy=1.2   # shift up so ground fits
    def Y(y): return (y+oy)
    g=Group(); 
    d.add(Rect(0,0,17*s,10.6*s, fillColor=colors.HexColor("#FDF3E6"), strokeColor=None))
    ground=interp([(0,0.3),(2,0.3),(5,-0.1),(9,0.4),(13,0),(17,0.3)])
    pts=[]
    for x,y in ground: pts += [x*s, Y(y)*s]
    pts += [17*s,0, 0,0]
    d.add(Polygon(pts, fillColor=colors.HexColor("#E8B27A"), strokeColor=None))
    d.add(Polygon([11.5*s,Y(0.2)*s, 13.5*s,Y(2.2)*s, 15.5*s,Y(0.2)*s], fillColor=colors.HexColor("#E3B98B"), strokeColor=None))
    # rover
    d.add(Rect(1*s,Y(0.9)*s,2.6*s,0.9*s, fillColor=colors.HexColor("#B0B0B0"), strokeColor=colors.black, strokeWidth=0.6))
    for wx in (1.4,2.3,3.2): d.add(Circle(wx*s,Y(0.7)*s,0.32*s, fillColor=colors.black, strokeColor=None))
    d.add(Line(3.2*s,Y(1.8)*s,3.2*s,Y(2.7)*s, strokeColor=colors.black, strokeWidth=1.2)); d.add(Circle(3.2*s,Y(2.8)*s,0.2*s, fillColor=colors.grey, strokeColor=None))
    d.add(String(2.3*s,Y(-0.35)*s,"rover",fontName="Helvetica",fontSize=7.5,textAnchor="middle"))
    # astronaut
    d.add(Circle(7*s,Y(2.6)*s,0.75*s, fillColor=colors.white, strokeColor=colors.black, strokeWidth=1.2))
    d.add(Ellipse(7.2*s,Y(2.7)*s,0.42*s,0.3*s, fillColor=colors.HexColor("#B3B3F0"), strokeColor=None))
    d.add(Rect(6.4*s,Y(0.6)*s,1.2*s,1.3*s, fillColor=colors.white, strokeColor=colors.black, strokeWidth=1.2))
    d.add(Line(6.6*s,Y(0.6)*s,6.6*s,Y(0)*s, strokeColor=colors.black, strokeWidth=1.2)); d.add(Line(7.4*s,Y(0.6)*s,7.4*s,Y(0)*s, strokeColor=colors.black, strokeWidth=1.2))
    d.add(Line(7.6*s,Y(1.7)*s,8.2*s,Y(2.9)*s, strokeColor=colors.black, strokeWidth=1.2))
    d.add(Circle(8.3*s,Y(3.2)*s,0.25*s, fillColor=colors.HexColor("#E8541F"), strokeColor=None))
    arrow(d,8.3,Y(3.6),8.3,Y(7.6),s); arrow(d,8.9,Y(7.4),8.9,Y(3.6),s)
    d.add(Rect(9.5*s,Y(5.6)*s,7.3*s,0.95*s, rx=4, ry=4, fillColor=colors.white, strokeColor=colors.black, strokeWidth=0.7))
    d.add(String(9.8*s,Y(5.9)*s,"h(t) = −6t² + 24t + 6",fontName="DJ",fontSize=8.5))
    return d
def board_fig():
    s=13.5; d=Drawing(20*s, 9.0*s)
    d.add(Rect(0,0.6*s,20*s,8.4*s, fillColor=colors.HexColor("#F0F0F0"), strokeColor=colors.HexColor("#555555"), strokeWidth=1.3))
    oy=0.6
    def Y(y): return (y+oy)*s
    d.add(Line(1.5*s,Y(1.6),12.4*s,Y(1.6), strokeColor=colors.black, strokeWidth=1.2))
    d.add(Line(1.5*s,Y(1.2),1.5*s,Y(7.9), strokeColor=colors.black, strokeWidth=1.2))
    d.add(String(12.3*s,Y(2.0),"x (years)",fontName="Helvetica-Oblique",fontSize=8,textAnchor="end"))
    d.add(String(1.8*s,Y(7.5),"revenue",fontName="Helvetica",fontSize=8))
    for t,lab in [(3.5,1),(5.5,2),(7.5,3),(9.5,4),(11.5,5)]:
        d.add(Line(t*s,Y(1.45),t*s,Y(1.75), strokeColor=colors.black, strokeWidth=1))
        d.add(String(t*s,Y(0.95),str(lab),fontName="Helvetica",fontSize=7.5,textAnchor="middle"))
    d.add(String(1.2*s,Y(1.0),"0",fontName="Helvetica",fontSize=7.5,textAnchor="end"))
    d.add(Rect(1.55*s,Y(1.65),5.95*s,4.95*s, fillColor=colors.HexColor("#E6E6FA"), strokeColor=None))
    d.add(String(4.5*s,Y(5.7),"first three years",fontName="Helvetica",fontSize=7,textAnchor="middle"))
    d.add(String(4.5*s,Y(5.0),"of revenue data",fontName="Helvetica",fontSize=7,textAnchor="middle"))
    d.add(String(10*s,Y(3.7),"?",fontName="Helvetica",fontSize=34,fillColor=colors.HexColor("#777777"),textAnchor="middle"))
    d.add(Rect(7.0*s,Y(6.95),12.7*s,0.95*s, rx=4, ry=4, fillColor=colors.white, strokeColor=colors.black, strokeWidth=0.7))
    d.add(String(7.3*s,Y(7.25),"f(x) = −2x⁵ + 6x⁴ − x³ + 5x² + 6x + 50",fontName="DJ",fontSize=7.4))
    def person(x0, y0, label, arm_up=False, tie=False):
        d.add(Circle(x0*s,Y(y0+3.4),0.45*s, fillColor=None, strokeColor=colors.black, strokeWidth=1.1))
        for (a,b,c_,e) in [(0,2.95,0,1.3),(0,1.3,-0.5,0),(0,1.3,0.5,0)]:
            d.add(Line((x0+a)*s,Y(y0+b),(x0+c_)*s,Y(y0+e), strokeColor=colors.black, strokeWidth=1.1))
        if arm_up:
            d.add(Line(x0*s,Y(y0+2.5),(x0-1.4)*s,Y(y0+3.6), strokeColor=colors.black, strokeWidth=1.1)); d.add(Line(x0*s,Y(y0+2.5),(x0+0.6)*s,Y(y0+1.6), strokeColor=colors.black, strokeWidth=1.1))
        else:
            d.add(Line(x0*s,Y(y0+2.5),(x0-0.6)*s,Y(y0+1.6), strokeColor=colors.black, strokeWidth=1.1)); d.add(Line(x0*s,Y(y0+2.5),(x0+0.6)*s,Y(y0+1.6), strokeColor=colors.black, strokeWidth=1.1))
        d.add(String(x0*s,Y(y0-0.9),label,fontName="Helvetica",fontSize=7.5,textAnchor="middle"))
    person(15.2,1.2,"analyst",arm_up=True); person(18.3,1.2,"CEO")
    return d
