import json, re, subprocess, shutil, math
from pathlib import Path
from collections import Counter
from PIL import Image

LIB = Path("/workspace/ui-library")
TODAY = "2026-12-29"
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

def head(w, h, t, d):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" fill="none" stroke="currentColor" stroke-width="2" '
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
    def spark(self, x, y, s=6):
        self.p(f"M{x} {y-s}v{2*s}M{x-s} {y}h{2*s}")
    def db(self, cx, top, rx, ry, h, tiers=3):
        l, rr = cx-rx, cx+rx
        self.e.append(f'  <ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}"/>')
        self.p(f"M{l} {top}V{top+h}A{rx} {ry} 0 0 0 {rr} {top+h}V{top}")
        for i in range(1, tiers):
            y = top + h*i/tiers
            self.p(f"M{l} {y:g}A{rx} {ry} 0 0 0 {rr} {y:g}")
        for i in range(tiers):
            y = top + h*(i+.5)/tiers + ry*.65
            self.c(l+16, round(y,1), 2.5, True)
            self.p(f"M{l+28} {y+ry*.25:g}h{rx*.65:g}")
    def arc(self, cx, cy, r, a0, a1):
        def pt(a):
            t=math.radians(a)
            return f"{cx+r*math.cos(t):.2f} {cy+r*math.sin(t):.2f}"
        large=1 if (a1-a0)%360>180 else 0
        self.p(f"M{pt(a0)}A{r} {r} 0 {large} 1 {pt(a1)}")
    def out(self): return "\n".join(self.e)+"\n"

# ---------- 1. Web admin data analytics ----------
a = Art()
a.p("M104 540H856M164 556h92M704 556h92")

# Central desktop analytics monitor
a.r(226, 78, 508, 370, 16)
a.p("M226 118H734")
for x in (250, 268, 286): a.c(x, 98, 3.5, True)
a.r(402, 90, 156, 16, 8)
a.c(706,98,7); a.c(706,98,2,True)
# toolbar filter icon
a.p("M660 92h24M666 98h12M670 104h4")

# KPI cards
for i, x in enumerate((246, 406, 566)):
    a.r(x, 136, 148, 64, 12)
    a.p(f"M{x+16} 154h52M{x+16} 176h36")
    if i == 0:
        a.p(f"M{x+78} 178l14-12 12 7 22-18M{x+116} 155h10v10")
    elif i == 1:
        a.p(f"M{x+84} 184v-12M{x+98} 184v-22M{x+112} 184v-16M{x+126} 184v-30")
    else:
        a.c(x+112, 168, 16)
        a.p(f"M{x+112} 158v10l7 5")

# Main combination chart
a.r(246, 216, 306, 212, 12)
a.p("M264 238h82")
a.c(444, 238, 4, True)
a.p("M454 238h24")
a.c(494, 238, 4)
a.p("M504 238h28")
a.p("M268 260V404H530")
for y in (282, 322, 362):
    a.p(f"M260 {y}h8")

bars = [(286, 58), (326, 82), (366, 68), (406, 104), (446, 88), (486, 124)]
# Hatch some bars for visual texture; draw bars first, trend uses separate visual lane.
# To avoid clutter, bars occupy the lower part and the trend remains above them.
# We'll draw a coherent combo: trend points sit above each bar.
bars = [(286, 42), (326, 62), (366, 50), (406, 76), (446, 66), (486, 94)]
for i,(x,h) in enumerate(bars):
    top=404-h
    a.p(f"M{x} 404V{top+8}a8 8 0 0 1 8-8h8a8 8 0 0 1 8 8V404")
    for yy in range(top+16, 398, 12):
        if i % 2 == 1:
            a.p(f"M{x+6} {yy+4}l12-8")
    a.p(f"M{x+12} 414v4")

pts=[(298,338),(338,318),(378,330),(418,302),(458,314),(498,276)]
for i in range(len(pts)-1):
    x1,y1=pts[i]; x2,y2=pts[i+1]
    dx,dy=x2-x1,y2-y1
    dist=math.hypot(dx,dy)
    ux,uy=dx/dist,dy/dist
    a.p(f"M{x1+ux*4:.2f} {y1+uy*4:.2f}L{x2-ux*4:.2f} {y2-uy*4:.2f}")
for i,(x,y) in enumerate(pts):
    a.c(x,y,4,fill=(i==len(pts)-1))

# Distribution panel
a.r(568, 216, 146, 212, 12)
a.p("M584 238h70")
# segmented donut
for a0,a1 in [(-90,90),(102,192),(204,258)]:
    a.arc(641,304,43,a0,a1)
    a.arc(641,304,27,a0,a1)
    for ang in (a0,a1):
        t=math.radians(ang)
        a.p(f"M{641+27*math.cos(t):.2f} {304+27*math.sin(t):.2f}L{641+43*math.cos(t):.2f} {304+43*math.sin(t):.2f}")
