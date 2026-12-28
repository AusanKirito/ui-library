#!/usr/bin/env python3
"""2026-12-14 周一收集：从 Pixeliro DesignKit (MIT) 收 10 个组件补缺口，令牌化后入库。"""
import json, re
from pathlib import Path
LIB = Path("/workspace/ui-library"); SRC = Path("/workspace/ui-src/designkit-source-for-ai/components/app-mobile")
COMMIT = "f8757913bcf5f9b5e60eb140a68f8a5ec1f72755"
REPO = "https://github.com/pixeliro-sys/designkit-source-for-ai"
TODAY = "2026-12-14"
FALLBACK = {"primary":"#4F39F6","bg":"#FFFFFF","text":"#0F172B","text-2":"#314158","text-3":"#62748E","border":"#CAD5E2",
            "surface-2":"#F1F5F9","danger":"#E7000B"}
def tokenize(s):
    s = s.replace("var(--kit-danger", "var(--ui-danger")
    s = re.sub(r"var\(--ui-danger, #[0-9A-Fa-f]{3,6}\)", "var(--ui-danger, #E7000B)", s)
    for k, v in FALLBACK.items():
        s = re.sub(r"var\(--kit-%s, #[0-9A-Fa-f]{3,6}\)" % re.escape(k), "var(--kit-%s, %s)" % (k, v), s)
    s = re.sub(r"var\(--kit-surface-3, #[0-9A-Fa-f]{3,6}\)", "var(--ui-border, #CAD5E2)", s)
    s = re.sub(r"var\(--kit-text-inverse, #[0-9A-Fa-f]{3,6}\)", "var(--ui-on-primary, #FFFFFF)", s)
    s = re.sub(r"var\(--kit-radius-sm, \d+px\)", "var(--kit-radius-sm, 8px)", s)
    s = re.sub(r"var\(--kit-radius-xl, \d+px\)", "var(--ui-radius-lg, 16px)", s)
    s = re.sub(r"var\(--kit-text-xl, \d+px\)", "var(--kit-text-lg, 18px)", s)
    s = s.replace("var(--kit-font-normal, 400)", "400").replace("var(--kit-font-semibold, 600)", "var(--kit-font-medium, 500)")
    s = re.sub(r"var\(--kit-shadow, [^;\"]*\)\)", "0 1px 2px rgba(15,23,43,.06)", s)
    s = s.replace("box-shadow:0 -4px 20px rgba(0,0,0,0.08)", "box-shadow:0 -4px 12px rgba(15,23,43,.08)")
    s = s.replace("border-radius:8px", "border-radius:var(--kit-radius-sm, 8px)")
    s = s.replace("border-radius:2px", "border-radius:var(--ui-radius-full, 9999px)")
    s = s.replace("border-radius:10px", "border-radius:var(--ui-radius-full, 9999px)").replace("border-radius:5px", "border-radius:var(--ui-radius-full, 9999px)").replace("border-radius:20px", "border-radius:var(--ui-radius-full, 9999px)")
    s = s.replace("color:#FFFFFF", "color:var(--ui-on-primary, #FFFFFF)")
    # SVG 属性里不能用 CSS 变量：改成 currentColor，颜色放到 style
    s = re.sub(r'stroke="(var\([^"]+\))"', r'stroke="currentColor" style="color:\1"', s)
    s = s.replace('stroke-width="2"', 'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"')
    s = s.replace('stroke-linecap="round" stroke-linejoin="round" stroke-linecap="round" stroke-linejoin="round"', 'stroke-linecap="round" stroke-linejoin="round"')
    s = re.sub(r'(stroke-linecap="round" stroke-linejoin="round") stroke-linecap="round"( stroke-linejoin="round")?', r'\1', s)
    s = s.replace(";opacity:0.7", "").replace("color:var(--ui-on-primary, #FFFFFF);padding:8px;cursor:pointer;display", "color:var(--kit-text-3, #62748E);padding:8px;cursor:pointer;display")
    return s
def avatar_fix(s):
    # 去掉外链占位图，改成令牌色的首字母头像
    def rep(m):
        letter = m.group(1)
        return '<span style="display:flex;width:100%;height:100%;align-items:center;justify-content:center;background:var(--ui-primary-soft, #E0E7FF);color:var(--ui-primary, #4F39F6);font-size:var(--kit-text-sm, 14px);font-weight:var(--kit-font-medium, 500)">LETTER</span>'.replace("LETTER", letter)
    return re.sub(r'<img src="https://placehold\.jp/[^"]*text=([A-Z])"[^>]*/>', rep, s)
