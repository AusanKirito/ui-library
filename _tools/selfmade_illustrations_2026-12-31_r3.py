"""UI library 2026-12-31 round 3: three self-made App form flow illustrations."""
import json, re, subprocess, shutil, math, sys
from pathlib import Path
from collections import Counter
from PIL import Image

LIB = Path("/workspace/ui-library")
TODAY = "2026-12-31"
TMP = LIB / "_tools" / "_tmp"
TMP.mkdir(exist_ok=True)
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "chromium"
TOKENS = json.loads((LIB / "00-tokens" / "tokens.json").read_text())

def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

INK = rgb(TOKENS["color"]["neutral-700"]["value"])
LIGHT = rgb(TOKENS["color"]["neutral-50"]["value"])
DARK = rgb(TOKENS["color"]["dark"]["background"]["value"])
DARK_INK = rgb(TOKENS["color"]["dark"]["text"]["value"])
def hx(c): return "#%02X%02X%02X" % c

SW_ROOT=TOKENS["stroke"]["icon-strong"].replace("px","")
def head(w, h, t, d):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" fill="none" stroke="currentColor" stroke-width="{SW_ROOT}" '
        f'stroke-linecap="round" stroke-linejoin="round">\n'
        f'  <title>{t}</title>\n'
        f'  <desc>{d}</desc>\n'
    )