for i,y in enumerate((366,384,402)):
    a.c(590,y,3.5,fill=(i==0))
    a.p(f"M602 {y}h{[58,44,50][i]}M682 {y}h16")

# Monitor stand
a.p("M450 448l-8 44M510 448l8 44")
a.p("M404 508h152a8 8 0 0 0 0-16H404a8 8 0 0 0 0 16Z")



# Left upper: analytics filter panel
a.r(62, 110, 132, 142, 16)
a.p("M80 136h60")
a.p("M156 128h20l-8 10v9l-4 3v-12Z")
for y,k in [(166,112),(194,146),(222,100)]:
    a.p(f"M80 {y}H{k-6}M{k+6} {y}H176")
    a.c(k,y,6)

# Left lower database
a.db(128, 352, 58, 18, 132, 3)
a.p("M128 266V312", dash="4 8")
a.p("M120 306l8 8 8-8")

# Data flow connectors
a.p("M202 184h16")
a.p("M196 392h20")
a.p("M210 386l6 6-6 6")

# Right upper: insight magnifier card
a.r(766, 110, 132, 158, 16)
a.p("M784 132h64")
a.c(824, 184, 30)
a.c(824, 184, 23)
a.p("M812 190l8-9 7 6 10-13")
a.p("M842 208l23 23a5 5 0 0 0 7-7l-23-23")
a.p("M784 248h94")

# Right lower: exported analytics report
a.p("M782 314h72l36 36v140a12 12 0 0 1-12 12h-96a12 12 0 0 1-12-12V326a12 12 0 0 1 12-12Z")
a.p("M854 314v28a8 8 0 0 0 8 8h28")
a.p("M788 340h44M788 356h28")
a.p("M788 438V380M788 438h84")
a.p("M800 438v-20h12v20M822 438v-34h12v34M844 438v-48h12v48")
a.r(788, 456, 84, 28, 8)
a.p("M804 464v12M799 472l5 5 5-5M820 470h36")

a.p("M742 190h16")
a.p("M742 400h20")
a.p("M756 394l6 6-6 6")

# Foreground plants flanking monitor stand
for cx in (334, 626):
    a.p(f"M{cx-20} 510h40l-6 30h-28Z")
    a.p(f"M{cx} 510v-32")
    a.p(f"M{cx} 496c-22 0-30-12-30-26 18 0 30 10 30 26Z")
    a.p(f"M{cx} 486c20-2 30-14 30-28-18 0-30 12-30 28Z")

a.spark(480,48,7)
a.spark(210,52,5)
a.spark(750,52,5)
a.spark(62,300,5)
a.spark(914,292,5)
a.spark(44,468,5)
a.spark(914,466,5)
a.c(128,78,3,True)
a.c(832,78,3,True)
a.c(210,486,3,True)
a.c(748,486,3,True)

# ---------- 2. Web admin data synchronization failure ----------
b = Art()
b.p("M48 322H432M86 336h54M340 336h54")

# Source database
b.db(108, 142, 62, 18, 136, 3)

# Destination data table
b.r(310, 118, 124, 188, 16)
b.p("M310 148H434")
for x in (326,338,350):
    b.c(x,133,2.5,True)
b.p("M326 166h50")
# table rows
for i,y in enumerate((182,212,242)):
    if i == 1:
        b.r(324,y,96,22,8,dash="4 5")
        b.p("M334 219l8 8M342 219l-8 8M352 223h52")
    else:
        b.r(324,y,96,22,8)
        b.c(338,y+11,3)
        b.p(f"M350 {y+11}h{54 if i == 0 else 42}")
b.p("M326 286h58M402 280h16M402 286h16M402 292h16")

# Warning triangle above broken connection
b.p("M233 54c3-5 11-5 14 0l43 72c3 6-1 13-8 13h-84c-7 0-11-7-8-13Z")
b.p("M240 78v25")
b.c(240,116,3,True)

# Disconnected plugs
b.p("M170 214h18")
b.r(188,198,24,32,8)
b.p("M212 206h10M212 222h10")
b.r(264,198,24,32,8)
b.p("M288 214h22")
b.c(275,207,2,True)
b.c(275,221,2,True)
# Disruption marks around the disconnected plugs
b.p("M244 170l-7 15 10 4-7 15")
b.p("M224 184l-10-6M258 184l10-6M232 226l-5 8M250 226l5 8")

# Retry control beneath
b.c(240,270,25)
b.p("M252 258a17 17 0 1 0 4 16")
b.p("M253 249v11h-11")
b.p("M194 270h10M276 270h10")


