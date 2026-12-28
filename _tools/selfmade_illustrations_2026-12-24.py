import json, re, subprocess, shutil
from pathlib import Path
from collections import Counter
from PIL import Image

LIB = Path("/workspace/ui-library")
TODAY = "2026-12-24"
TMP = LIB / "_tools" / "_tmp"
TMP.mkdir(exist_ok=True)
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "chromium"

def head(w, h, t, d):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" fill="none" stroke="currentColor" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">\n'
        f'  <title>{t}</title>\n'
        f'  <desc>{d}</desc>\n'
    )

def spark(x, y):
    return f'  <path d="M{x} {y-6}v12M{x-6} {y}h12"/>\n'

def dot(x, y, r=3):
    return f'  <circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>\n'

ART = [
    (
        "hero-mobile",
        "hero",
        "app",
        390,
        300,
        "Mobile app homepage hero",
        "A mobile hero scene: a centered smartphone with a promo trend banner, feature grid tiles and CTA button, surrounded by floating notification, wallet, analytics and bookmark cards.",
        '  <path d="M44 268H346M76 278h36M278 278h36"/>\n'
        '  <rect x="133" y="34" width="124" height="224" rx="16"/>\n'
        '  <path d="M179 48h32"/>\n'
        '  <circle cx="153" cy="68" r="8"/>\n'
        '  <path d="M169 65h36M169 73h24"/>\n'
        + dot(239, 68, 3) +
        '  <rect x="145" y="88" width="100" height="54" rx="12"/>\n'
        '  <path d="M157 128l14-14 12 8 18-18M218 106h16M218 116h12"/>\n'
        + dot(201, 104, 3) +
        '  <rect x="145" y="152" width="46" height="36" rx="8"/>\n'
        '  <path d="M155 166h12M155 176h24"/>\n'
        '  <rect x="199" y="152" width="46" height="36" rx="8"/>\n'
        '  <path d="M209 166h12M209 176h24"/>\n'
        '  <rect x="145" y="198" width="100" height="24" rx="8"/>\n'
        '  <path d="M175 210h40M175 244h40"/>\n'
        '  <rect x="34" y="64" width="82" height="50" rx="12"/>\n'
        '  <circle cx="54" cy="89" r="10"/>\n'
        '  <path d="M49 89l3.5 3.5L60 85.5M72 84h32M72 94h22"/>\n'
        '  <rect x="44" y="164" width="74" height="52" rx="12"/>\n'
        '  <path d="M44 180H118M56 196h16M92 196h14"/>\n'
        '  <circle cx="308" cy="76" r="20"/>\n'
        '  <path d="M300 84l16-16M305 68h11v11"/>\n'
        '  <rect x="272" y="124" width="84" height="68" rx="12"/>\n'
        '  <path d="M284 140h34M288 178v-14M304 178v-24M320 178v-18M336 178v-30"/>\n'
        '  <circle cx="300" cy="226" r="16"/>\n'
        '  <path d="M294 218h12v16l-6-4-6 4Z"/>\n'
        + spark(98, 38) + spark(346, 102) + spark(38, 140)
        + dot(116, 138, 3) + dot(276, 46, 3) + dot(344, 224, 3) + dot(64, 240, 3),
        ["通用", "营销", "工具"],
        ["主视觉", "App首页", "移动端头图", "移动应用", "产品展示", "hero", "mobile app", "homepage", "landing"],
    ),
    (
        "empty-courses",
        "empty-state",
        "app",
        360,
        270,
        "No courses yet",
        "An open textbook with an empty dashed course slot on the right page, a floating graduation cap above left and a floating video lesson card above right.",
        '  <path d="M48 232H312M76 242h32M252 242h32"/>\n'
        '  <path d="M180 124c-20-8-56-8-78 0v82c22-8 58-8 78 0Z"/>\n'
        '  <path d="M180 124c20-8 56-8 78 0v82c-22-8-58-8-78 0Z"/>\n'
        '  <path d="M94 132v82c26-8 64-8 86 0 22-8 60-8 86 0v-82"/>\n'
        '  <path d="M118 148h44M118 164h36M118 180h28"/>\n'
        '  <path d="M226 119v17l-6-4-6 4v-17"/>\n'
        '  <rect x="196" y="142" width="46" height="44" rx="8" stroke-dasharray="5 5"/>\n'
        '  <path d="M219 158v12M213 164h12"/>\n'
        '  <path d="M136 50l42 16-42 16-42-16Z"/>\n'
        '  <path d="M110 73v17c0 6 52 6 52 0V73M94 66v20"/>\n'
        + dot(94, 90, 3) +
        '  <rect x="218" y="54" width="78" height="48" rx="12"/>\n'
        '  <path d="M252 70l14 8-14 8Z"/>\n'
        + spark(68, 108) + spark(306, 146) + spark(196, 44)
        + dot(64, 178, 3) + dot(304, 196, 3) + dot(84, 54, 3),
        ["教育", "内容", "通用"],
        ["空状态", "暂无课程", "学习", "在线教育", "书本", "empty state", "no courses", "education", "learning"],
    ),
    (
        "server-error",
        "error-state",
        "app",
        360,
        270,
        "Server error",
        "A smartphone showing a warning triangle and retry button, disconnected from a stacked server unit by a broken-link badge, with a floating refresh badge above.",
        '  <path d="M48 232H312M76 242h32M252 242h32"/>\n'
        '  <rect x="72" y="58" width="94" height="162" rx="16"/>\n'
        '  <path d="M107 72h24"/>\n'
        '  <path d="M119 100l22 38H97Z"/>\n'
        '  <path d="M119 114v10"/>\n'
        + dot(119, 131, 2) +
        '  <path d="M96 156h46M104 168h30"/>\n'
        '  <rect x="90" y="182" width="58" height="22" rx="8"/>\n'
        '  <path d="M107 193h24"/>\n'
        '  <path d="M166 146h6M206 146h6" stroke-dasharray="3 4"/>\n'
        '  <circle cx="189" cy="146" r="14"/>\n'
        '  <path d="M184 141l10 10M194 141l-10 10"/>\n'
        '  <rect x="212" y="96" width="84" height="124" rx="12"/>\n'
        '  <path d="M212 138H296M212 180H296"/>\n'
        + dot(228, 117, 3) +
        '  <path d="M244 117h38"/>\n'
        + dot(228, 159, 3) +
        '  <path d="M244 159h38"/>\n'
        + dot(228, 201, 3) +
        '  <path d="M244 201h38"/>\n'
        '  <circle cx="254" cy="58" r="18"/>\n'
        '  <path d="M262 56a8 8 0 1 0-2 7M262 50v6h-6"/>\n'
        + spark(50, 96) + spark(312, 80) + spark(196, 56)
        + dot(48, 178, 3) + dot(316, 168, 3) + dot(190, 96, 3),
        ["通用", "工具", "后台管理"],
        ["错误状态", "服务异常", "加载失败", "500错误", "重试", "error state", "server error", "500", "retry"],
    ),
]

