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
    def star4(self, x, y, s=11, inner=3):
        self.p(f"M{x} {y-s}l{inner} {s-inner} {s-inner} {inner}-{s-inner} {inner}-{inner} {s-inner}-{inner}-{s-inner}-{s-inner}-{inner} {s-inner}-{inner} {inner}-{s-inner}Z")
    def spark(self, x, y, s=5):
        self.p(f"M{x} {y-s}v{2*s}M{x-s} {y}h{2*s}")
    def db(self, cx, top, rx, ry, h, tiers=2):
        l, rr = cx-rx, cx+rx
        self.e.append(f'  <ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}"/>')
        self.p(f"M{l} {top}V{top+h}A{rx} {ry} 0 0 0 {rr} {top+h}V{top}")
        for i in range(1, tiers):
            y = top + h*i/tiers
            self.p(f"M{l} {y:g}A{rx} {ry} 0 0 0 {rr} {y:g}")
        for i in range(tiers):
            y = top + h*(i+.5)/tiers + ry*.55
            self.c(l+10, round(y,1), 2, True)
            self.p(f"M{l+18} {y+ry*.2:g}h{rx*.75:g}")
    def arc(self, cx, cy, r, a0, a1, dash=None):
        def pt(a):
            t=math.radians(a)
            return f"{cx+r*math.cos(t):.2f} {cy+r*math.sin(t):.2f}"
        large=1 if (a1-a0)%360>180 else 0
        self.p(f"M{pt(a0)}A{r} {r} 0 {large} 1 {pt(a1)}", dash=dash)
    def gear(self, cx, cy, r_in=9, r_mid=18, r_out=25, teeth=8):
        self.c(cx, cy, r_in)
        pts = []
        step = 360.0 / teeth
        for i in range(teeth):
            a0 = math.radians(i * step - 11)
            a1 = math.radians(i * step + 11)
            a2 = math.radians(i * step + step * 0.5 - 11)
            a3 = math.radians(i * step + step * 0.5 + 11)
            pts.append((cx + r_out * math.cos(a0), cy + r_out * math.sin(a0)))
            pts.append((cx + r_out * math.cos(a1), cy + r_out * math.sin(a1)))
            pts.append((cx + r_mid * math.cos(a2), cy + r_mid * math.sin(a2)))
            pts.append((cx + r_mid * math.cos(a3), cy + r_mid * math.sin(a3)))
        d = f"M{pts[0][0]:.2f} {pts[0][1]:.2f}" + "".join(f"L{x:.2f} {y:.2f}" for x, y in pts[1:]) + "Z"
        self.p(d)
    def out(self): return "\n".join(self.e)+"\n"

# ---------- 1. Empty table filter (empty-state, both, 480x360) ----------
a = Art()
# Ground baseline
a.p("M58 310H422M98 322h48M334 322h48")

# Center data table frame
a.r(134, 104, 212, 180, 16)
a.p("M134 134H346")
for x in (152, 164, 176):
    a.c(x, 119, 2.5, True)
# Active filter chip in header
a.r(266, 111, 64, 16, 8)
a.p("M276 119h28M313 116l6 6M319 116l-6 6")

# Table column header row
a.p("M134 160H346")
a.p("M152 147h34M212 147h44M284 147h40")
a.p("M194 144l3-3 3 3M194 150l3 3 3-3")

# Empty dashed table body
a.r(152, 176, 176, 92, 12, dash="5 5")
# Centered funnel inside empty body
a.p("M220 192h40l-14 17v15l-12 6v-21Z")
a.p("M206 244h68M220 256h40")

# Top-left filter chips card
a.r(50, 76, 66, 52, 12)
a.r(60, 86, 46, 16, 8)
a.p("M68 94h18M94 91l5 5M99 91l-5 5")
a.p("M62 114h34")
a.p("M116 102h18", dash="4 5")

# Top-right zero-result search magnifier
a.c(392, 96, 24)
a.p("M409 113l15 15")
a.p("M384 88l16 16M400 88l-16 16")
a.p("M346 104h16", dash="4 5")

# Bottom-left filter sliders card
a.r(52, 200, 64, 66, 12)
a.p("M62 222h12M86 222h20")
a.c(80, 222, 6)
a.p("M62 246h26M100 246h6")
a.c(94, 246, 6)