# Record packet floating above source database
b.p("M88 62h32l16 16v30a8 8 0 0 1-8 8H88a8 8 0 0 1-8-8V70a8 8 0 0 1 8-8Z")
b.p("M120 62v16h16")
b.p("M92 88h30M92 102h20")

# Status card above destination
b.r(340,54,66,42,12)
b.c(356,75,7)
b.p("M356 72v3M356 78v.1M372 70h22M372 81h16")

b.spark(48,102,5)
b.spark(430,42,5)
b.spark(174,62,5)
b.spark(310,62,5)
b.c(30,270,3,True)
b.c(446,276,3,True)
b.spark(194,296,4)
b.spark(286,296,4)

# ---------- 3. Healthcare onboarding ----------
c = Art()
c.p("M46 322H434M88 336h52M340 336h52")

# Central medical kit handle
c.p("M208 150v-22a12 12 0 0 1 12-12h40a12 12 0 0 1 12 12v22")
c.p("M222 150v-18h36v18")

# Central medical kit
c.r(142,150,196,148,16)
c.p("M142 184h58M280 184h58")
c.r(200,174,80,90,12)
c.p("M232 190h16v21h21v16h-21v21h-16v-21h-21v-16h21Z")
c.p("M162 184v18a8 8 0 0 0 16 0v-18M302 184v18a8 8 0 0 0 16 0v-18")
c.p("M158 298v10h24v-10M298 298v10h24v-10")
c.p("M160 280h160")
c.p("M158 222h24M158 234h16M298 222h24M306 234h16")

# Heart monitor above the kit
c.r(150,40,180,60,12)
c.p("M166 70h36l10-18 14 36 12-28 8 10h68")

# Left: stethoscope with chest piece
c.c(46,88,6)
c.c(90,88,6)
c.p("M46 94v30c0 26 10 40 22 40s22-14 22-40V94")
c.p("M68 164v78c0 34 12 50 30 50s22-18 22-42v-12")
c.c(120,224,14)
c.c(120,224,7)

# Right: medicine bottle
c.r(358,132,62,24,8)
c.p("M370 140v8M382 140v8M394 140v8M406 140v8")
c.p("M366 156v14c0 8-10 10-10 22v88a12 12 0 0 0 12 12h42a12 12 0 0 0 12-12v-88c0-12-10-14-10-22v-14")
c.r(364,194,50,66,8)
c.p("M389 238c-4-4-14-11-14-20 0-10 10-13 14-5 4-8 14-5 14 5 0 9-10 16-14 20Z")
c.p("M378 249h22")

# Capsule at left foreground is avoided; place capsule upper right
c.e.append('  <g transform="rotate(-35 386 78)">')
c.r(360,65,52,26,12)
c.p("M386 65v26M394 72h10")
c.e.append('  </g>')

# Small round tablet / medical shield on upper left is stethoscope.
# Decorations
c.spark(46,214,5)
c.spark(122,42,5)
c.spark(344,42,4)
c.spark(430,128,4)
c.spark(120,112,5)
c.c(346,124,3,True)
c.c(136,132,3,True)
c.c(68,50,12)
c.p("M60 58l16-16")
c.c(46,282,3,True)

ART = [
 (
  "hero-data-analytics", "hero", "web", 960, 600,
  "Web admin data analytics hero",
  "A desktop analytics monitor displaying KPI cards, a combined bar and trend chart, and a segmented distribution chart, connected to data control sliders and a database on the left and an insight magnifier and exported report on the right.",
  a.out(),
  ["后台管理", "工具", "营销"],
  ["主视觉", "数据分析", "后台管理", "数据看板", "趋势分析", "报表", "hero", "data analytics", "admin dashboard", "charts", "reports"]
 ),
 (
  "data-sync-failed", "error-state", "web", 480, 360,
  "Data synchronization failed",
  "A source database disconnected from a destination data table, with separated cable plugs, a warning triangle, a missing table record, and a retry symbol.",
  b.out(),
  ["后台管理", "工具"],
  ["错误状态", "数据同步失败", "数据导入失败", "数据库", "后台管理", "重试", "error state", "data sync failed", "database", "admin", "retry"]
 ),
 (
  "healthcare-onboarding", "onboarding", "both", 480, 360,
  "Healthcare and daily wellness onboarding",
  "A central first-aid kit with a medical cross beneath a heart-rate monitor, accompanied by a stethoscope, a medicine bottle, and a capsule.",
  c.out(),
  ["医疗", "通用"],
  ["引导页", "医疗健康", "健康管理", "急救箱", "听诊器", "心率", "onboarding", "healthcare", "medical", "first aid", "stethoscope", "health monitoring"]
 ),
]

