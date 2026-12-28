#!/usr/bin/env python3
"""为 index.json 里的每个素材生成预览 PNG，输出到 _previews/<name>.png。
用法: python3 _tools/make_previews.py [--force]
依赖: google-chrome（headless）、Pillow。预览底色为浅灰 #F8FAFC（仅用于预览图，不是素材本身；素材保持透明）。
增量: 预览比源文件新就跳过。
"""
import json, os, subprocess, sys, re, shutil, tempfile
from pathlib import Path
from PIL import Image, ImageChops

LIB = Path(__file__).resolve().parent.parent
OUT = LIB / "_previews"; OUT.mkdir(exist_ok=True)
TMP = LIB / "_tools" / "_tmp"; TMP.mkdir(exist_ok=True)
BG = "#F8FAFC"
FORCE = "--force" in sys.argv
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "chromium"

def shot(url, png, w, h, scale=1, budget=6000):
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
        f"--window-size={w},{h}", f"--force-device-scale-factor={scale}", f"--virtual-time-budget={budget}",
        f"--screenshot={png}", url], check=True, capture_output=True, timeout=90)

def autocrop(png, pad=16):
    im = Image.open(png).convert("RGB")
    bg = Image.new("RGB", im.size, im.getpixel((0, 0)))
    bbox = ImageChops.difference(im, bg).getbbox()
    if bbox:
        l, t, r, b = bbox
        im = im.crop((max(0, l-pad), max(0, t-pad), min(im.width, r+pad), min(im.height, b+pad)))
    # 统一铺到浅灰底，保证 alpha 100%
    canvas = Image.new("RGB", (im.width+0, im.height+0), BG); canvas.paste(im); canvas.save(png)

def main():
    idx = json.load(open(LIB / "index.json"))
    made, skipped, failed = 0, 0, []
    for a in idx["assets"]:
        name, src = a["name"], LIB / a["file"]
        png = OUT / f"{name}.png"
        if png.exists() and not FORCE and png.stat().st_mtime > src.stat().st_mtime:
            skipped += 1; continue
        try:
            t, plat, ext = a["type"], a["platform"], a["format"]
            if ext == "svg":
                svg = src.read_text()
                if t == "icon":
                    html = f'<body style="margin:0;background:{BG};color:#0F172B"><div style="width:160px;height:160px;display:flex;align-items:center;justify-content:center"><div style="width:96px;height:96px">{svg.replace("<svg","<svg width=96 height=96",1) if "width=" not in svg else re.sub(r"width=\"24\"","width=\"96\"",re.sub(r"height=\"24\"","height=\"96\"",svg))}</div></div></body>'
                    w, h, sc = 160, 160, 2
                else:
                    html = f'<body style="margin:0;background:{BG};color:#334155"><div style="width:480px;height:360px">{re.sub(r"<svg","<svg width=480 height=360",svg,count=1) if "width=" not in svg.split(">")[0] else svg}</div></body>'
                    w, h, sc = 480, 360, 2
                f = TMP / f"{name}.html"; f.write_text(html)
                shot(f.as_uri(), png, w, h, sc, 1000)
            else:
                html = src.read_text()
                if t == "template":
                    w, h = (390, 844) if plat == "app" else (1440, 900)
                    shot(src.as_uri(), png, w, h, 1, 8000)
                else:
                    w, h = (420, 500) if plat == "app" else (900, 560)
                    f = src
                    if "<dialog" in html:  # 弹窗默认关闭，截图用临时副本把它打开（不改源文件）
                        f = src.with_name(f".{name}.preview.html")
                        f.write_text(html.replace("<dialog", "<dialog open", 1))
                    try: shot(f.as_uri(), png, w, h, 2, 4000)
                    finally:
                        if f != src: f.unlink(missing_ok=True)
                    autocrop(png, 32)
            made += 1
        except Exception as e:
            failed.append((name, str(e)[:200]))
    print(json.dumps({"made": made, "skipped": skipped, "failed": failed}, ensure_ascii=False))

main()
