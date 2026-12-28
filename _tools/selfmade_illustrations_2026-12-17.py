
import json, re, subprocess, shutil
from pathlib import Path
from collections import Counter
from PIL import Image
LIB=Path("/workspace/ui-library"); TODAY="2026-12-17"; TMP=LIB/"_tools"/"_tmp"; TMP.mkdir(exist_ok=True)
CHROME=shutil.which("google-chrome") or shutil.which("chromium") or "chromium"
def head(w,h,t,d): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n  <title>{t}</title>\n  <desc>{d}</desc>\n'
def spark(x,y): return f'  <path d="M{x} {y-6}v12M{x-6} {y}h12"/>\n'
def dot(x,y,r=3): return f'  <circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>\n'
G='  <path d="M80 292H400M110 304h40M330 304h40"/>\n'
ART=[
("payment-success","success-state","both",480,360,"Payment success","A phone showing a confirmed payment with a check badge, a bank card on the left and coins on the right.",
 G+'  <rect x="170" y="48" width="140" height="232" rx="16"/>\n  <path d="M222 64h36"/>\n'
 '  <circle cx="240" cy="128" r="34"/>\n  <path d="M224 128l11 11 21-22"/>\n'
 '  <path d="M206 186H274M218 204H262"/>\n  <rect x="194" y="232" width="92" height="28" rx="8"/>\n'
 '  <rect x="62" y="190" width="96" height="62" rx="8"/>\n  <path d="M62 208H158M76 234h20M126 234h18"/>\n'
 '  <circle cx="356" cy="250" r="22"/>\n  <circle cx="356" cy="250" r="12"/>\n  <circle cx="388" cy="208" r="14"/>\n'
 +spark(124,132)+spark(352,112)+dot(404,156)+dot(96,160),
 ["通用","电商","金融"],["支付成功","付款完成","订单已支付","交易成功","payment success","paid","checkout complete"]),
("uploading","loading-state","both",480,360,"Uploading","A cloud with an upward arrow and a progress bar, with a document and an image file floating up beside it.",
 G+'  <path d="M170 200H310a40 40 0 0 0 0-80a56 56 0 0 0-104-16a42 42 0 0 0-36 96Z"/>\n'
 '  <path d="M240 184V132M220 152l20-20 20 20"/>\n'
 '  <rect x="170" y="228" width="140" height="16" rx="8"/>\n  <rect x="170" y="228" width="88" height="16" rx="8" fill="currentColor" stroke="none"/>\n'
 '  <rect x="88" y="118" width="48" height="60" rx="8"/>\n  <path d="M100 138H124M100 150H124M100 162H114"/>\n  <path d="M112 190v16M112 220v4" stroke-dasharray="4 8"/>\n'
 '  <rect x="344" y="96" width="48" height="60" rx="8"/>\n  <circle cx="358" cy="112" r="5"/>\n  <path d="M352 146l12-14 8 8 6-6 8 12"/>\n  <path d="M368 168v16M368 198v4" stroke-dasharray="4 8"/>\n'
 +spark(400,232)+spark(150,74)+dot(84,232)+dot(300,72),
 ["通用","工具","内容"],["上传中","文件上传","云端同步","进度条","uploading","upload","progress","cloud sync"]),
("hero-finance","hero","web",960,600,"Finance dashboard hero","A wide hero scene: a finance dashboard window with KPI cards and a bar and trend chart, a phone with a donut budget chart, a bank card and a stack of coins.",
 '  <path d="M120 532H840M170 548h80M710 548h80"/>\n'
 '  <rect x="200" y="96" width="480" height="340" rx="16"/>\n  <path d="M200 136H680M320 136V436"/>\n'+dot(224,116,4)+dot(242,116,4)+dot(260,116,4)+
 '  <path d="M232 168H292M232 196H284M232 224H292M232 252H276"/>\n'
 '  <rect x="344" y="160" width="146" height="72" rx="12"/>\n  <path d="M360 184H420M360 210H452"/>\n'
 '  <rect x="510" y="160" width="146" height="72" rx="12"/>\n  <path d="M526 184H586M526 210H572M600 214l12-12 10 8 16-18"/>\n'
 '  <rect x="344" y="252" width="312" height="160" rx="12"/>\n  <path d="M368 276H448"/>\n'
 '  <path d="M376 392V352M408 392V340M440 392V356M472 392V328M504 392V344M536 392V320M568 392V332M600 392V312M632 392V324"/>\n'
 '  <path d="M376 330L408 316L440 334L472 300L504 318L536 292L568 304L600 280L632 268"/>\n'+dot(632,268,4)+
 '  <rect x="716" y="212" width="136" height="280" rx="16"/>\n  <path d="M764 228h40M740 262H800M740 284H828"/>\n'
 '  <circle cx="784" cy="350" r="40"/>\n  <circle cx="784" cy="350" r="26"/>\n  <path d="M784 310V324M818.64 370L806.52 363"/>\n'
 '  <path d="M740 414H828M740 434H800"/>\n  <rect x="740" y="452" width="88" height="24" rx="8"/>\n'
 '  <rect x="60" y="330" width="124" height="80" rx="12"/>\n  <path d="M60 354H184M76 384h22M146 384h22"/>\n'
 '  <ellipse cx="122" cy="446" rx="36" ry="10"/>\n  <path d="M86 446V494M158 446V494M86 470a36 10 0 0 0 72 0M86 494a36 10 0 0 0 72 0"/>\n'
 '  <circle cx="724" cy="140" r="22"/>\n  <path d="M714 140l7 7 13-14"/>\n'
 '  <circle cx="140" cy="176" r="22"/>\n  <path d="M140 186V166M132 174l8-8 8 8"/>\n'
 +spark(880,150)+spark(120,262)+spark(560,62)+dot(900,300)+dot(430,62)+dot(860,560),
 ["金融","营销","后台管理"],["主视觉","落地页头图","金融看板","理财","记账","hero","finance dashboard","landing","fintech"]),
]
def render(svgpath, w, h, scale, out):
    html=TMP/(svgpath.stem+".html")
    html.write_text(f'<!doctype html><html><body style="margin:0;background:transparent"><div style="color:#314158;width:{w}px;height:{h}px">{svgpath.read_text()}</div></body></html>')
    subprocess.run([CHROME,"--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--default-background-color=00000000",
      f"--window-size={w},{h}",f"--force-device-scale-factor={scale}",f"--screenshot={out}",html.as_uri()],check=True,capture_output=True,timeout=90)
    im=Image.open(out).convert("RGBA"); a=im.getchannel("A").point(lambda v:255 if v>=128 else 0)
    solid=Image.new("RGBA",im.size,(0x31,0x41,0x58,255)); clear=Image.new("RGBA",im.size,(0,0,0,0))
    Image.composite(solid,clear,a).save(out)
    im=Image.open(out); hist=im.getchannel("A").histogram()
    assert im.size==(w*scale,h*scale), (out, im.size)
    return sum(hist[1:255]), hist[255]