def render(svgpath, w, h, scale, out):
    html = TMP / (svgpath.stem + ".html")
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

def make_sheet(cells, sp):
    pad = 48
    W = sum(c.width for c in cells) + pad*(len(cells)+1)
    row_h = max(c.height for c in cells) + 80
    sheet = Image.new("RGB", (W, 2*row_h), LIGHT)
    sheet.paste(DARK, (0,row_h,W,2*row_h))
    x=pad
    for im in cells:
        y=(row_h-im.height)//2
        sheet.paste(im,(x,y),im)
        dark=Image.new("RGBA",im.size,DARK_INK+(255,))
        sheet.paste(dark,(x,y+row_h),im.getchannel("A"))
        x += im.width+pad
    sheet.save(sp)
    return sheet

import sys
if "--draft" in sys.argv:
    cells=[]
    for key,folder,plat,w,h,title,desc,bodytxt,scene,tags in ART:
        name=f"illustration_{key}_line_{plat}_{w}x{h}"
        p=TMP/(name+".svg")
        p.write_text(head(w,h,title,desc)+bodytxt+"</svg>\n")
        out=TMP/(name+"@2x.png")
        print(name, render(p,w,h,2,out))
        cells.append(Image.open(out).convert("RGBA"))
    make_sheet(cells,TMP/"illustration_r3_draft.png")
    sys.exit(0)

idx=json.load(open(LIB/"index.json"))
sp=LIB/"_previews"/f"sheet_selfmade-illustrations_{TODAY}_r3.png"
assert not sp.exists(), f"Preview already exists: {sp}"
for key,folder,plat,w,h,*_ in ART:
    name=f"illustration_{key}_line_{plat}_{w}x{h}"
    assert not (LIB/"03-illustrations"/folder/(name+".svg")).exists(), name
    assert all(m["name"]!=name for m in idx["assets"]), name

made=[]
for key,folder,plat,w,h,title,desc,bodytxt,scene,tags in ART:
    name=f"illustration_{key}_line_{plat}_{w}x{h}"
    rel=f"03-illustrations/{folder}/{name}.svg"
    svg=head(w,h,title,desc)+bodytxt+"</svg>\n"
    assert not re.search(r'#[0-9a-fA-F]{3,8}|rgb|opacity|<image|filter|gradient|<rect[^>]*width="%d"'%w,svg),name
    p=LIB/rel
    p.write_text(svg)
    pngs=[]
    for s in (1,2,3):
        out=p.parent/"png"/(name+("" if s==1 else f"@{s}x")+".png")
        print(str(out.relative_to(LIB)),f"{w*s}x{h*s}",render(p,w,h,s,out))
        pngs.append(str(out.relative_to(LIB)))
    im=Image.open(p.parent/"png"/(name+"@2x.png"))
    bg=Image.new("RGBA",im.size,LIGHT+(255,))
    bg.alpha_composite(im)
    bg.convert("RGB").save(LIB/"_previews"/f"{name}.png")
    meta={
      "name":name,"type":"illustration","style":"line","platform":plat,
      "scene":scene,"color":"currentColor","source":"self-made","source_url":"",
      "license":"MIT","license_url":"https://github.com/AusanKirito/ui-library/blob/main/LICENSE",
      "source_site":"","tags":tags,"file":rel,"size":f"{w}x{h}","format":"svg",
      "collected_at":TODAY,"stroke_width":2,"png":pngs,
      "preview":f"_previews/{name}.png",
      "checks":{"transparent_background":True,"no_opaque_bg_rect":True,"currentColor":True,
                "no_semi_transparency":True,"tokens_only":True,"png_alpha_binary":True},
      "notes":"自创（2026-12-29 r3 轮转 illustrations）手写 SVG；描边 2px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 8/12/16 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。PNG 1x/2x/3x 透明底，currentColor 烘焙为 #314158（neutral-700），抗锯齿边缘按 50% 阈值二值化，Alpha 只有 0 或 255。"
    }
    (LIB/"_meta"/f"{name}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n")
    idx["assets"].append(meta)
    made.append(name)

A=idx["assets"]
assert len({m["name"] for m in A})==len(A)
idx["count"]=len(A)
idx["generated"]=TODAY
idx["updated"]=TODAY
for k,field in [("counts_by_type","type"),("counts_by_source","source")]:
    counts=Counter(m[field] for m in A)
    idx[k]={name:counts[name] for name in list(idx[k])+[n for n in counts if n not in idx[k]]}
(LIB/"index.json").write_text(json.dumps(idx,ensure_ascii=False,indent=2)+"\n")

cells=[Image.open(LIB/m["png"][1]).convert("RGBA") for m in A if m["name"] in made]
sheet=make_sheet(cells,sp)
print("OK",made,idx["count"],sheet.size)