# Bottom-right reset filter circular arrow
a.p("M406 222a20 20 0 1 0 6 24")
a.p("M406 210v13h-13")
a.p("M356 234h12", dash="4 5")

# Decorations
a.star4(240, 56, 10, 3)
a.spark(176, 74, 5)
a.spark(308, 68, 5)
a.c(82, 162, 3)
a.c(414, 174, 3)
a.c(286, 86, 2)

# ---------- 2. System maintenance / service upgrade (error-state, both, 480x360) ----------
b = Art()
# Ground baseline
b.p("M58 310H422M98 322h48M334 322h48")

# Central server rack tower
b.r(158, 96, 164, 192, 16)
b.p("M158 156H322M158 216H322")

# Bay 1: status LEDs + vent slots
b.c(182, 126, 5, True)
b.c(200, 126, 5)
for x in (228, 240, 252, 264, 276, 288, 300):
    b.p(f"M{x} 118v16")

# Bay 2: upgrade progress bar
b.c(182, 186, 5, True)
b.c(200, 186, 5)
b.r(222, 178, 80, 16, 8)
b.p("M230 186h44")

# Bay 3: open maintenance hatch + upgrade arrow
b.r(176, 232, 128, 40, 8, dash="5 5")
b.p("M192 246h54M192 260h36")
b.p("M278 263v-20M271 250l7-7 7 7")

# Server rack feet
b.p("M180 288v10h24v-10M276 288v10h24v-10")

# Top-left gear badge
b.gear(92, 114, r_in=8, r_mid=18, r_out=25, teeth=8)
b.p("M126 114h24", dash="4 5")

# Top-right schedule clock badge
b.c(388, 110, 25)
b.p("M388 96v14l9 6")
b.p("M388 76v5M422 110h-5")
b.p("M330 110h24", dash="4 5")

# Bottom-left wrench tool card
b.r(56, 200, 72, 72, 12)
b.p("M91 232a11 11 0 0 1 15-14l-6 6 5 5 6-6a11 11 0 0 1-14 15l-18 18a4 4 0 0 1-6-6Z")

# Bottom-right security shield card
b.r(352, 200, 72, 72, 12)
b.p("M388 214l18 7v15c0 12-8 20-18 24-10-4-18-12-18-24v-15l18-7Z")
b.p("M380 237l5 5 11-11")

# Decorations
b.star4(240, 52, 10, 3)
b.spark(156, 66, 5)
b.spark(324, 66, 5)
b.c(74, 166, 3)
b.c(408, 168, 3)
b.c(142, 256, 2)

# ---------- 3. Loading analytics dashboard (loading-state, web, 480x360) ----------
c = Art()
# Ground baseline
c.p("M58 310H422M98 322h48M334 322h48")

# Central web browser dashboard
c.r(116, 94, 248, 188, 16)
c.p("M116 124H364")
for x in (134, 146, 158):
    c.c(x, 109, 2.5, True)
c.r(198, 101, 88, 16, 8)
c.p("M212 109h42")

# 3 KPI skeleton cards
for x in (132, 206, 280):
    c.r(x, 138, 66, 32, 8)
    c.p(f"M{x+12} 149h24M{x+12} 160h38")

# Bottom-left chart skeleton panel
c.r(132, 182, 138, 84, 12)
c.p("M146 196v56h110")
for i, (bx, bh) in enumerate([(158, 18), (182, 32), (206, 24), (230, 42)]):
    top = 252 - bh
    dash = "4 4" if i == 3 else None
    c.p(f"M{bx} 252V{top+6}a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6V252", dash=dash)

# Bottom-right circular spinner panel
c.r(282, 182, 66, 84, 12)
c.c(315, 214, 17, dash="4 5")
c.arc(315, 214, 17, -90, 110)
c.c(315, 197, 2.5, True)
c.p("M296 245h38M304 255h22")

# Top-left live telemetry pulse card
c.r(44, 82, 56, 46, 12)
c.p("M53 105h8l5-10 6 20 5-12 4 2h10")
c.p("M100 105h16", dash="4 4")

