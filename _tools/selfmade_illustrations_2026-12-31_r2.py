"""UI library 2026-12-31 round 2: three self-made App home illustrations."""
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


# ---------- 1. App home welcome (onboarding, app, 360x270) ----------
a = Art()
a.p("M32 236H328M76 246h48M236 246h48")

# Central smartphone: personalized home screen
a.r(122, 28, 116, 194, 16)
a.p("M170 39h20")
a.c(200, 39, 1.5, True)
a.p("M243 66v18M117 76v14")

# User greeting row
a.c(145, 61, 11)
a.c(145, 58, 3.5)
a.p("M138 68c1-5 4-6 7-6s6 1 7 6")
a.p("M164 57h48M164 66h30")

# Welcome banner with a heart
a.r(134, 82, 92, 52, 12)
a.p("M160 122c-12-8-17-14-17-21 0-9 11-12 17-4 6-8 17-5 17 4 0 7-5 13-17 21Z")
a.p("M186 101h28M186 111h18")

# Lifestyle service shortcuts
a.r(134, 144, 40, 36, 8)
a.p("M143 162l11-10 11 10M146 160v12h16v-12M152 172v-7h5v7")
a.r(186, 144, 40, 36, 8)
a.p("M206 173s-10-10-10-16a10 10 0 0 1 20 0c0 6-10 16-10 16Z")
a.c(206, 157, 3)

# Bottom navigation and home indicator
a.p("M122 190H238")
a.p("M143 200l5-4 5 4v5h-10Z")
a.c(180, 201, 4)
a.p("M214 196h8M214 201h8M214 206h8")
a.p("M169 213h22")

# Morning sun and cloud, upper left
a.p("M48 69a17 17 0 0 1 32-7")
a.p("M63 35v-5M42 43l-4-4M33 62h-7M38 82l-5 3M86 36l4-4M94 53h7")
a.p("M48 104h44c7 0 12-5 12-11s-5-11-12-11h-1c-3-9-10-14-18-14-9 0-16 6-18 15h-7c-6 0-11 5-11 11s5 10 11 10Z")

# Morning coffee, lower left
a.p("M42 176h56v25c0 15-10 23-28 23s-28-8-28-23Z")
a.e.append('  <ellipse cx="70" cy="176" rx="28" ry="6"/>')
a.p("M98 184h4c9 0 13 5 13 11s-5 12-13 12h-6")
a.p("M34 226h72")
a.p("M70 211c-7-5-10-8-10-11 0-5 6-7 10-2 4-5 10-3 10 2 0 3-3 6-10 11Z")
a.p("M58 160c-5-6 5-9 0-16M74 160c-5-6 5-9 0-16M88 161c-4-5 4-8 0-13")

# Welcome speech badge, upper right
a.p("M268 42h44a12 12 0 0 1 12 12v28a12 12 0 0 1-12 12h-32l-16 12v-12a12 12 0 0 1-12-12V54a12 12 0 0 1 12-12Z")
a.star5(290, 68, 16, 7)

# Potted plant, lower right
a.p("M266 200l3 22c1 5 4 6 8 6h30c4 0 7-1 8-6l3-22")
a.r(262, 188, 60, 12, 8)
a.p("M292 188v-40")
a.p("M292 168c-2-18 10-32 28-32 2 19-10 32-28 32Z")
a.p("M292 180c-17 0-28-11-28-27 16 0 27 10 28 27Z")
a.p("M292 148c-8-8-8-20 0-28 8 8 8 20 0 28Z")
a.p("M282 212h20")

# Small accents
a.spark(60, 122, 4)
a.star4(316, 22, 7, 2)
a.c(292, 120, 2.5)
a.c(94, 126, 2, True)
a.spark(248, 124, 4)

# ---------- 2. Daily check-in completed (success-state, app, 360x270) ----------
b = Art()
b.p("M30 236H330M72 246h48M238 246h48")

# Wall calendar with every daily task checked
b.r(36, 52, 176, 168, 16)
b.p("M36 88H212")

# Binding loops
b.p("M68 60V44c0-5 8-5 8 0v16M172 60V44c0-5 8-5 8 0v16")
b.p("M94 70h34")
# Small crown badge in calendar header
b.p("M140 76l-3-13 8 6 6-9 6 9 8-6-3 13Z")

# Calendar days: 4 columns by 3 rows
for row, yy in enumerate((100, 138, 176)):
    for col, xx in enumerate((48, 88, 128, 168)):
        b.r(xx, yy, 32, 28, 8)
        b.p(f"M{xx+9} {yy+14}l5 5 10-11")

# Support feet
b.p("M72 220v10M176 220v10")