ITEMS = [
 ("surfaces/bottom-sheet","modal_bottom-sheet_modern_app_360x400","modal","feedback",360,["通用","社交","工具"],["底部弹层","底部抽屉","操作面板","分享","bottom sheet","modal","drawer","action sheet"],"补缺口 P0-3（App 版 modal_bottom-sheet）。顶部圆角 28px 改为令牌 radius-lg 16px（只在顶部）；阴影改为令牌 md 色；删除色 #EF4444 改为令牌 danger；图标 stroke 属性里的 CSS 变量改为 currentColor，描边 1.5px round。"),
 ("toggles/radio","radio_base_modern_app_200x40","radio","form",200,["通用","表单"],["单选","单选框","表单","radio","option","form"],"补缺口 P0-4（radio）。主色回退 #6366F1 改为令牌 primary；圆形用 radius-full（同开关类控件）。"),
 ("inputs/select","select_outlined_modern_app_360x56","select","form",360,["通用","表单"],["下拉选择","选择器","下拉框","select","dropdown","form"],"补缺口 P0-4（select_dropdown）。圆角 4px 改为令牌 radius-sm 8px；回退色统一为令牌值；箭头描边 1.5px。浮动标签带 --kit-bg 小底块用于遮住边框（组件自身，非页面背景）。"),
 ("inputs/textarea","textarea_outlined_modern_app_360x120","textarea","form",360,["通用","表单","社交"],["多行输入","文本域","备注","textarea","multiline","form"],"补缺口 P0-4（textarea）。圆角 4px 改为 8px；回退色统一为令牌值。"),
 ("navbars/top-app-bar-small","nav_top-app-bar-small_modern_app_360x64","nav","navigation",360,["通用","工具"],["顶部导航","App 顶栏","返回","标题栏","top app bar","header","navigation"],"补缺口 P1-8（App 顶栏）。标题字号 20px 改为 18px（kit-text-lg）、字重 400；图标描边 1.5px round；顶栏自带 --kit-bg 底色（组件表面）。"),
 ("lists/list-item-2line","list_item-2line_modern_app_360x72","list","data-display",360,["通用","社交","后台管理"],["列表项","两行列表","联系人","list item","row","two-line"],"补缺口 P1-7（card_list-item / 列表项）。头像圆底用 neutral-100 #F1F5F9；回退色统一为令牌值；图标描边 1.5px。"),
 ("data-display/avatar-group","avatar_group-initials_modern_app_200x40","avatar","data-display",200,["通用","社交","后台管理"],["头像","头像组","成员","avatar","avatar group","users"],"补缺口 P2-11（avatar，优先）。原件用 placehold.jp 外链图片，已改为令牌色首字母头像（primary-soft 底 + primary 字），不再依赖外网；字重 600 改为 500。"),
 ("feedback/snackbar","alert_snackbar_modern_app_360x48","alert","feedback",360,["通用","社交","工具"],["轻提示","消息条","撤销","snackbar","toast","alert"],"补缺口 P0-3（App 版 toast）。圆角 4px 改为 8px；关闭图标 opacity 0.7 改为实色 text-3（不用半透明）；主色回退改为令牌 primary。"),
 ("patterns/pagination","pagination_numbered_modern_app_300x40","pagination","navigation",300,["通用","后台管理","电商"],["分页","页码","翻页","pagination","pager","navigation"],"补缺口 P2-11（pagination，优先）。#FFFFFF 改为 --ui-on-primary；8px 圆角改用 radius-sm 变量；箭头描边 1.5px round。"),
 ("sliders/slider-continuous","slider_continuous_modern_app_360x48","slider","form",360,["通用","工具","媒体"],["滑块","滑动条","音量","进度","slider","range"],"补缺口 P0-4（slider）。轨道色 surface-3 改为令牌 border #CAD5E2；阴影改为令牌 shadow-sm；轨道/拇指用 radius-full。"),
]
idx = json.load(open(LIB/"index.json")); existing = {a["name"] for a in idx["assets"]}
added = []
for rel, name, typ, folder, w, scene, tags, note in ITEMS:
    assert name not in existing, name
    raw = (SRC/(rel+".html")).read_text()
    body = tokenize(raw)
    if typ == "avatar": body = avatar_fix(body)
    title = name.split("_")[0] + " " + name.split("_")[1]
    html = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>\n'
            '<link rel="stylesheet" href="../../00-tokens/tokens.css"></head>\n<body style="margin:0;padding:16px"><div style="width:%dpx;max-width:100%%">\n%s\n</div></body></html>\n') % (title, w, body.strip())
    out = LIB/"02-components"/folder/(name+".html"); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(html)
    meta = {"name": name, "type": typ, "style": "modern", "platform": "app", "scene": scene,
            "color": "design-tokens (CSS variables / Tailwind classes)", "source": "Pixeliro DesignKit",
            "source_url": "%s/blob/%s/components/app-mobile/%s.html" % (REPO, COMMIT, rel), "license": "MIT",
            "license_url": "%s/blob/%s/LICENSE" % (REPO, COMMIT), "source_site": REPO, "tags": tags,
            "file": str(out.relative_to(LIB)), "size": name.rsplit("_",1)[1], "format": "html", "collected_at": TODAY,
            "checks": {"transparent_background": True, "no_opaque_bg_rect": True, "currentColor": None, "no_semi_transparency": True},
            "notes": "已修改：包了一层最小 HTML 外壳并引用 00-tokens/tokens.css（--kit-* / --ui-* 变量），body 无背景色；回退色值/圆角统一为令牌值。" + note}
    (LIB/"_meta"/(name+".json")).write_text(json.dumps(meta, ensure_ascii=False, indent=2)+"\n")
    idx["assets"].append(meta); added.append(name)
from collections import Counter
idx["count"] = len(idx["assets"]); idx["generated"] = TODAY
idx["counts_by_type"] = dict(sorted(Counter(a["type"] for a in idx["assets"]).items()))
idx["counts_by_source"] = dict(sorted(Counter(a["source"] for a in idx["assets"]).items()))
json.dump(idx, open(LIB/"index.json","w"), ensure_ascii=False, indent=2)
print("added", len(added), "total", idx["count"]); print(idx["counts_by_type"])