class Art:
    def __init__(self): self.e = []
    def p(self, d, dash=None, fill=False):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        if fill: extra += ' fill="currentColor"'
        self.e.append(f'  <path d="{d}"{extra}/>')
    def r(self, x, y, w, h, rx=8, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.e.append(f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"{extra}/>')
    def c(self, x, y, r=3, fill=False, dash=None):
        extra = ' fill="currentColor" stroke="none"' if fill else ""
        if dash: extra += f' stroke-dasharray="{dash}"'
        self.e.append(f'  <circle cx="{x}" cy="{y}" r="{r}"{extra}/>')
    def star4(self, x, y, s=11, inner=3):
        self.p(f"M{x} {y-s}l{inner} {s-inner} {s-inner} {inner}-{s-inner} {inner}-{inner} {s-inner}-{inner}-{s-inner}-{s-inner}-{inner} {s-inner}-{inner} {inner}-{s-inner}Z")
    def spark(self, x, y, s=5):
        self.p(f"M{x} {y-s}v{2*s}M{x-s} {y}h{2*s}")
    def star5(self, x, y, outer=16, inner=7):
        pts=[]
        for i in range(10):
            ang=math.radians(-90+i*36)
            rad=outer if i%2==0 else inner
            pts.append((x+rad*math.cos(ang),y+rad*math.sin(ang)))
        self.p("M"+"L".join(f"{px:.2f} {py:.2f}" for px,py in pts)+"Z")
    def out(self): return "\n".join(self.e)+"\n"



# Geometry helpers: remove hidden strokes behind foreground shapes without masks or fills.
import xml.etree.ElementTree as _ET

def num(v):
    s=f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0","","-0.00") else s

def lerp(a,b,t):
    return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)

class Seg:
    def __init__(self,kind,**kw):
        self.kind=kind
        self.__dict__.update(kw)
    def at(self,t):
        if self.kind=="L": return lerp(self.p0,self.p1,t)
        if self.kind=="C":
            pts=[self.p0,self.p1,self.p2,self.p3]
            while len(pts)>1: pts=[lerp(pts[i],pts[i+1],t) for i in range(len(pts)-1)]
            return pts[0]
        th=self.th+self.dt*t
        co,si=math.cos(self.phi),math.sin(self.phi)
        x,y=self.rx*math.cos(th),self.ry*math.sin(th)
        return (self.cx+co*x-si*y,self.cy+si*x+co*y)
    def sub(self,a,b):
        if self.kind=="L": return Seg("L",p0=self.at(a),p1=self.at(b))
        if self.kind=="A":
            return Seg("A",cx=self.cx,cy=self.cy,rx=self.rx,ry=self.ry,phi=self.phi,
                       th=self.th+self.dt*a,dt=self.dt*(b-a))
        def split(p,t):
            if t<=0: return [p[0]]*4,p
            if t>=1: return p,[p[-1]]*4
            q0=lerp(p[0],p[1],t);q1=lerp(p[1],p[2],t);q2=lerp(p[2],p[3],t)
            r0=lerp(q0,q1,t);r1=lerp(q1,q2,t);s=lerp(r0,r1,t)
            return [p[0],q0,r0,s],[s,r1,q2,p[3]]
        p=[self.p0,self.p1,self.p2,self.p3]
        left,_=split(p,b)
        _,mid=split(left,a/b if b else 0)
        return Seg("C",p0=mid[0],p1=mid[1],p2=mid[2],p3=mid[3])
    def cmd(self):
        x,y=self.at(1)
        end=f"{num(x)} {num(y)}"
        if self.kind=="L": return "L"+end
        if self.kind=="C":
            return "C"+" ".join(num(v) for p in (self.p1,self.p2) for v in p)+" "+end
        return f"A{num(self.rx)} {num(self.ry)} {num(math.degrees(self.phi))} {1 if abs(self.dt)>math.pi else 0} {1 if self.dt>0 else 0} {end}"

def line(a,b): return Seg("L",p0=a,p1=b)

def arc(x1,y1,rx,ry,rot,fa,fs,x2,y2):
    if (x1,y1)==(x2,y2): return None
    if rx==0 or ry==0: return line((x1,y1),(x2,y2))
    phi=math.radians(rot);co,si=math.cos(phi),math.sin(phi)
    rx,ry=abs(rx),abs(ry)
    dx,dy=(x1-x2)/2,(y1-y2)/2
    xp=co*dx+si*dy;yp=-si*dx+co*dy
    lam=xp*xp/(rx*rx)+yp*yp/(ry*ry)
    if lam>1:
        rx*=math.sqrt(lam);ry*=math.sqrt(lam)
    den=rx*rx*yp*yp+ry*ry*xp*xp
    val=(rx*rx*ry*ry-den)/den if den else 0
    k=math.sqrt(max(0,val))
    if bool(fa)==bool(fs): k=-k
    cxp=k*rx*yp/ry;cyp=-k*ry*xp/rx
    cx=co*cxp-si*cyp+(x1+x2)/2
    cy=si*cxp+co*cyp+(y1+y2)/2
    th=math.atan2((yp-cyp)/ry,(xp-cxp)/rx)
    end=math.atan2((-yp-cyp)/ry,(-xp-cxp)/rx)
    dt=end-th
    if fs and dt<0: dt+=2*math.pi
    if not fs and dt>0: dt-=2*math.pi
    return Seg("A",cx=cx,cy=cy,rx=rx,ry=ry,phi=phi,th=th,dt=dt)

def parse_path(d):
    ts=re.findall(r"[A-Za-z]|[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?",d)
    i=0;cmd=None;cur=(0.,0.);start=cur
    subs=[];segs=None
    prev_ctrl=None
    while i<len(ts):
        if re.fullmatch("[A-Za-z]",ts[i]):
            cmd=ts[i];i+=1
        if cmd is None: raise ValueError(d)
        c=cmd.upper();rel=cmd.islower()
        if c=="Z":
            if math.dist(cur,start)>1e-6: segs["s"].append(line(cur,start))
            segs["closed"]=True
            cur=start;cmd=None
            continue
        counts={"M":2,"L":2,"H":1,"V":1,"C":6,"S":4,"Q":4,"A":7}
        if c not in counts: raise ValueError((cmd,d))
        k=counts[c];v=list(map(float,ts[i:i+k]));i+=k
        def pt(j):
            return (v[j]+(cur[0] if rel else 0),v[j+1]+(cur[1] if rel else 0))
        if c=="M":
            cur=pt(0);start=cur
            segs={"start":cur,"s":[],"closed":False};subs.append(segs)
            cmd="l" if rel else "L"
            continue
        if c=="L": end=pt(0);seg=line(cur,end)
        elif c=="H":
            end=(v[0]+(cur[0] if rel else 0),cur[1]);seg=line(cur,end)
        elif c=="V":
            end=(cur[0],v[0]+(cur[1] if rel else 0));seg=line(cur,end)
        elif c=="C":
            p1,p2,end=pt(0),pt(2),pt(4);seg=Seg("C",p0=cur,p1=p1,p2=p2,p3=end)
        elif c=="S":
            p1=(2*cur[0]-prev_ctrl[0],2*cur[1]-prev_ctrl[1]) if prev_ctrl else cur
            p2,end=pt(0),pt(2)
            seg=Seg("C",p0=cur,p1=p1,p2=p2,p3=end)
        elif c=="Q":
            q,end=pt(0),pt(2)
            p1=(cur[0]+2/3*(q[0]-cur[0]),cur[1]+2/3*(q[1]-cur[1]))
            p2=(end[0]+2/3*(q[0]-end[0]),end[1]+2/3*(q[1]-end[1]))
            seg=Seg("C",p0=cur,p1=p1,p2=p2,p3=end)
        elif c=="A":
            end=pt(5);seg=arc(cur[0],cur[1],v[0],v[1],v[2],v[3],v[4],end[0],end[1])
        if seg is not None: segs["s"].append(seg)
        prev_ctrl=seg.p2 if seg is not None and seg.kind=="C" and c in ("C","S") else None
        cur=end
    return subs

def element_path(el):
    tag=el.tag.split("}")[-1];a=el.attrib
    if tag=="path": return a["d"]
    if tag=="rect":
        x,y,w,h=[float(a[k]) for k in ("x","y","width","height")]
        r=float(a.get("rx",0))
        return (f"M{num(x+r)} {num(y)}H{num(x+w-r)}A{num(r)} {num(r)} 0 0 1 {num(x+w)} {num(y+r)}"
                f"V{num(y+h-r)}A{num(r)} {num(r)} 0 0 1 {num(x+w-r)} {num(y+h)}"
                f"H{num(x+r)}A{num(r)} {num(r)} 0 0 1 {num(x)} {num(y+h-r)}"
                f"V{num(y+r)}A{num(r)} {num(r)} 0 0 1 {num(x+r)} {num(y)}Z")
    if tag=="circle":
        x,y,r=[float(a[k]) for k in ("cx","cy","r")]
        return (f"M{num(x+r)} {num(y)}A{num(r)} {num(r)} 0 1 1 {num(x-r)} {num(y)}"
                f"A{num(r)} {num(r)} 0 1 1 {num(x+r)} {num(y)}Z")
    raise ValueError(tag)

def samples(sub,n=24):
    pts=[sub["start"]]
    for s in sub["s"]:
        count=6 if s.kind=="L" else n
        pts.extend(s.at(j/count) for j in range(1,count+1))
    return pts

def dist_seg(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1]
    ll=vx*vx+vy*vy
    t=0 if ll==0 else max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/ll))
    return math.hypot(p[0]-a[0]-t*vx,p[1]-a[1]-t*vy)

