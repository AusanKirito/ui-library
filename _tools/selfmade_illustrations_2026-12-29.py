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

ART = [
    (
        "empty-media",
        "empty-state",
        "app",
        360,
        270,
        "No media yet",
        "A mobile media player card with a dashed empty video frame and play icon, scrubber bar below, surrounded by a floating music note badge, audio waveform card, and photo frame badge.",
        '  <path d="M48 232H312M76 242h32M252 242h32"/>\n'
        '  <rect x="82" y="84" width="170" height="136" rx="16"/>\n'
        '  <rect x="98" y="98" width="138" height="80" rx="12"/>\n'
        '  <rect x="129" y="113" width="76" height="50" rx="8" stroke-dasharray="4 4"/>\n'
        '  <path d="M162 128l15 10-15 10Z"/>\n'
        '  <path d="M100 194h24M132 194h64M210 194h24"/>\n'
        '  <circle cx="128" cy="194" r="4"/>\n'
        '  <path d="M100 206h40"/>\n'
        '  <circle cx="52" cy="118" r="20"/>\n'
        '  <path d="M50 125v-16l10-3v15"/>\n'
        '  <circle cx="46" cy="125" r="3.5"/>\n'
        '  <circle cx="56" cy="122" r="3.5"/>\n'
        '  <rect x="242" y="34" width="76" height="40" rx="12"/>\n'
        '  <path d="M258 54v0M266 46v16M274 42v24M282 48v12M290 44v20M298 50v8"/>\n'
        '  <circle cx="298" cy="172" r="20"/>\n'
        '  <path d="M287 179l6-7 5 4 5-7 6 10H287Z"/>\n'
        + dot(293, 165, 2)
        + spark(96, 52, 5) + spark(314, 114, 6) + spark(52, 178, 5)
        + dot(56, 74, 3) + dot(212, 54, 3) + dot(314, 212, 3),
        ["媒体", "内容", "通用"],
        ["空状态", "暂无媒体", "音视频", "播放器", "多媒体", "empty state", "no media", "audio", "video", "media player", "app"],
    ),
    (
        "order-preparing",
        "loading-state",
        "app",
        360,
        270,
        "Order preparing",
        "A restaurant serving cloche dome on a platter with rising steam waves, flanked by a floating order ticket on the left and a countdown clock badge and progress pill on the right.",
        '  <path d="M48 232H312M76 242h32M252 242h32"/>\n'
        '  <path d="M104 202h152"/>\n'
        '  <path d="M114 202c0 8 8 14 18 14h96c10 0 18-6 18-14"/>\n'
        '  <path d="M118 202a62 62 0 0 1 124 0"/>\n'
        '  <circle cx="180" cy="134" r="6"/>\n'
        '  <path d="M134 186a46 46 0 0 1 30-34"/>\n'
        '  <path d="M156 116c-4-7 4-13 0-20"/>\n'
        '  <path d="M180 110c-4-7 4-13 0-20"/>\n'
        '  <path d="M204 116c-4-7 4-13 0-20"/>\n'
        '  <rect x="44" y="88" width="66" height="78" rx="12"/>\n'
        '  <path d="M58 106h38"/>\n'
        '  <circle cx="60" cy="124" r="4"/>\n'
        '  <path d="M70 124h26"/>\n'
        '  <circle cx="60" cy="140" r="4"/>\n'
        '  <path d="M70 140h20"/>\n'
        '  <path d="M54 154h46" stroke-dasharray="3 4"/>\n'
        '  <circle cx="288" cy="96" r="22"/>\n'
        '  <path d="M288 84v12l8 5"/>\n'
        '  <path d="M288 79v2M288 111v2M271 96h2M303 96h2"/>\n'
        '  <rect x="256" y="138" width="64" height="30" rx="8"/>\n'
        '  <path d="M268 153h28"/>\n'
        + dot(308, 153, 3)
        + spark(114, 56, 5) + spark(248, 54, 6) + spark(54, 194, 5)
        + dot(68, 62, 3) + dot(316, 192, 3) + dot(246, 108, 3),
        ["餐饮", "电商", "通用"],
        ["加载状态", "制作中", "备餐中", "外卖", "餐饮订单", "loading state", "order preparing", "cooking", "dining", "food delivery", "app"],
    ),
    (
        "trip-booked",
        "success-state",
        "both",
        480,
        360,
        "Trip booked",
        "A horizontal boarding pass ticket with a flight route arc and barcode stub, accompanied by a floating luggage badge on the top-left, a location pin above center, and a success checkmark badge on the top-right.",
        '  <path d="M64 308H416M104 320h44M332 320h44"/>\n'
        '  <rect x="116" y="142" width="248" height="134" rx="16"/>\n'
        '  <path d="M292 154v110" stroke-dasharray="4 5"/>\n'
        '  <circle cx="144" cy="180" r="5"/>\n'
        '  <circle cx="262" cy="180" r="5"/>\n'
        '  <path d="M154 176c11-7 23-11 35-12M217 164c12 1 24 5 35 12" stroke-dasharray="4 4"/>\n'
        '  <path d="M196 164l14-4-5 12-3-5-6-3Z"/>\n'
        '  <path d="M138 212h62M138 224h42"/>\n'
        '  <path d="M222 212h46M222 224h32"/>\n'
        '  <rect x="138" y="242" width="58" height="18" rx="8"/>\n'
        '  <path d="M150 251h34"/>\n'
        '  <path d="M312 168v48M322 168v48M332 168v48M342 168v48"/>\n'
        '  <path d="M312 234h30M312 246h20"/>\n'
        '  <rect x="74" y="72" width="60" height="46" rx="12"/>\n'
        '  <path d="M92 72v-10a6 6 0 0 1 6-6h12a6 6 0 0 1 6 6v10"/>\n'
        '  <path d="M92 72v46M116 72v46"/>\n'
        '  <path d="M224 84c0-10 8-18 18-18s18 8 18 18c0 13-18 26-18 26s-18-13-18-26Z"/>\n'
        '  <circle cx="242" cy="84" r="6"/>\n'
        '  <circle cx="382" cy="90" r="26"/>\n'
        '  <path d="M371 90l7 7 15-16"/>\n'
        '  <path d="M382 54v6M418 90h-6M346 90h6"/>\n'
        + spark(170, 74, 6) + spark(318, 66, 5) + spark(84, 178, 6) + spark(414, 194, 6)
        + dot(68, 248, 3) + dot(156, 114, 3) + dot(408, 258, 3) + dot(308, 114, 3),
        ["出行", "通用", "电商"],
        ["成功状态", "行程已预订", "机票", "登机牌", "差旅出行", "success state", "trip booked", "boarding pass", "travel", "itinerary"],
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
        "notes": "自创（2026-12-29 轮转 illustrations）手写 SVG；描边 2px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 8/12/16 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。PNG 1x/2x/3x 透明底，currentColor 烘焙为 #314158（neutral-700），抗锯齿边缘按 50% 阈值二值化，Alpha 只有 0 或 255。",
    }
    (LIB / "_meta" / f"{name}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    idx["assets"] = [a for a in idx["assets"] if a["name"] != name] + [meta]
    made.append(name)

A = idx["assets"]
idx["count"] = len(A)
idx["generated"] = TODAY
idx["updated"] = TODAY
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