idx=json.load(open(LIB/"index.json")); made=[]; report=[]
for key,folder,plat,w,h,title,desc,body,scene,tags in ART:
    name=f"illustration_{key}_line_{plat}_{w}x{h}"; rel=f"03-illustrations/{folder}/{name}.svg"
    svg=head(w,h,title,desc)+body+'</svg>\n'
    assert not re.search(r'#[0-9a-fA-F]{3,8}|rgb|opacity|<image|filter|gradient|<rect[^>]*width="%d"'%w, svg), name
    p=LIB/rel; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(svg); (p.parent/"png").mkdir(exist_ok=True)
    pngs=[]
    for s in (1,2,3):
        out=p.parent/"png"/(name+("" if s==1 else f"@{s}x")+".png"); semi,opaque=render(p,w,h,s,out)
        assert semi==0 and opaque>0, (out,semi,opaque); pngs.append(str(out.relative_to(LIB)))
    # preview on light grey like make_previews
    im=Image.open(p.parent/"png"/(name+"@2x.png")); bg=Image.new("RGBA",im.size,(0xF8,0xFA,0xFC,255)); bg.alpha_composite(im)
    bg.convert("RGB").save(LIB/"_previews"/f"{name}.png")
    meta={"name":name,"type":"illustration","style":"line","platform":plat,"scene":scene,"color":"currentColor",
      "source":"self-made","source_url":"","license":"Private (self-made)","license_url":"","source_site":"","tags":tags,
      "file":rel,"size":f"{w}x{h}","format":"svg","collected_at":TODAY,"stroke_width":2,"png":pngs,
      "preview":f"_previews/{name}.png",
      "checks":{"transparent_background":True,"no_opaque_bg_rect":True,"currentColor":True,"no_semi_transparency":True,"tokens_only":True,"png_alpha_binary":True},
      "notes":"自创（2026-12-17 周四）手写 SVG；描边 2px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 8/12/16 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。PNG 1x/2x/3x 透明底，currentColor 烘焙为 #314158（neutral-700），抗锯齿边缘按 50% 阈值二值化，Alpha 只有 0 或 255。"}
    (LIB/"_meta"/f"{name}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2))
    idx["assets"]=[a for a in idx["assets"] if a["name"]!=name]+[meta]; made.append(name)
A=idx["assets"]; idx["count"]=len(A); idx["generated"]=TODAY
idx["counts_by_type"]=dict(sorted(Counter(a["type"] for a in A).items()))
idx["counts_by_source"]=dict(sorted(Counter(a["source"] for a in A).items()))
json.dump(idx,open(LIB/"index.json","w"),ensure_ascii=False,indent=2)
# sheet: light + dark rows
cells=[Image.open(LIB/m["png"][1]) for m in A if m["name"] in made]
W=sum(c.width for c in cells)+40*(len(cells)+1); H=max(c.height for c in cells)
sheet=Image.new("RGB",(W,2*H+120),(0xF8,0xFA,0xFC)); sheet.paste((0x0F,0x17,0x2B),(0,H+60,W,2*H+120))
x=40
for c in cells:
    y=(H-c.height)//2+30; sheet.paste(c,(x,y),c)
    dark=Image.new("RGBA",c.size,(0xF1,0xF5,0xF9,255)); sheet.paste(dark,(x,y+H+60),c.getchannel("A")); x+=c.width+40
sp=LIB/"_previews"/f"sheet_selfmade-illustrations_{TODAY}.png"; sheet.save(sp)
print(made, idx["count"], idx["counts_by_type"]["illustration"], idx["counts_by_source"]["self-made"], sp)