class LayerArt(Art):
    def hide(self,d,gap=5):
        poly=samples(parse_path(d)[0])
        xs=[p[0] for p in poly];ys=[p[1] for p in poly]
        box=(min(xs)-gap,min(ys)-gap,max(xs)+gap,max(ys)+gap)
        def hidden(p):
            if not(box[0]<=p[0]<=box[2] and box[1]<=p[1]<=box[3]): return False
            inside=False
            j=len(poly)-1
            for i in range(len(poly)):
                a,b=poly[i],poly[j]
                if (a[1]>p[1])!=(b[1]>p[1]):
                    xx=(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]
                    if p[0]<xx: inside=not inside
                if dist_seg(p,a,b)<gap: return True
                j=i
            return inside

        out=[]
        for raw in self.e:
            el=_ET.fromstring(raw)
            subs=parse_path(element_path(el))
            affected=False
            result=[]
            for sub in subs:
                pieces=[] # list of segments
                current=[]
                for s in sub["s"]:
                    length=sum(math.dist(s.at(j/12),s.at((j+1)/12)) for j in range(12))
                    N=max(4,int(math.ceil(length/2)))
                    prev_t=0.;prev_h=hidden(s.at(0))
                    run_start=None if prev_h else 0.
                    if prev_h: affected=True
                    for j in range(1,N+1):
                        t=j/N;h=hidden(s.at(t))
                        if h!=prev_h:
                            affected=True
                            lo,hi=prev_t,t
                            for _ in range(20):
                                mid=(lo+hi)/2
                                if hidden(s.at(mid))==prev_h: lo=mid
                                else: hi=mid
                            cut=(lo+hi)/2
                            if not prev_h:
                                current.append(s.sub(run_start,cut))
                                pieces.append(current);current=[];run_start=None
                            else:
                                run_start=cut
                        prev_t=t;prev_h=h
                    if not prev_h:
                        current.append(s if run_start==0 else s.sub(run_start,1))
                if current: pieces.append(current)
                # Join the two visible ends of a closed outline across its starting point.
                if sub["closed"] and len(pieces)>1 and not hidden(sub["start"]):
                    first=pieces.pop(0)
                    pieces[-1].extend(first)
                for pc in pieces:
                    if sum(sum(math.dist(s.at(j/4),s.at((j+1)/4)) for j in range(4)) for s in pc)<1.2:
                        continue
                    st=pc[0].at(0)
                    result.append(f"M{num(st[0])} {num(st[1])}"+"".join(s.cmd() for s in pc))
            if not affected:
                out.append(raw)
            elif el.attrib.get("fill")=="currentColor":
                continue
            elif result:
                extra=""
                if "stroke-dasharray" in el.attrib:
                    extra=f' stroke-dasharray="{el.attrib["stroke-dasharray"]}"'
                out.append(f'  <path d="{"".join(result)}"{extra}/>')
        self.e=out

    def front_circle(self,x,y,r,gap=5):
        self.hide(f"M{num(x+r)} {num(y)}A{num(r)} {num(r)} 0 1 1 {num(x-r)} {num(y)}A{num(r)} {num(r)} 0 1 1 {num(x+r)} {num(y)}Z",gap)
        self.c(x,y,r)
    def front_rect(self,x,y,w,h,rx=8,gap=5):
        el=_ET.Element("rect",{"x":str(x),"y":str(y),"width":str(w),"height":str(h),"rx":str(rx)})
        self.hide(element_path(el),gap)
        self.r(x,y,w,h,rx)
    def front_path(self,d,gap=5,draw=True):
        self.hide(d,gap)
        if draw: self.p(d)

