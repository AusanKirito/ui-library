#!/usr/bin/env python3
"""生成浏览 Page 用的数据块 _previews/page-data.txt（粘贴进 canvas 源码「数据块」那一段即可）。
- ASSETS：每个素材的元数据（含外链核对 ex、质量标记 fl）
- ICONS：每个图标拆成基本图形（path/circle/rect），页面里用内联 SVG 渲染，所以颜色/描边/尺寸可以实时调
- SWATCHES：设计令牌色板
"""
import json, re, xml.etree.ElementTree as ET
from pathlib import Path
LIB = Path(__file__).resolve().parent.parent
idx = json.load(open(LIB / "index.json"))
tok = json.load(open(LIB / "00-tokens" / "tokens.json"))
URL = re.compile(r'(?:src|href)=["\'](https?://[^"\']+)["\']|url\(["\']?(https?://[^)"\']+)|@import\s+["\'](https?://[^"\']+)')
KEEP = {"d": "d", "cx": "cx", "cy": "cy", "r": "r", "x": "x", "y": "y", "width": "width", "height": "height", "rx": "rx",
        "transform": "transform", "fill-rule": "fillRule", "clip-rule": "clipRule"}
def ext_hosts(path):
    t = (LIB / path).read_text(errors="ignore")
    hosts = set()
    for m in URL.finditer(t):
        u = next(g for g in m.groups() if g)
        if "w3.org" in u: continue
        hosts.add(re.sub(r"^https?://([^/]+).*", r"\1", u))
    return sorted(hosts)
def num(v):
    f = float(v); return int(f) if f == int(f) else f
def parse_icon(path):
    t = re.sub(r"<!--.*?-->", "", (LIB / path).read_text(), flags=re.S)
    root = ET.fromstring(t)
    vb = num(root.attrib["viewBox"].split()[2])
    ow = [None]
    els = []
    def walk(node, inh):
        cur = dict(inh)
        for k in ("fill", "stroke", "stroke-width"):
            if k in node.attrib: cur[k] = node.attrib[k]
        tag = node.tag.split("}")[1]
        if tag in ("path", "circle", "rect"):
            e = {"t": tag}
            for k, v in node.attrib.items():
                if k in KEEP: e[KEEP[k]] = num(v) if re.fullmatch(r"-?[\d.]+", v) and k != "d" else v
            e["s"] = 1 if cur.get("stroke", "none") != "none" else 0
            e["f"] = 1 if cur.get("fill", "none") != "none" else 0
            if e["s"] and ow[0] is None and "stroke-width" in cur: ow[0] = num(cur["stroke-width"])
            els.append(e)
        for c in node: walk(c, cur)
    walk(root, {})
    return {"v": vb, "o": ow[0], "e": els}
PRE, out, icons = [], [], {}
for a in idx["assets"]:
    f = a["file"]
    flags = []
    if a["type"] == "icon" and a.get("stroke_width"): flags.append(f"描边 {a['stroke_width']}px")
    if a["type"] == "icon" and a["style"] == "fill": flags.append("实心")
    if "stroke-opacity" in a["notes"]: flags.append("半透明描边")
    if "绿色" in a["notes"]: flags.append("绿色主色")
    if "已修改" in a["notes"]: flags.append("已按令牌改造")
    if a["source"] == "self-made": flags.append("自创")
    hosts = ext_hosts(f) if a["format"] == "html" else []
    url = a["source_url"]
    if url:
        m = re.match(r"(.*?/(?:blob|tree)/[0-9a-f]{40}/|.*/)", url)
        pre = m.group(1) if m else ""
        if pre not in PRE: PRE.append(pre)
        u = f"{PRE.index(pre)}|" + url[len(pre):]
    else:
        u = ""
    out.append({"n": a["name"], "t": a["type"], "p": a["platform"], "s": a["style"], "sc": "·".join(a["scene"]), "tg": a["tags"],
                "src": "自创" if a["source"] == "self-made" else a["source"], "u": u, "lic": a["license"],
                "d": f.rsplit("/", 1)[0], "sz": a["size"], "fl": flags, "ex": hosts})
    if a["type"] == "icon": icons[a["name"]] = parse_icon(f)
col = tok["color"]
sw = [[k, v["value"]] for k, v in col.items() if "value" in v] + [["dark/" + k, v["value"]] for k, v in col["dark"].items()]
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
txt = "const PRE: string[] = " + J(PRE) + ";\n"
txt += "const ASSETS = " + J(out) + ";\n"
txt += "const ICONS: Record<string, IconData> = " + J(icons) + ";\n"
txt += "const SWATCHES: [string, string][] = " + J(sw) + ";\n"
txt += f'const UPDATED = "{idx["generated"]}";\n'
(LIB / "_previews" / "page-data.txt").write_text(txt)
print(len(txt), len(out), len(icons))