def render(svgpath, w, h, scale, out):
    html = TMP / (svgpath.stem + ".html")
    html.write_text(
        f'<!doctype html><html><body style="margin:0;background:transparent">'
        f'<div style="color:#314158;width:{w}px;height:{h}px">{svgpath.read_text()}</div></body></html>'
    )
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            "--default-background-color=00000000",
            f"--window-size={w},{h}",
            f"--force-device-scale-factor={scale}",
            f"--screenshot={out}",
            html.as_uri(),
        ],
        check=True,
        capture_output=True,
        timeout=90,
    )
    im = Image.open(out).convert("RGBA")
    a = im.getchannel("A").point(lambda v: 255 if v >= 128 else 0)
    solid = Image.new("RGBA", im.size, (0x31, 0x41, 0x58, 255))
    clear = Image.new("RGBA", im.size, (0, 0, 0, 0))
    Image.composite(solid, clear, a).save(out)
    im = Image.open(out)
    hist = im.getchannel("A").histogram()
    assert im.size == (w * scale, h * scale), (out, im.size)
    # Check 4 corners are alpha=0
    for cx, cy in [(0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)]:
        assert im.getpixel((cx, cy))[3] == 0, (out, cx, cy, im.getpixel((cx, cy)))
    return sum(hist[1:255]), hist[255]