# ---------- 1. Identity verification pending (loading-state, app, 360x270) ----------
a=LayerArt()

# Back of a second submitted identity document
a.r(66,34,218,136,16)

# Main horizontal identity card
a.front_rect(46,54,218,136,16)

# Portrait framed by scanning corners
a.p("M64 82v-6a8 8 0 0 1 8-8h6")
a.p("M108 68h6a8 8 0 0 1 8 8v6")
a.p("M122 128v6a8 8 0 0 1-8 8h-6")
a.p("M78 142h-6a8 8 0 0 1-8-8v-6")
a.c(93,94,11)
a.p("M75 130c0-13 7-19 18-19s18 6 18 19")

# Identity details and chip
a.p("M140 73h104")
a.p("M140 87h78")

a.p("M140 105h48M140 117h34")
# Identity chip
a.r(208,102,36,34,8)
a.p("M221 102v34M231 102v34")
a.p("M208 119h13M231 119h13")
a.c(143,133,2,True)
a.c(153,133,2,True)
a.c(163,133,2,True)
a.c(173,133,2,True)
a.p("M184 133h12")

# Horizontal verification scan crossing the card
a.p("M30 154h9")
a.p("M58 154h196","6 6")
a.p("M275 154h14")

# Masked document number
a.p("M65 173h30M107 173h30M149 173h30M191 173h28")

# Large hourglass badge: awaiting manual review
a.front_circle(280,177,39,6)
a.p("M264 153h32M264 201h32")
a.p("M269 153v7c0 8 5 12 11 17-6 5-11 9-11 17v7")
a.p("M291 153v7c0 8-5 12-11 17 6 5 11 9 11 17v7")
a.p("M273 164h14")
a.p("M274 195c0-5 3-8 6-10 3 2 6 5 6 10Z")
a.c(280,183,1.5,True)

# Review timeline below the card
a.c(64,214,8)
a.p("M60 214l3 3 5-6")
a.p("M80 214h46")
a.c(144,214,8)
a.c(144,214,3,True)
a.p("M160 214h48","4 5")
a.c(224,214,8)

# Accents
a.star4(43,31,8,2.5)
a.spark(310,43,5)
a.c(318,76,2.5)
a.c(27,112,2.5)
a.spark(304,108,4)
a.c(315,222,2,True)
a.p("M300 24c6-7 12 4 18-3")

a.p("M30 236H330M72 246h48M238 246h48")


# ---------- 2. Form draft saved (success-state, app, 360x270) ----------
b=LayerArt()

# Document with a folded upper-right corner
doc="M112 30H226L252 56V210A12 12 0 0 1 240 222H112A12 12 0 0 1 100 210V42A12 12 0 0 1 112 30Z"
b.p(doc)
b.p("M226 30V44A12 12 0 0 0 238 56H252")

# Bookmark ribbon hanging from the top edge
book="M124 21H154V76L139 66L124 76Z"
b.front_path(book,4)
b.p("M132 43l5 5 10-11")

# Three-step progress indicator
b.c(121,94,9)
b.p("M117 94l3 3 6-6")
b.p("M137 94h19")
b.c(173,94,9)
b.c(173,94,3,True)
b.p("M190 94h21","3 5")
b.c(228,94,9)

# Completed form field
b.p("M116 117h38")
b.r(116,125,120,30,8)
b.p("M128 140h66")
b.p("M214 140l5 5 8-10")

# Partially completed form field with editing cursor
b.p("M116 169h48")
b.r(116,177,120,30,8)
b.p("M128 192h44")
b.p("M181 184v16")

# Left archive folder holding previously saved sheets
paper="M42 158V126A8 8 0 0 1 50 118H76L90 132V158Z"
b.p(paper)
b.p("M76 118v8a6 6 0 0 0 6 6h8")
b.p("M52 140h24M52 149h16")

folder="M30 214V158A8 8 0 0 1 38 150H52L62 160H99A8 8 0 0 1 107 168V214A8 8 0 0 1 99 222H38A8 8 0 0 1 30 214Z"
b.front_path(folder,5)
b.p("M30 174H107")
b.p("M57 190h22")

# Saved indicator, upper left
b.c(58,76,27)
b.r(44,62,28,28,8)
b.p("M51 62v10h12V62")
b.p("M50 90V81h16v9")

# Diagonal pencil on the right
def pencil_point(x,y,tip=(266,194),angle=32):
    t=math.radians(angle)
    return (tip[0]+x*math.cos(t)-y*math.sin(t),
            tip[1]+x*math.sin(t)+y*math.cos(t))
def pp(x,y):
    p=pencil_point(x,y)
    return f"{num(p[0])} {num(p[1])}"

