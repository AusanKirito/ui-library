import json, re, subprocess, shutil
from pathlib import Path
from collections import Counter
from PIL import Image

LIB = Path("/workspace/ui-library")
TODAY = "2026-12-29"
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

def spark(x, y, s=6):
    return f'  <path d="M{x} {y-s}v{s*2}M{x-s} {y}h{s*2}"/>\n'

def dot(x, y, r=3):
    return f'  <circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>\n'

def star5(cx, cy, r_out=8, r_in=3.5):
    import math
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        r = r_out if i % 2 == 0 else r_in
        pts.append(f"{cx + r * math.cos(ang):.1f} {cy + r * math.sin(ang):.1f}")
    return f'  <path d="M' + " L".join(pts) + ' Z"/>\n'

ART = [
    (
        "hero-collaboration",
        "hero",
        "web",
        960,
        600,
        "Team collaboration workspace hero",
        "A wide SaaS collaboration hero scene featuring a central kanban workspace browser window with sidebar and three task columns, flanked by floating team comment and live cursor cards on the left, and a progress ring and cloud sync badge on the right.",
        '  <path d="M120 532H840M170 548h80M710 548h80"/>\n'
        # Main browser window
        '  <rect x="210" y="100" width="490" height="350" rx="16"/>\n'
        '  <path d="M210 140H700M320 140V450"/>\n'
        '  <circle cx="234" cy="120" r="4" fill="currentColor" stroke="none"/>\n'
        '  <circle cx="252" cy="120" r="4" fill="currentColor" stroke="none"/>\n'
        '  <circle cx="270" cy="120" r="4" fill="currentColor" stroke="none"/>\n'
        # Top-right collaborator avatars in browser bar
        '  <circle cx="630" cy="120" r="8"/>\n'
        '  <circle cx="652" cy="120" r="8"/>\n'
        '  <circle cx="674" cy="120" r="8"/>\n'
        # Sidebar nav
        '  <rect x="228" y="160" width="76" height="24" rx="8"/>\n'
        '  <path d="M242 172h48M236 204h56M236 228h64M236 252h48M236 276h58"/>\n'
        '  <rect x="228" y="376" width="76" height="54" rx="8"/>\n'
        '  <circle cx="246" cy="396" r="7"/>\n'
        '  <path d="M260 392h32M260 402h22M240 416h52"/>\n'
        # Kanban Column 1
        '  <path d="M348 170h54"/>\n'
        + dot(432, 170, 3) +
        '  <rect x="342" y="186" width="102" height="72" rx="12"/>\n'
        '  <rect x="354" y="198" width="38" height="16" rx="8"/>\n'
        '  <path d="M354 228h74M354 242h52"/>\n'
        '  <rect x="342" y="272" width="102" height="76" rx="12"/>\n'
        '  <path d="M354 292h76M354 308h58"/>\n'
        '  <circle cx="362" cy="330" r="7"/>\n'
        '  <path d="M378 330h48"/>\n'
        '  <rect x="342" y="362" width="102" height="64" rx="12" stroke-dasharray="5 5"/>\n'
        '  <path d="M393 386v16M385 394h16"/>\n'
        # Kanban Column 2
        '  <path d="M466 170h60"/>\n'
        + dot(550, 170, 3) +
        '  <rect x="460" y="186" width="102" height="104" rx="12"/>\n'
        '  <rect x="472" y="198" width="78" height="44" rx="8"/>\n'
        '  <path d="M482 232l14-14 12 10 18-18 14 14"/>\n'
        '  <path d="M472 258h74M472 274h48"/>\n'
        '  <rect x="460" y="304" width="102" height="86" rx="12"/>\n'
        '  <circle cx="478" cy="326" r="5"/>\n'
        '  <path d="M490 326h58"/>\n'
        '  <circle cx="478" cy="348" r="5"/>\n'
        '  <path d="M490 348h46"/>\n'
        '  <circle cx="478" cy="370" r="5"/>\n'
        '  <path d="M490 370h52"/>\n'
        # Kanban Column 3
        '  <path d="M584 170h48"/>\n'
        + dot(668, 170, 3) +
        '  <rect x="578" y="186" width="102" height="74" rx="12"/>\n'
        '  <circle cx="598" cy="210" r="9"/>\n'
        '  <path d="M594 210l3 3 6-6M616 206h50M616 218h36M590 240h76"/>\n'
        '  <rect x="578" y="274" width="102" height="74" rx="12"/>\n'
        '  <circle cx="598" cy="298" r="9"/>\n'
        '  <path d="M594 298l3 3 6-6M616 294h48M616 306h32M590 328h68"/>\n'
        # Left floating note pill (top-left)
        '  <rect x="74" y="132" width="96" height="54" rx="12"/>\n'
        '  <path d="M92 152h60M92 166h40"/>\n'
        # Left floating team comment card
        '  <rect x="56" y="216" width="134" height="132" rx="16"/>\n'
        '  <circle cx="82" cy="246" r="12"/>\n'
        '  <circle cx="82" cy="242" r="4"/>\n'
        '  <path d="M74 254a9 9 0 0 1 16 0"/>\n'
        '  <path d="M104 240h66M104 254h48M72 274h102M72 292h96M72 308h80M72 324h54"/>\n'
        # Left bottom live cursor pill
        '  <rect x="68" y="380" width="114" height="68" rx="12"/>\n'
        '  <path d="M88 398l18 9-8 3-3 8-7-20Z"/>\n'
        '  <path d="M118 408h48M118 424h36"/>\n'
        # Right floating progress & team card
        '  <rect x="726" y="216" width="154" height="260" rx="16"/>\n'
        '  <path d="M748 246h68"/>\n'
        + dot(858, 246, 4) +
        '  <circle cx="803" cy="312" r="34"/>\n'
        '  <circle cx="803" cy="312" r="22"/>\n'
        '  <path d="M794 312l6 6 13-13"/>\n'
        '  <path d="M748 370h110M748 390h84"/>\n'
        '  <rect x="748" y="414" width="110" height="40" rx="12"/>\n'
        '  <circle cx="772" cy="434" r="8"/>\n'
        '  <circle cx="803" cy="434" r="8"/>\n'
        '  <circle cx="834" cy="434" r="8"/>\n'
        # Top-right cloud sync badge
        '  <circle cx="764" cy="144" r="24"/>\n'
        '  <path d="M754 152h21a7 7 0 0 0 1-14 9 9 0 0 0-17-2 6 6 0 0 0-5 16Z"/>\n'
        + spark(880, 148, 6) + spark(144, 92, 6) + spark(560, 56, 6)
        + dot(904, 310, 3) + dot(430, 62, 3) + dot(102, 488, 3) + dot(860, 506, 3),
        ["工具", "营销", "后台管理"],
        ["主视觉", "落地页头图", "团队协作", "工作区", "看板", "SaaS", "hero", "collaboration", "workspace", "kanban", "teamwork", "landing"],
    ),
    (
        "course-completed",
        "success-state",
        "both",
        480,
        360,
        "Course completed",
        "A course completion certificate card with a dashed inner frame and award seal ribbon, accompanied by a floating graduation cap on the top-left, a three-star achievement badge above center, and a success checkmark badge on the top-right.",
        '  <path d="M64 308H416M104 320h44M332 320h44"/>\n'
        # Certificate card
        '  <rect x="116" y="138" width="248" height="148" rx="16"/>\n'
        '  <rect x="130" y="152" width="220" height="120" rx="8" stroke-dasharray="5 5"/>\n'
        '  <path d="M152 178h104M152 198h84M152 216h96"/>\n'
        '  <path d="M152 250h68"/>\n'
        '  <path d="M156 242c6-6 12 4 18-2s12 4 18-2 10 4 16-2"/>\n'
        # Award seal + ribbon tails
        '  <circle cx="304" cy="208" r="22"/>\n'
        '  <circle cx="304" cy="208" r="13"/>\n'
        '  <path d="M298 208l4 4 9-9"/>\n'
        '  <path d="M294 228v32l10-7 10 7v-32"/>\n'
        # Floating graduation cap (top-left)
        '  <path d="M66 84l38-18 38 18-38 18-38-18Z"/>\n'
        '  <path d="M82 92v18c0 6 10 10 22 10s22-4 22-10V92"/>\n'
        '  <path d="M66 84v24"/>\n'
        + dot(66, 111, 3) +
        # Floating 3-star badge (top-center)
        '  <rect x="192" y="64" width="96" height="40" rx="12"/>\n'
        + star5(216, 84, 7.5, 3.3)
        + star5(240, 84, 7.5, 3.3)
        + star5(264, 84, 7.5, 3.3) +
        # Floating success checkmark badge (top-right)
        '  <circle cx="382" cy="90" r="26"/>\n'
        '  <path d="M371 90l7 7 15-16"/>\n'
        '  <path d="M382 54v6M418 90h-6M346 90h6"/>\n'
        + spark(164, 68, 5) + spark(320, 66, 5) + spark(82, 186, 6) + spark(408, 196, 6)
        + dot(72, 254, 3) + dot(166, 116, 3) + dot(404, 262, 3) + dot(316, 116, 3),
        ["教育", "内容", "通用"],
        ["成功状态", "课程完成", "结业证书", "学士帽", "教育学习", "success state", "course completed", "certificate", "graduation", "education", "learning"],
    ),
    (
        "order-delivered",
        "success-state",
        "app",
        360,
        270,
        "Order delivered",
        "A takeaway food delivery bag with a steaming bowl emblem on the front, flanked by a floating location pin badge and receipt pill on the left, and a success checkmark badge and rating card on the right.",
        '  <path d="M48 232H312M76 242h32M252 242h32"/>\n'
        # Takeaway delivery bag
        '  <rect x="122" y="114" width="116" height="106" rx="12"/>\n'
        '  <path d="M122 140h116"/>\n'
        '  <path d="M156 114v-14a24 24 0 0 1 48 0v14"/>\n'
        '  <path d="M166 127h28"/>\n'
        # Steaming bowl emblem on bag
        '  <circle cx="180" cy="178" r="26"/>\n'
        '  <path d="M164 180h32"/>\n'
        '  <path d="M167 180a13 13 0 0 0 26 0"/>\n'
        '  <path d="M174 193h12"/>\n'
        '  <path d="M175 173c-2-3 2-5 0-8M185 173c-2-3 2-5 0-8"/>\n'
        # Floating location pin badge (top-left)
        '  <circle cx="66" cy="100" r="22"/>\n'
        '  <path d="M66 89a8 8 0 0 0-8 8c0 6 8 13 8 13s8-7 8-13a8 8 0 0 0-8-8Z"/>\n'
        '  <circle cx="66" cy="97" r="2.5"/>\n'
        # Left receipt pill
        '  <rect x="40" y="148" width="64" height="44" rx="12"/>\n'
        '  <path d="M54 164h36M54 178h24"/>\n'
        # Floating success checkmark badge (top-right)
        '  <circle cx="288" cy="92" r="24"/>\n'
        '  <path d="M278 92l7 7 13-14"/>\n'
        '  <path d="M288 58v5M322 92h-5M254 92h5"/>\n'
        # Right rating/favorite card
        '  <rect x="256" y="144" width="64" height="44" rx="12"/>\n'
        '  <path d="M275 173l-7-6.5a4.5 4.5 0 0 1 6.4-6.4l.6.7.6-.7a4.5 4.5 0 0 1 6.4 6.4L275 173Z"/>\n'
        '  <path d="M290 162h20M290 172h14"/>\n'
        + spark(116, 62, 5) + spark(240, 56, 5) + spark(56, 212, 5) + spark(306, 210, 5)
        + dot(106, 114, 3) + dot(252, 126, 3) + dot(180, 50, 3),
        ["餐饮", "电商", "通用"],
        ["成功状态", "订单已送达", "外卖", "餐袋", "餐饮配送", "success state", "order delivered", "food delivery", "takeaway", "restaurant", "app"],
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
    # Strict pixel-by-pixel alpha inspection
    im = Image.open(out)
    assert im.mode == "RGBA", (out, im.mode)
    assert im.size == (w * scale, h * scale), (out, im.size)
    alpha_data = list(im.getchannel("A").getdata())
    unique_alphas = sorted(set(alpha_data))
    assert set(unique_alphas).issubset({0, 255}), (out, unique_alphas)
    assert 0 in unique_alphas and 255 in unique_alphas, (out, unique_alphas)
    for cx, cy in [(0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)]:
        assert im.getpixel((cx, cy))[3] == 0, (out, cx, cy, im.getpixel((cx, cy)))
    return unique_alphas, alpha_data.count(0), alpha_data.count(255)

idx = json.load(open(LIB / "index.json"))
made = []
alpha_report = []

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
        uniq, c0, c255 = render(p, w, h, s, out)
        alpha_report.append((str(out.relative_to(LIB)), f"{w*s}x{h*s}", uniq, c0, c255))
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
        "license": "MIT",
        "license_url": "https://github.com/AusanKirito/ui-library/blob/main/LICENSE",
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
        "notes": "自创（2026-12-29 r2 轮转 illustrations）手写 SVG；描边 2px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 8/12/16 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。PNG 1x/2x/3x 透明底，currentColor 烘焙为 #314158（neutral-700），抗锯齿边缘按 50% 阈值二值化，Alpha 只有 0 或 255。",
    }
    (LIB / "_meta" / f"{name}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    idx["assets"] = [a for a in idx["assets"] if a["name"] != name] + [meta]
    made.append(name)

A = idx["assets"]
# Verify no duplicate names
names = [a["name"] for a in A]
assert len(names) == len(set(names)), "Duplicate names found in index.json!"

idx["count"] = len(A)
idx["generated"] = TODAY
idx["updated"] = TODAY
idx["counts_by_type"] = dict(sorted(Counter(a["type"] for a in A).items()))
idx["counts_by_source"] = dict(sorted(Counter(a["source"] for a in A).items()))
json.dump(idx, open(LIB / "index.json", "w"), ensure_ascii=False, indent=2)

# Contact sheet: light + dark rows (all 3 at @2x for uniform crisp stroke weight)
cells = [Image.open(LIB / m["png"][1]) for m in A if m["name"] in made]
pad = 48
W = sum(c.width for c in cells) + pad * (len(cells) + 1)
H = max(c.height for c in cells)
row_h = H + 80
sheet = Image.new("RGB", (W, 2 * row_h), (0xF8, 0xFA, 0xFC))
sheet.paste((0x0F, 0x17, 0x2B), (0, row_h, W, 2 * row_h))
x = pad
for c in cells:
    y = (row_h - c.height) // 2
    sheet.paste(c, (x, y), c)
    dark = Image.new("RGBA", c.size, (0xF1, 0xF5, 0xF9, 255))
    sheet.paste(dark, (x, y + row_h), c.getchannel("A"))
    x += c.width + pad

sp = LIB / "_previews" / f"sheet_selfmade-illustrations_{TODAY}_r2.png"
sheet.save(sp)

print("OK:", made)
print("count:", idx["count"], "illustration:", idx["counts_by_type"]["illustration"], "self-made:", idx["counts_by_source"]["self-made"])
print("sheet:", sp, sheet.size)
print("ALPHA CHECK REPORT (all 9 PNGs):")
for row in alpha_report:
    print(" ", row)