idx = json.load(open(LIB / "index.json"))
made = []
for key, folder, plat, w, h, title, desc, body, scene, tags in ART:
    name = f"illustration_{key}_line_{plat}_{w}x{h}"
    rel = f"03-illustrations/{folder}/{name}.svg"
    svg = head(w, h, title, desc) + body + "</svg>\n"
    assert not re.search(r'#[0-9a-fA-F]{3,8}|rgb|opacity|<image|filter|gradient|<rect[^>]*width="%d"' % w, svg), name
    p = LIB / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(svg)
    (p.parent / "png").mkdir(exist_ok=True)
    pngs = []
    for s in (1, 2, 3):
        out = p.parent / "png" / (name + ("" if s == 1 else f"@{s}x") + ".png")
        semi, opaque = render(p, w, h, s, out)
        assert semi == 0 and opaque > 0, (out, semi, opaque)
        pngs.append(str(out.relative_to(LIB)))
    im = Image.open(p.parent / "png" / (name + "@2x.png"))
    bg = Image.new("RGBA", im.size, (0xF8, 0xFA, 0xFC, 255))
    bg.alpha_composite(im)
    bg.convert("RGB").save(LIB / "_previews" / f"{name}.png")
    meta = {
        "name": name,
        "type": "illustration",
        "style": "line",
        "platform": plat,
        "scene": scene,
        "color": "currentColor",
        "source": "self-made",
        "source_url": "",
        "license": "Private (self-made)",
        "license_url": "",
        "source_site": "",
        "tags": tags,
        "file": rel,
        "size": f"{w}x{h}",
        "format": "svg",
        "collected_at": TODAY,
        "stroke_width": 2,
        "png": pngs,
        "preview": f"_previews/{name}.png",
        "checks": {
            "transparent_background": True,
            "no_opaque_bg_rect": True,
            "currentColor": True,
            "no_semi_transparency": True,
            "tokens_only": True,
            "png_alpha_binary": True,
        },
        "notes": "自创（2026-12-24 周四）手写 SVG；描边 2px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 8/12/16 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。PNG 1x/2x/3x 透明底，currentColor 烘焙为 #314158（neutral-700），抗锯齿边缘按 50% 阈值二值化，Alpha 只有 0 或 255。",
    }
    (LIB / "_meta" / f"{name}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    idx["assets"] = [a for a in idx["assets"] if a["name"] != name] + [meta]
    made.append(name)

A = idx["assets"]
idx["count"] = len(A)
idx["generated"] = TODAY
idx["counts_by_type"] = dict(sorted(Counter(a["type"] for a in A).items()))
idx["counts_by_source"] = dict(sorted(Counter(a["source"] for a in A).items()))
json.dump(idx, open(LIB / "index.json", "w"), ensure_ascii=False, indent=2)

# Contact sheet: light + dark rows
cells = [Image.open(LIB / m["png"][1]) for m in A if m["name"] in made]
W = sum(c.width for c in cells) + 40 * (len(cells) + 1)
H = max(c.height for c in cells)
sheet = Image.new("RGB", (W, 2 * H + 120), (0xF8, 0xFA, 0xFC))
sheet.paste((0x0F, 0x17, 0x2B), (0, H + 60, W, 2 * H + 120))
x = 40
for c in cells:
    y = (H - c.height) // 2 + 30
    sheet.paste(c, (x, y), c)
    dark = Image.new("RGBA", c.size, (0xF1, 0xF5, 0xF9, 255))
    sheet.paste(dark, (x, y + H + 60), c.getchannel("A"))
    x += c.width + 40
sp = LIB / "_previews" / f"sheet_selfmade-illustrations_{TODAY}.png"
sheet.save(sp)
print("OK:", made)
print("count:", idx["count"], "illustration:", idx["counts_by_type"]["illustration"], "self-made:", idx["counts_by_source"]["self-made"])
print("sheet:", sp)