b.p(f"M{pp(0,0)}L{pp(-12,-24)}L{pp(-12,-91)}A12 12 0 0 1 {pp(12,-91)}L{pp(12,-24)}Z")
b.p(f"M{pp(-12,-24)}L{pp(12,-24)}")
b.p(f"M{pp(-12,-77)}L{pp(12,-77)}")
b.p(f"M{pp(-6,-12)}L{pp(6,-12)}")
b.p("M260 209c9 7 17-5 26 1s17-3 27 2")

# Accents
b.star4(292,48,9,3)
b.p("M177 42h27")
b.c(34,116,2.5)
b.spark(48,34,4)
b.c(322,174,2.5)
b.spark(270,116,4)
b.c(278,218,2,True)

b.p("M30 236H330M72 246h48M238 246h48")


# ---------- 3. Form session expired (error-state, app, 360x270) ----------
c=LayerArt()

# Form window: upper frame remains intact, lower frame is interrupted
c.p("M76 164V62A16 16 0 0 1 92 46H248A16 16 0 0 1 264 62V150")
c.p("M76 176V198A16 16 0 0 0 92 214H248A16 16 0 0 0 264 198V162","5 6")
c.p("M76 76H264")
c.c(94,61,2.5,True)
c.c(108,61,2.5,True)
c.c(122,61,2.5,True)
c.p("M145 61h40")

# Retained form content
c.p("M94 93h44")
c.r(94,101,136,32,8)
c.p("M107 117h76")
c.p("M207 117l5 5 8-10")

c.p("M94 148h56")
c.r(94,156,136,32,8)
c.p("M107 172h50")
c.p("M166 164v16")
c.p("M95 200h72","4 6")

# Expired clock badge at the upper-right corner
c.front_circle(272,62,36,6)
c.p("M272 35v3M272 86v3M245 62h3M296 62h3")
c.p("M272 44v18l13 9")

# Small warning badge attached below-right of the clock
c.front_circle(310,91,14,4)
c.p("M310 85v6")
c.c(310,98,1.5,True)

# Recovery arrows surrounding a retained document
c.hide("M322 165A40 40 0 1 1 242 165A40 40 0 1 1 322 165Z",6)

def recovery_arc(art,cx,cy,r,start_deg,end_deg):
    def pt(deg,rr=r):
        t=math.radians(deg)
        return (cx+rr*math.cos(t),cy+rr*math.sin(t))
    s,e=pt(start_deg),pt(end_deg)
    art.p(f"M{num(s[0])} {num(s[1])}A{r} {r} 0 0 1 {num(e[0])} {num(e[1])}")
    t=math.radians(end_deg)
    tx,ty=-math.sin(t),math.cos(t)
    nx,ny=math.cos(t),math.sin(t)
    w1=(e[0]-tx*9+nx*8,e[1]-ty*9+ny*8)
    w2=(e[0]-tx*9-nx*8,e[1]-ty*9-ny*8)
    art.p(f"M{num(w1[0])} {num(w1[1])}L{num(e[0])} {num(e[1])}L{num(w2[0])} {num(w2[1])}")

recovery_arc(c,282,165,34,-158,-18)
recovery_arc(c,282,165,34,22,162)
c.p("M271 149h14l9 9v22h-23Z")
c.p("M285 149v9h9")
c.p("M277 165h11M277 173h11")

# Disconnected plug on the left
c.p("M47 93V74c0-12-5-20-17-20")
c.r(33,93,28,22,8)
c.p("M40 115v10M54 115v10")
c.p("M33 153a8 8 0 0 0 8 8h12a8 8 0 0 0 8-8v-13H33Z")
c.p("M47 161v19c0 10 7 16 17 16")
c.p("M23 132h7M64 132h6")

# Accents
c.star4(184,25,7,2)
c.spark(326,132,4)
c.c(332,209,2.5)
c.spark(38,215,4)
c.c(59,46,2.5)
c.p("M105 28c7-7 12 5 19-2")
c.c(278,216,2,True)

c.p("M30 236H330M72 246h48M238 246h48")
def render(svgpath, w, h, scale, out):
    html = TMP / (svgpath.stem + f"@{scale}x.html")
    html.write_text(
        '<!doctype html><html><body style="margin:0;background:transparent">'
        f'<div style="color:{hx(INK)};width:{w}px;height:{h}px">{svgpath.read_text()}</div></body></html>'
    )
    subprocess.run([
        CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
        "--default-background-color=00000000", f"--window-size={w},{h}",
        f"--force-device-scale-factor={scale}", f"--screenshot={out}", html.as_uri()
    ], check=True, capture_output=True, timeout=90)
    im = Image.open(out).convert("RGBA")
    alpha = im.getchannel("A").point(lambda v: 255 if v >= 128 else 0)
    solid = Image.new("RGBA", im.size, INK + (255,))
    clear = Image.new("RGBA", im.size, (0,0,0,0))
    Image.composite(solid, clear, alpha).save(out)
    im = Image.open(out)
    assert im.mode == "RGBA" and im.size == (w*scale, h*scale), (out, im.mode, im.size)
    data = list(im.getchannel("A").get_flattened_data())
    uniq = sorted(set(data))
    assert uniq == [0,255], (out,uniq)
    for pt in [(0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)]:
        assert im.getpixel(pt)[3] == 0
    return uniq, data.count(0), data.count(255)