# Top-right syncing arrows badge
c.arc(406, 104, 21, -155, -20)
c.p("M426 88v10h-10")
c.arc(406, 104, 21, 25, 160)
c.p("M386 120v-10h10")
c.p("M364 104h16", dash="4 4")

# Bottom-left mini database cylinder
c.db(72, 206, 24, 8, 52, 2)
c.p("M96 232h20", dash="4 4")

# Bottom-right streaming progress card
c.r(380, 204, 56, 60, 12)
c.c(395, 224, 2.5, True)
c.c(408, 224, 2.5, True)
c.c(421, 224, 2.5)
c.r(390, 240, 36, 12, 8)
c.p("M396 246h18")
c.p("M364 234h16", dash="4 4")

# Decorations
c.star4(240, 50, 10, 3)
c.spark(162, 66, 5)
c.spark(318, 66, 5)
c.c(72, 164, 3)
c.c(408, 166, 3)
c.c(102, 286, 2)

ART = [
 (
  "empty-table-filter", "empty-state", "both", 480, 360,
  "Empty table filter results",
  "A data table frame with an active filter chip in the header, column sort indicators, and a dashed empty body showing a funnel icon, flanked by a filter chip card on the top-left, a zero-result search magnifier on the top-right, filter sliders on the bottom-left, and a circular reset arrow on the bottom-right.",
  a.out(),
  ["后台管理", "数据分析", "工具", "通用"],
  ["空状态", "筛选无结果", "数据看板空态", "表格空状态", "后台管理", "筛选器", "重置筛选", "empty state", "empty table", "no filter results", "admin dashboard", "data table", "filter"]
 ),
 (
  "system-maintenance", "error-state", "both", 480, 360,
  "System maintenance and service upgrade",
  "A central three-bay server rack with status LEDs, an upgrade progress bar, and an open maintenance hatch with an upward upgrade arrow, flanked by a precision gear on the top-left, a schedule clock on the top-right, a wrench tool card on the bottom-left, and a security shield card on the bottom-right.",
  b.out(),
  ["后台管理", "系统", "安全", "通用"],
  ["系统维护", "服务升级", "运维", "服务器", "错误状态", "后台管理", "安全", "system maintenance", "service upgrade", "server rack", "devops", "downtime", "maintenance"]
 ),
 (
  "loading-analytics", "loading-state", "web", 480, 360,
  "Loading analytics dashboard",
  "A web analytics dashboard browser window displaying three KPI skeleton cards, a rising skeleton bar chart, and a circular loading spinner panel, connected to a live telemetry pulse card on the top-left, syncing arrows on the top-right, a database cylinder on the bottom-left, and a streaming progress card on the bottom-right.",
  c.out(),
  ["后台管理", "数据分析", "系统", "SaaS"],
  ["加载状态", "数据看板加载", "数据分析", "实时同步", "骨架屏", "后台管理", "Web", "loading state", "analytics loading", "dashboard skeleton", "data sync", "spinner", "web admin"]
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

if "--draft" in sys.argv:
    cells=[]
    for key,folder,plat,w,h,title,desc,bodytxt,scene,tags in ART:
        name=f"illustration_{key}_line_{plat}_{w}x{h}"
        p=TMP/(name+".svg")
        p.write_text(head(w,h,title,desc)+bodytxt+"</svg>\n")
        out=TMP/(name+"@2x.png")
        print(name, render(p,w,h,2,out))
        cells.append(Image.open(out).convert("RGBA"))
    make_sheet(cells,TMP/"illustration_20261231_draft.png")
    sys.exit(0)

idx=json.load(open(LIB/"index.json"))
sp=LIB/"_previews"/f"sheet_selfmade-illustrations_{TODAY}.png"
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
    assert not re.search(r'#[0-9a-fA-F]{3,8}|rgb\(|opacity|<image|<filter|gradient|<rect[^>]*width="%d"'%w,svg),name
    p=LIB/rel
    p.write_text(svg)
    (p.parent/"png").mkdir(exist_ok=True)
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
      "notes":"自创（2026-12-31 轮转 illustrations）手写 SVG；描边 2px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 8/12/16 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。PNG 1x/2x/3x 透明底，currentColor 烘焙为 #314158（neutral-700），抗锯齿边缘按 50% 阈值二值化，Alpha 只有 0 或 255。"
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
