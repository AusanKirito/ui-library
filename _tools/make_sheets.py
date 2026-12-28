#!/usr/bin/env python3
"""把组件预览拼成带文件名的总览图 _previews/sheet-*.png（Page 每页最多 20 张图，所以组件走拼图）。
先运行 make_previews.py，再运行本脚本。分组见 GROUPS。"""
import json, subprocess, shutil
from pathlib import Path
LIB = Path(__file__).resolve().parent.parent
P = LIB / "_previews"; TMP = LIB / "_tools" / "_tmp"; TMP.mkdir(exist_ok=True)
CHROME = shutil.which("google-chrome") or shutil.which("chromium")
GROUPS = {  # sheet 名 -> 该图包含的素材类型
    "sheet-controls": ["button", "toggle", "checkbox", "badge"],
    "sheet-cards-feedback": ["card", "alert", "modal"],
    "sheet-inputs-nav": ["input", "nav"],
}
idx = json.load(open(LIB / "index.json"))["assets"]
for key, types in GROUPS.items():
    items = [a for a in idx if a["type"] in types]
    if not items: continue
    cells = "".join(
        f'<div class="c"><div class="i"><img src="{(P/(a["name"]+".png")).as_uri()}"></div>'
        f'<div class="l">{a["name"]}</div></div>' for a in items)
    html = f'''<body style="margin:0;background:#F8FAFC;font-family:ui-monospace,Menlo,monospace">
<style>.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:20px;width:1400px;box-sizing:border-box}}
.c{{background:#fff;border:1px solid #CAD5E2;border-radius:12px;padding:12px}}
.i{{height:260px;display:flex;align-items:center;justify-content:center;background:#F8FAFC;border-radius:8px}}
.i img{{max-width:100%;max-height:260px;object-fit:contain;image-rendering:auto}}
.l{{margin-top:10px;font-size:14px;color:#314158;word-break:break-all}}</style><div class="g">{cells}</div></body>'''
    f = TMP / f"{key}.html"; f.write_text(html)
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
        "--window-size=1400,2400", "--virtual-time-budget=3000", f"--screenshot={P/(key+'.png')}", f.as_uri()],
        check=True, capture_output=True, timeout=90)
    from PIL import Image
    im = Image.open(P/(key+".png")).convert("RGB")
    rows = (len(items)+2)//3
    h = 20 + rows*(12+260+12+10+20+12+20)  # 近似；再按底部空白裁掉
    bg = Image.new("RGB", im.size, "#F8FAFC")
    from PIL import ImageChops
    bbox = ImageChops.difference(im, bg).getbbox()
    im.crop((0, 0, im.width, min(im.height, bbox[3]+20) if bbox else im.height)).save(P/(key+".png"))
    print(key, len(items), im.size)