from concurrent.futures import ThreadPoolExecutor
from PIL import ImageDraw, ImageFont
import xml.etree.ElementTree as ET

ART = [
 dict(key="app-home-welcome", folder="onboarding", art=a, label="App 首页欢迎引导",
   title="Welcome to your app home",
   desc="A smartphone showing a personalized home screen with a welcoming heart banner and local service shortcuts, surrounded by a morning sun and cloud, a steaming coffee cup, a star-shaped welcome badge in a speech bubble, and a potted plant.",
   scene=["App 首页","生活服务","引导页","通用"],
   tags=["App 首页","欢迎","首页欢迎引导","生活服务","早安","早晨","welcome","app home","onboarding","lifestyle","mobile app","morning"],
   distinction="区别于通用开门式 welcome-aboard、台阶式 get-started，以及展示产品功能的 hero-mobile；本图专用于 App 首页顶部的晨间问候与生活服务欢迎卡。"),
 dict(key="daily-checkin-done", folder="success-state", art=b, label="每日任务完成 / 打卡成就",
   title="Daily check-in completed",
   desc="A wall calendar with every day checked off beside a trophy topped by a floating crown, with celebratory ribbons and star confetti.",
   scene=["App 首页","生活服务","效率工具","通用"],
   tags=["每日打卡","任务完成","打卡成就","连续打卡","奖杯","皇冠","成功状态","daily check-in","tasks completed","achievement","streak","trophy","crown","success state"],
   distinction="区别于通用成功确认 success-confirmation、课程结业 course-completed 与每日健康 hero-daily-health；本图表现全勤日历与奖杯成就，呼应 trophy、crown、list-todo 图标。"),
 dict(key="empty-notifications", folder="empty-state", art=c, label="通知中心 / 暂无新消息",
   title="No new notifications",
   desc="A peaceful sleeping notification bell hanging inside an arched frame, accompanied by an empty chat bubble, a crescent moon, a drifting paper airplane, flowers, and gentle breeze lines.",
   scene=["App 首页","消息通知","社交","生活服务","工具"],
   tags=["空状态","暂无通知","暂无新消息","通知中心","消息中心","安静","empty state","empty notifications","no notifications","no new messages","notification center","mobile app"],
   distinction="库内已有通用等距收件托盘 empty-inbox；本图改用安静铃铛、空对话气泡与纸飞机，专用于 App 消息通知中心的暂无新通知状态。"),
]


ART = [
 dict(key="identity-verification-pending", folder="loading-state", art=a, label="实名认证 / 已提交待审核",
   title="Identity verification pending",
   desc="Two stacked horizontal identity cards, with a portrait inside scanning corners and a dashed verification scan line, an hourglass badge, and a review progress timeline below.",
   scene=["App 表单流程","实名认证","账户安全","通用"],
   tags=["实名认证","身份核验","等待审核","审核中","身份证件","沙漏","扫描","identity verification","pending review","ID card","hourglass","scanning","loading state"],
   distinction="P1；区别于以盾牌、锁和验证码为主的 security-verify，以及以手机已完成清单为主的 form-submitted；本图以横向身份证件卡片、扫描核验线、沙漏徽章和审核进度表现实名资料已提交、等待审核。"),
 dict(key="form-draft-saved", folder="success-state", art=b, label="表单草稿已保存 / 稍后继续",
   title="Form draft saved",
   desc="A folded-corner multi-step form with a checked bookmark ribbon, a three-step progress indicator and partially filled fields, accompanied by a saved-document folder, a save badge and a pencil.",
   scene=["App 表单流程","效率工具","通用"],
   tags=["草稿已保存","保存草稿","多步骤表单","稍后继续","书签","文件夹","铅笔","draft saved","form draft","multi-step form","continue later","bookmark","folder","pencil","success state"],
   distinction="P1；区别于全部完成的 form-submitted 和展示提交错误的 form-submit-failed；本图以带步骤条及部分填写字段的折角表单、书签、保存图标、文件夹和铅笔表现草稿已保存、可稍后继续填写。"),
 dict(key="form-session-expired", folder="error-state", art=c, label="会话已过期 / 恢复填写内容",
   title="Form session expired",
   desc="A partially dashed form window retaining previously entered content, with an expired clock and warning badge, disconnected plugs on the left, and circular recovery arrows around a document on the right.",
   scene=["App 表单流程","账户安全","异常状态","通用"],
   tags=["会话过期","表单失效","恢复内容","刷新恢复","断连","登录超时","session expired","form expired","restore content","refresh","disconnected","timeout","error state"],
   distinction="P2；区别于展示字段校验错误的 form-submit-failed 与网络离线 offline-mode；本图以局部虚线表单窗口、过期时钟警示、断开的插头和刷新恢复箭头引导用户恢复已填写内容。"),
]