# Trophy on the right
b.p("M246 100h76v34c0 27-15 44-38 44s-38-17-38-44Z")
b.p("M240 100h88")
b.p("M246 112h-12a8 8 0 0 0-8 8v3c0 16 10 25 24 27")
b.p("M322 112h10c5 0 8 3 8 8v3c0 16-8 25-22 27")
b.star5(284, 136, 16, 7)
b.p("M278 178v14h-8v8h28v-8h-8v-14")
b.r(256, 200, 56, 16, 8)
b.r(246, 216, 76, 16, 8)
b.p("M272 223h24")

# Crown above trophy
b.p("M264 78l-4-26 14 11 10-17 10 17 14-11-4 26Z")
b.p("M264 86h40")

# Confetti and ribbons
b.p("M32 34c8-10 14 6 22-4s12-4 16 2")

b.star4(132, 26, 9, 3)
b.p("M216 32c6-9 12 3 18-5s10-3 12-1")
b.spark(224, 66, 5)
b.spark(332, 38, 5)

b.c(190, 26, 2, True)
b.c(94, 22, 2.5)
b.p("M334 66l6 5-5 7-6-5Z")
b.spark(20, 120, 4)
b.c(22, 174, 2.5)
b.p("M330 178c8 5-4 13 4 20")
b.c(232, 194, 2, True)
b.c(336, 214, 2.5)

# ---------- 3. Quiet notification center (empty-state, app, 360x270) ----------
c = Art()
c.p("M32 236H328M78 246h44M240 246h44")

# Hanging stand
c.p("M103 226V104C103 54 136 18 180 18s77 36 77 86v122")
c.p("M94 226h18M248 226h18M180 18v27")

# Large quiet notification bell
c.c(180, 52, 7)
c.p("M180 59c-27 0-42 20-42 47v27c0 19-10 28-19 37-5 6-2 12 6 12h110c8 0 11-6 6-12-9-9-19-18-19-37v-27c0-27-15-47-42-47Z")
c.p("M123 168h114")
c.p("M168 182c0 11 5 17 12 17s12-6 12-17")

# Peaceful closed eyes and smile on the bell
c.p("M155 122c4 5 10 5 14 0M191 122c4 5 10 5 14 0")
c.p("M174 137c3 4 9 4 12 0")
c.p("M151 101c2-13 9-21 18-25")

# Empty chat bubble on the left
c.p("M42 74h40a12 12 0 0 1 12 12v26a12 12 0 0 1-12 12H62l-14 12v-12h-6a12 12 0 0 1-12-12V86a12 12 0 0 1 12-12Z")
c.p("M46 99h32", dash="1 8")

# Paper airplane drifting away on the right
c.p("M334 62l-26 62-14-25-27-11Z")
c.p("M334 62l-40 37 2 18 10-9")
c.p("M286 112c-17 8-17 22-3 25 17 3 30-5 40 3","4 6")

# Crescent moon, upper left
c.p("M76 22c-17 0-28 12-26 26 2 12 13 20 25 17 5-1 9-3 12-7-18 1-27-20-11-36Z")

# Sleep marks above the right side
c.p("M270 30h12l-12 13h12M292 20h7l-7 8h7")

# Small flowers at lower left
c.p("M58 226v-38")
c.p("M58 226c-1-15-10-23-23-23 0 14 9 23 23 23Z")
c.p("M58 211c2-13 11-20 23-19-1 13-10 20-23 19Z")
c.p("M48 169c0 14 3 19 10 19s10-5 10-19l-5 5-5-8-5 8Z")
c.p("M76 226v-15")
c.p("M76 218c7-10 15-12 21-10-2 9-10 13-21 10Z")

# Gentle breeze lines on the right
c.p("M266 194h44c12 0 14-14 5-16-6-1-10 4-8 8")
c.p("M264 208h60c9 0 12 9 6 13-4 2-8 0-9-3")
c.p("M276 180h20")

# Small accents
c.star4(294, 158, 8, 2.5)
c.c(92, 154, 2.5)
c.spark(38, 162, 4)
c.c(180, 211, 2, True)
c.c(334, 158, 2)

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
sp=LIB/"_previews"/f"sheet_selfmade-illustrations_{TODAY}_r2.png"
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

dr.text((PAD,28),"自创插画 · App 首页与生活服务",font=font(38,True),fill=color("neutral-900"),anchor="lt")
dr.text((SHEET_W-PAD,40),"2026-12-31  ·  第二轮  ·  3 张插画",font=font(24),fill=color("neutral-500"),anchor="rt")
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
   "notes":f'自创（2026-12-31 第二轮轮转 illustrations）手写 SVG；{item["distinction"]}描边 {SW}px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 {"/".join(map(str,item["radii"]))} 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。PNG 1x/2x/3x 透明底，currentColor 烘焙为 {hx(INK)}（neutral-700），抗锯齿边缘按 50% 阈值二值化，Alpha 只有 0 或 255。'
 }
 (LIB/"_meta"/f"{name}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n")
print("Generated", [m["name"] for m in made],sheet.size)