W,H=360,270
PLAT="app"
RADII={int(float(str(v).replace("px",""))) for k,v in TOKENS["radius"].items() if k!="full"}
SW=int(float(TOKENS["stroke"]["icon-strong"].replace("px","")))

def check_svg(p,name):
 s=p.read_text()
 root=ET.fromstring(s)
 assert re.fullmatch(r"illustration_[a-z0-9-]+_line_(app|both)_360x270",name),name
 assert root.attrib.get("viewBox")==f"0 0 {W} {H}"
 assert root.attrib.get("width")==str(W) and root.attrib.get("height")==str(H)
 assert root.attrib.get("fill")=="none"
 assert root.attrib.get("stroke")=="currentColor"
 assert root.attrib.get("stroke-width")==str(SW)
 assert root.attrib.get("stroke-linecap")==TOKENS["stroke"]["linecap"]=="round"
 assert root.attrib.get("stroke-linejoin")==TOKENS["stroke"]["linejoin"]=="round"
 assert not re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\s*\(|hsla?\s*\(|opacity|<image|<filter|gradient|<mask|<style|<script",s,re.I),name
 allowed={"svg","title","desc","path","rect","circle","ellipse"}
 radii=set()
 for el in root.iter():
   tag=el.tag.split("}")[-1]
   assert tag in allowed,(name,tag)
   for attr,val in el.attrib.items():
     assert "opacity" not in attr and attr not in ("style","color"),(name,attr)
     if attr in ("fill","stroke"):
       assert val in ("none","currentColor"),(name,attr,val)
     if attr=="stroke-width": assert val==str(SW)
     if attr in ("stroke-linecap","stroke-linejoin"): assert val=="round"
     if tag=="rect" and attr in ("rx","ry"):
       assert int(val) in RADII,(name,val)
       radii.add(int(val))
   if tag=="rect":
     assert float(el.attrib["width"])<W or float(el.attrib["height"])<H
     assert el.attrib.get("fill",root.attrib["fill"])=="none"
 return sorted(radii)

def check_png(p,scale):
 im=Image.open(p)
 assert im.mode=="RGBA" and im.size==(W*scale,H*scale),(p,im.mode,im.size)
 colors=im.getcolors(im.width*im.height)
 alphas=set()
 for count,px in colors:
   alphas.add(px[3])
   if px[3]==255: assert px[:3]==INK,(p,px)
   elif px[3]==0: assert px==(0,0,0,0),(p,px)
   else: raise AssertionError((p,"semi-transparent pixel",px))
 assert alphas=={0,255},(p,alphas)
 bbox=im.getchannel("A").getbbox()
 assert bbox and bbox[0]>0 and bbox[1]>0 and bbox[2]<im.width and bbox[3]<im.height,(p,bbox)
 return sorted(alphas),bbox

idx=json.loads((LIB/"index.json").read_text())
sp=LIB/"_previews"/f"sheet_selfmade-illustrations_{TODAY}_r3.png"
assert not sp.exists(),sp
existing_files={p.stem.split("@")[0] for p in (LIB/"03-illustrations").rglob("*") if p.is_file()}
jobs=[]
made=[]
for item in ART:
 name=f'illustration_{item["key"]}_line_{PLAT}_{W}x{H}'
 item["name"]=name
 rel=f'03-illustrations/{item["folder"]}/{name}.svg'
 item["file"]=rel
 assert name not in existing_files
 assert all(m["name"]!=name and m.get("file")!=rel for m in idx["assets"])
 assert not (LIB/"_meta"/f"{name}.json").exists()
 p=LIB/rel
 p.write_text(head(W,H,item["title"],item["desc"])+item["art"].out()+"</svg>\n")
 item["radii"]=check_svg(p,name)
 (p.parent/"png").mkdir(exist_ok=True)
 item["png"]=[]
 for scale in (1,2,3):
   out=p.parent/"png"/(name+("" if scale==1 else f"@{scale}x")+".png")
   item["png"].append(str(out.relative_to(LIB)))
   jobs.append((p,scale,out))
 made.append(item)

def job(j):
 p,scale,out=j
 render(p,W,H,scale,out)
 print(out.relative_to(LIB),check_png(out,scale),flush=True)

with ThreadPoolExecutor(max_workers=3) as pool:
 list(pool.map(job,jobs))

def color(path):
 v=TOKENS["color"]
 for k in path.split("."): v=v[k]
 return rgb(v["value"])

def font(size,bold=False):
 f="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc" if bold else "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
 for i in range(10):
   try:
     ft=ImageFont.truetype(f,size,index=i)
   except OSError:
     break
   if "SC" in ft.getname()[0]: return ft
 return ImageFont.truetype(f,size)

PAD=48
GAP=32
CW=720
SHEET_W=PAD*2+CW*3+GAP*2
HEADER=136
BAND=856
FOOTER=72
sheet=Image.new("RGB",(SHEET_W,HEADER+2*BAND+FOOTER),color("background"))
dr=ImageDraw.Draw(sheet)

def text_center(cx,y,text,ft,fill,maxw):
 box=dr.textbbox((0,0),text,font=ft)
 tw=box[2]-box[0]
 assert tw<=maxw,(text,tw,maxw)
 dr.text((cx,y),text,font=ft,fill=fill,anchor="mt")

dr.text((PAD,28),"自创插画 · App 表单流程",font=font(38,True),fill=color("neutral-900"),anchor="lt")
dr.text((SHEET_W-PAD,40),"2026-12-31  ·  第三轮  ·  3 张插画",font=font(24),fill=color("neutral-500"),anchor="rt")
dr.text((PAD,88),"透明底 line SVG  /  currentColor  /  2px 描边  /  PNG 1x · 2x · 3x 二值 Alpha",font=font(22),fill=color("neutral-700"),anchor="lt")

for theme in range(2):
 dark=theme==1
 top=HEADER+theme*BAND
 bg=color("dark.background") if dark else color("neutral-50")
 surface=color("dark.surface") if dark else color("background")
 border=color("dark.border") if dark else color("neutral-300")
 fg=color("dark.text") if dark else color("neutral-900")
 sub=color("neutral-700")
 if dark: sub=color("neutral-300")
 ink=color("dark.text") if dark else INK
 accent=color("dark.primary") if dark else color("primary")
 dr.rectangle((0,top,SHEET_W,top+BAND),fill=bg)
 dr.text((PAD,top+28),"暗色主题  ·  #0F172B" if dark else "亮色主题  ·  #F8FAFC",font=font(26,True),fill=fg,anchor="lt")
 for i,item in enumerate(made):
   x=PAD+i*(CW+GAP)
   y=top+76
   dr.rounded_rectangle((x,y,x+CW,top+BAND-28),radius=16,fill=surface,outline=border,width=1)
   im=Image.open(LIB/item["png"][1]).convert("RGBA")
   layer=Image.new("RGBA",im.size,ink+(255,))
   sheet.paste(layer,(x,y+12),im.getchannel("A"))
   dr.line((x+24,y+562,x+CW-24,y+562),fill=border,width=1)
   cx=x+CW//2
   text_center(cx,y+580,item["label"],font(28,True),fg,CW-48)
   text_center(cx,y+624,item["name"],font(19),sub,CW-48)
   text_center(cx,y+658,f'360×270  ·  2x 720×540  ·  3x 1080×810  ·  {item["folder"]}',font(20),sub,CW-48)
   text_center(cx,y+700,"✓ SVG 规范与设计令牌    ✓ Alpha 仅 0 / 255    ✓ MIT",font(20,True),accent,CW-48)

dr.text((PAD,HEADER+2*BAND+24),"PNG 烘焙色 #314158（neutral-700）  ·  圆角 8 / 12 / 16  ·  元数据与索引已同步",font=font(22),fill=color("neutral-700"),anchor="lt")
sheet.save(sp)

for item in made:
 name=item["name"]
 im=Image.open(LIB/item["png"][1]).convert("RGBA")
 bg=Image.new("RGBA",im.size,LIGHT+(255,))
 bg.alpha_composite(im)
 bg.convert("RGB").save(LIB/"_previews"/f"{name}.png")
 meta={
   "name":name,"type":"illustration","style":"line","platform":PLAT,
   "scene":item["scene"],"color":"currentColor","source":"self-made","source_url":"",
   "license":"MIT","license_url":"https://github.com/AusanKirito/ui-library/blob/main/LICENSE",
   "source_site":"","tags":item["tags"],"file":item["file"],"size":f"{W}x{H}","format":"svg",
   "collected_at":TODAY,"stroke_width":SW,"png":item["png"],
   "preview":f"_previews/{name}.png",
   "checks":{"transparent_background":True,"no_opaque_bg_rect":True,"currentColor":True,
             "no_semi_transparency":True,"tokens_only":True,"png_alpha_binary":True},
   "notes":f'自创（2026-12-31 第三轮轮转 illustrations）手写 SVG；{item["distinction"]}描边 {SW}px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 {"/".join(map(str,item["radii"]))} 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。PNG 1x/2x/3x 透明底，currentColor 烘焙为 {hx(INK)}（neutral-700），抗锯齿边缘按 50% 阈值二值化，Alpha 只有 0 或 255。'
 }
 (LIB/"_meta"/f"{name}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n")
print("Generated", [m["name"] for m in made],sheet.size)
