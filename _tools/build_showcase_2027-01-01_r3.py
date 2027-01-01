#!/usr/bin/env python3
"""2027-01-01 r3 Web 后台（第十七期）：Flowly 工作空间 · 集成、审计与权限管理后台。"""
import json, re
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

L = Path(__file__).resolve().parent.parent
OUT = L / "05-showcase/2027-01-01_r3"
OUT.mkdir(parents=True, exist_ok=True)
A = {a["name"]: a for a in json.loads((L / "index.json").read_text(encoding="utf-8"))["assets"]}
used = {"web": [], "app": []}
page = "web"
STYLES = {}

ICONS = [
    ("arrow-right", "前往"), ("menu", "菜单"), ("workflow", "工作流"),
    ("sliders-horizontal", "高级筛选"), ("scroll-text", "审计日志"),
    ("handshake", "合作集成"), ("columns-3", "分栏布局"), ("list-filter", "列表筛选"),
    ("table-2", "数据表格"), ("user-plus", "邀请成员"), ("link", "连接"),
    ("braces", "开发者"), ("archive", "归档"),
]

def use(n):
    assert n in A, n
    if n not in used[page]:
        used[page].append(n)
    return A[n]

def restore(s):
    for attr in ["viewBox", "preserveAspectRatio", "clipPath", "gradientUnits", "gradientTransform"]:
        s = re.sub(r'(?<![\w-])' + attr.lower() + '=', attr + '=', s) if attr.lower() != attr else s
    s = s.replace("viewBox=", "viewBox=")
    return s

def frag(s):
    return BeautifulSoup(s, "html.parser")

def icon(name, style="line", size=18):
    n = f"icon_{name}_{style}_both_24"
    s = (L / use(n)["file"]).read_text(encoding="utf-8").strip()
    end = s.index(">")
    head = re.sub(r' (?:width|height)="[^"]*"', "", s[:end])
    return head + f' width="{size}" height="{size}" class="ic" data-asset="{n}">' + s[end + 1:]

def illus(name):
    n = f"illustration_{name}_line_web_480x360"
    s = (L / use(n)["file"]).read_text(encoding="utf-8").strip()
    end = s.index(">")
    head = re.sub(r' (?:width|height)="[^"]*"', "", s[:end])
    return head + f' class="illus" data-asset="{n}">' + s[end + 1:]

BASE = """
*,*::before,*::after{box-sizing:border-box}
:host{display:block;min-width:0;width:100%;font-family:var(--ui-font);color:var(--ui-text);font-size:var(--kit-text-sm);line-height:1.5}
.inner{min-width:0;width:100%;color:var(--ui-text);
--kit-primary:var(--ui-primary);--kit-primary-fg:var(--ui-on-primary);
--kit-secondary:var(--ui-primary-soft);--kit-bg:var(--ui-bg);--kit-surface:var(--ui-surface);
--kit-border:var(--ui-border);--kit-text:var(--ui-text);--kit-text-2:var(--ui-text-2);--kit-text-3:var(--ui-text-3)}
.inner.dark{--kit-surface-2:var(--ui-border)}
.inner:not(.dark){--kit-surface-2:var(--ui-press-bg)}
[data-root]{width:100%!important;max-width:100%!important;margin:0!important}
*,*::before,*::after{transition:none!important;animation:none!important}
"""

def prefixes(css_items):
    out = []
    for p in ["al", "rp", "sk", "ig", "ft"]:
        for sel, rule in css_items:
            out.append(",".join("." + p + "-" + x.strip() for x in sel.split(",")) + "{" + rule + "}")
    return "\n".join(out)

MOBILE = """
[data-root]{padding:14px!important}
[data-root]{overflow-wrap:anywhere}
.ui-kpi-sparkline,[data-root].stats{grid-template-columns:minmax(0,1fr)!important}
[data-root].stats{grid-template-columns:repeat(2,minmax(0,1fr))!important;padding:16px 12px!important;gap:14px!important}
.stats>div{min-width:0!important;flex:0 0 auto!important}
.stats>div>div:first-child{font-size:26px!important}
.ui-kpi-sparkline .panel{padding:16px}
.ig-grid{grid-template-columns:minmax(0,1fr)!important}
.ig-card{padding:12px}
.dn-main{grid-template-columns:minmax(0,1fr)!important;gap:12px}
.dn-svg{width:200px!important;height:200px!important;margin:0 auto}
.lc-top,.adm-head,.adm-foot,.lc-legends{flex-wrap:wrap;gap:8px}
.adm svg{max-width:100%}
.sm-bar{padding:12px!important}
.sm-actions{flex-wrap:wrap}
.row,.drawer-ftr{flex-wrap:wrap}
.quota-top{flex-wrap:wrap}
.q-meta{flex-wrap:wrap;gap:4px}
""" + prefixes([
    ("head,bottom,toolbar,actions,summary,tabs", "flex-wrap:wrap;gap:8px"),
    ("head", "flex-direction:column;align-items:stretch;gap:12px"),
    ("heading", "align-items:flex-start"),
    ("actions", "align-items:center"),
    ("title", "font-size:16px;line-height:24px"),
    ("field", "width:100%;max-width:100%"),
    ("ico", "width:32px;height:32px"),
]) + """
.al-table{display:block;border:0}
.al-table colgroup,.al-table thead{display:none}
.al-table tbody{display:grid;gap:10px}
.al-table tbody tr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:6px 10px;gap:6px 10px}
.al-table tbody td{display:flex!important;flex-direction:column;align-items:flex-start;justify-content:flex-start;gap:3px;padding:5px 0!important;border:0!important;background:transparent!important;min-width:0;width:auto!important;text-align:left!important;white-space:normal!important}
.al-table tbody td::before{content:attr(data-label);font-size:11px;line-height:16px;color:var(--ui-text-3);font-weight:500}
.al-table tbody tr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:4px 10px;padding:10px 12px}
.al-table tbody td:nth-child(1){grid-column:1;grid-row:1}
.al-table tbody td:nth-child(3){grid-column:2;grid-row:1}
.al-table tbody td:nth-child(6){grid-column:3;grid-row:1}
.al-table tbody td:nth-child(2){grid-column:1/3;grid-row:2}
.al-table tbody td:nth-child(7){grid-column:3;grid-row:2;align-items:flex-end;justify-content:flex-end}
.al-table tbody td:nth-child(4){grid-column:1/3;grid-row:3}
.al-table tbody td:nth-child(5){grid-column:3;grid-row:3}
.al-actor{min-width:0}.al-actor>div{min-width:0}
.al-time{white-space:nowrap;overflow-wrap:normal}

.rp-table col:first-child{width:32%!important}
.rp-table col:not(:first-child){width:17%!important}
.rp-table th,.rp-table td{padding:8px 3px!important}
.rp-table th:first-child,.rp-table td:first-child{padding-left:7px!important}
.rp-table thead th{font-size:11px!important;line-height:16px!important;text-align:center;overflow-wrap:normal}
.rp-table thead th:first-child{text-align:left}
.rp-table tbody td:first-child div,.rp-table tbody td:first-child span{overflow-wrap:normal}
.sk-table{display:none}
.sk-mobile{display:grid;gap:8px}
"""

MOBILE_FIX = '\n.sm-bar{flex-direction:column;align-items:stretch;gap:12px}\n.sm-left{display:grid;grid-template-columns:32px minmax(0,1fr);width:100%;gap:10px}\n.sm-ico{width:32px;height:32px}\n.sm-body{min-width:0;width:100%}\n.sm-actions{justify-content:flex-end}\n.rp-table col:first-child{width:27%!important}\n.rp-table col:not(:first-child){width:18.25%!important}\n.rp-table th,.rp-table td{padding:8px 2px!important}\n.rp-table th:first-child{padding:8px 6px!important}\n.rp-role{font-size:11px!important;line-height:16px!important;white-space:nowrap;letter-spacing:-.4px}\n.rp-pdesc{font-size:10px!important;line-height:15px!important}\n.rp-table .rp-cell button{max-width:100%}\n.rp-pdesc:not(.rp-cell *){display:none}\n.dn-main{grid-template-columns:minmax(0,1fr)!important}\n.dn-svg{width:200px;height:200px}\n.dn-item{grid-template-columns:8px minmax(0,1fr) 64px 44px;padding:6px 10px;font-size:13px}\n.lc-top{align-items:flex-start}\n.app-tabs{white-space:nowrap}\n'

MOBILE_FIX += '\n.rp-table{display:block;border:0}\n.rp-table colgroup,.rp-table thead{display:none}\n.rp-table tbody{display:block}\n.rp-table tbody tr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);margin-bottom:8px;padding:10px;gap:8px;background:var(--ui-bg)}\n.rp-table tbody tr.rp-group{display:block;border:0;margin:12px 0 6px;padding:0}\n.rp-table tbody tr > :first-child{grid-column:1/-1;text-align:left;padding:0!important;border:0!important}\n.rp-table tbody tr.rp-group th{padding:6px 8px!important;display:block}\n.rp-table tbody td{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:4px 0!important;border:0!important;background:transparent!important}\n.rp-table tbody td::before{content:attr(data-role);font-size:11px;line-height:16px;color:var(--ui-text-2);white-space:nowrap}\n.rp-table tbody .rp-pdesc{display:block!important;font-size:11px!important;line-height:17px!important}\n'

def replace_text(root, mapping):
    for t in list(root.find_all(string=True)):
        if t.parent and t.parent.name in ["style", "script", "svg"]:
            continue
        key = str(t).strip()
        if key in mapping:
            t.replace_with(mapping[key])

def comp(n, dark=False, state="default"):
    a = use(n)
    src = L / a["file"]
    soup = BeautifulSoup(src.read_text(encoding="utf-8"), "html.parser")
    css = "\n".join(t.get_text() for t in soup.select("style"))
    theme = soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
    root = None
    if theme is not None:
        si = ["default", "hover", "pressed", "disabled"].index(state)
        blocks = theme.select(".block")
        if blocks:
            kids = [c for c in blocks[si].find_all(recursive=False) if "cap" not in (c.get("class") or [])]
            root = kids[-1]
        else:
            root = theme.select_one(f'[data-state="{state}"]')
    else:
        root = next(c for c in soup.body.find_all(recursive=False) if c.name not in ["style", "script"])

    extra = ""
    links = ""
    for l in soup.select('link[rel="stylesheet"]'):
        href = l.get("href", "")
        if "vendor/" in href:
            links += '<link rel="stylesheet" href="../../00-tokens/vendor/hyperui-tailwind.css">'

    if n == "nav_sidebar-accordion_modern_web_240x900":
        logo = root.find("span")
        logo.clear()
        logo.append(frag(icon("workflow", "fill", 22) + "<span>Flowly</span>"))
        logo["class"] = ["show-logo"]
        items = root.find("ul").find_all("li", recursive=False)
        # Preserve the library sidebar structure; localize labels and attach library icons for this showcase.
        entries = [
            ("工作空间总览", "columns-3", "#overview", []),
            ("集成与工作流", "handshake", "#integrations", [("集成中心", "#integrations"), ("成员与引导", "#onboarding")]),
            ("审计日志", "scroll-text", "#audit", []),
            ("资源与监控", "sliders-horizontal", "#monitoring", []),
            ("团队与安全", "user-plus", "#permissions", [("角色权限", "#permissions"), ("成员同步", "#loading")]),
        ]
        sidebar_uls = []
        for li, (label, ic, href, children) in zip(items, entries):
            if li.find("details"):
                sm = li.find("summary")
                chev = sm.find("span")
                sm.clear()
                sm.append(frag(icon(ic, "line", 18) + f'<span class="show-label">{label}</span>'))
                sm.append(chev)
                sub = li.find("ul")
                for child, (cl, ch) in zip(sub.find_all("a"), children):
                    links_text = cl
                    child.string = links_text
                    child["href"] = ch
                if len(children) and ic == "user-plus":
                    # last logout item
                    last = sub.find_all("a")[-1]
                    last.string = "退出登录"
                li.find("details")["open"] = ""
            else:
                el = li.find("a")
                el.clear()
                el.append(frag(icon(ic, "fill" if href == "#overview" else "line", 18) + f'<span class="show-label">{label}</span>'))
                el["href"] = href
        profile = root.find("img")
        profile.replace_with(frag('<span class="show-avatar">林</span>'))
        pb = root.find_all("p")[-1]
        pb.find("strong").string = "林悦"
        pb.find("span").string = "工作空间管理员"
        extra = """
        [data-root]{height:auto!important;min-height:100%;background:var(--ui-bg);border:0;font-family:var(--ui-font)}
        ul{list-style:none;margin:0;padding:0}a{color:inherit;text-decoration:none}
        .show-logo{display:flex!important;align-items:center!important;gap:10px;justify-content:flex-start!important;width:auto!important;height:auto!important;padding:4px 12px 12px!important;background:transparent!important;color:var(--ui-text)!important;font-size:24px;font-weight:700}
        .show-logo>.ic{color:var(--ui-primary);width:28px;height:28px}
        [data-root]>div:first-child>ul{display:grid;gap:4px;margin-top:12px}
        a,summary{font:500 13px/20px var(--ui-font)!important;color:var(--ui-text-2)!important;background:transparent!important;border-radius:var(--ui-radius-sm)!important}
        a:not(ul ul a),summary{display:flex!important;align-items:center;gap:10px;padding:10px 12px!important}
        summary{list-style:none;cursor:pointer}
        summary::-webkit-details-marker{display:none}
        summary svg:last-child{flex:none}
        .show-label{flex:1;text-align:left}
        ul ul{display:grid;gap:2px;margin:2px 0 4px 20px;padding-left:8px;border-left:1px solid var(--ui-border)}
        ul ul a{display:block!important;padding:6px 12px!important;font-size:12px!important}
        a[href="#overview"]{background:var(--ui-primary-soft)!important;color:var(--kit-secondary-fg)!important;font-weight:700!important}
        svg.size-5{width:16px;height:16px}
        [data-root]>div:last-child{position:static!important;border-top:1px solid var(--ui-border)!important}
        [data-root]>div:last-child>a{display:flex!important;padding:16px 12px!important;gap:10px}
        .show-avatar{display:flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:var(--ui-radius-full);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);font-weight:700;flex:none}
        p{margin:0;font-size:12px;color:var(--ui-text-2)!important}p span{display:block;color:var(--ui-text-3);font-size:11px}
        svg.ic{flex:none}
        """
    elif n == "nav_breadcrumbs-base_modern_web_auto":
        for el, (label, href) in zip(root.find_all("a"), [("Flowly", "#overview"), ("工作空间", "#overview"), ("管理控制台", "#overview")]):
            el.string = label
            el["href"] = href
        extra = """
        ol{display:flex;align-items:center;gap:4px;list-style:none;padding:0;margin:0;font-size:13px}
        li{display:flex;align-items:center}a{color:var(--ui-text-3);text-decoration:none}
        li:last-child a{color:var(--ui-text);font-weight:600}
        svg{width:14px;height:14px;color:var(--ui-text-3)}
        """
    elif n == "nav_top-app-bar-small_modern_app_360x64":
        bar = root.select_one("[data-component]")
        children = bar.find_all("div", recursive=False)
        children[0].clear(); children[0].append(frag(icon("menu", "line", 22)))
        children[1].string = "Flowly 管理工作台"
        children[1]["style"] = children[1].get("style", "") + ";font-weight:700;font-size:17px"
        extra = "[data-root]{padding:0!important}svg.ic{display:block}"
    elif n == "nav_bottom-nav-4_modern_app_360x80":
        bar = root.select_one("[data-component]")
        for el, (ic, label, href) in zip(bar.find_all("div", recursive=False), [
            ("columns-3", "总览", "#overview"), ("link", "集成", "#integrations"),
            ("scroll-text", "审计", "#audit"), ("user-plus", "权限", "#permissions")]):
            children = el.find_all("div", recursive=False)
            children[0].find("div").clear()
            children[0].find("div").append(frag(icon(ic, "fill" if label == "总览" else "line", 22)))
            children[1].string = label
        extra = "[data-root]{padding:0!important;border-top:1px solid var(--ui-border)}svg.ic{display:block}"
    elif n == "nav_status-bar_modern_app_390x32":
        replace_text(root, {"09:41": "21:55", "草稿已同步": "工作空间已同步"})
        extra = "[data-root]{padding:0 12px!important}"
    elif n == "card_stats-row_modern_web_auto":
        root = root.select_one(".stats") or root
        extra = """
        [data-root]{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr))!important;background:var(--ui-bg)!important;padding:20px 24px!important;gap:16px!important}
        [data-root]>div{min-width:0!important;flex:none!important}
        [data-root]>div>div:first-child{font-size:30px!important;line-height:1.25;white-space:nowrap}
        """
    elif n == "chart_donut_modern_web_auto":
        extra = """
        .dn-main{grid-template-columns:184px minmax(0,1fr);gap:12px}
        .dn-svg{width:184px;height:184px}
        .dn-item{grid-template-columns:8px minmax(0,1fr) 52px 38px;gap:6px;padding:8px 6px;white-space:nowrap;font-size:12px}
        """
    elif n == "card_kpi-sparkline_modern_web_auto":
        extra = "[data-root]{padding:0!important;background:transparent}.panel{background:var(--ui-bg)}"

    if page == "app" and n.startswith("table_audit-log"):
        heads = [th.get_text(" ", strip=True) for th in root.select("thead th")]
        for tr in root.select("tbody tr"):
            for i, td in enumerate(tr.find_all("td", recursive=False)):
                td["data-label"] = heads[i]

    if page == "app" and n.startswith("table_role-permissions"):
        roles = [th.select_one(".rp-role").get_text(strip=True) for th in root.select("thead th")[1:]]
        for tr in root.select("tbody tr"):
            for td, role in zip(tr.find_all("td", recursive=False), roles):
                td["data-role"] = role

    if page == "app" and n.startswith("skeleton_admin-table"):
        # On narrow screens, show skeleton member cards derived from the existing placeholder content.
        table = root.select_one("table")
        box = soup.new_tag("div")
        box["class"] = ["sk-mobile"]
        for tr in table.select("tbody tr")[:4]:
            td = tr.find("td")
            card = soup.new_tag("div")
            card["class"] = ["sk-mobile-card"]
            card.append(BeautifulSoup(td.decode_contents(), "html.parser"))
            box.append(card)
        table.insert_after(box)
        extra += ".sk-mobile-card{padding:12px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-md)}"

    root["data-root"] = ""
    key = n
    if key not in STYLES:
        sid = f"style-{len(STYLES)//2}"
        mobile = MOBILE + MOBILE_FIX if page == "app" else ""
        # Mobile stats override must follow the specific stats rule.
        if page == "app" and n == "card_stats-row_modern_web_auto":
            mobile += "[data-root].stats{grid-template-columns:repeat(2,minmax(0,1fr))!important;padding:16px 12px!important;gap:14px!important}[data-root].stats>div>div:first-child{font-size:26px!important}"
        STYLES[key] = sid
        STYLES[sid] = f'<template id="{sid}">{links}<style>{css}\n{BASE}\n{extra}\n{mobile}</style></template>'
    sid = STYLES[key]
    return (
        f'<div class="embed" data-asset="{n}" data-css="{sid}">'
        f'<template shadowrootmode="open"><div class="inner {"dark" if dark else ""}">{restore(str(root))}</div></template></div>'
    )

ASSETS = {
    "drawer": "drawer_filter-panel_modern_web_auto",
    "select": "select_multi-filter_modern_web_auto",
    "quota": "progress_quota-usage_modern_web_auto",
    "badge": "badge_status-dots_modern_web_auto",
    "audit": "table_audit-log_modern_web_auto",
    "roles": "table_role-permissions_modern_web_auto",
    "skeleton": "skeleton_admin-table_modern_web_auto",
    "integrations": "card_integrations-grid_modern_web_auto",
    "footer": "footer_saas-compact_modern_app_390xauto",
}
def C(k, dark=False, state="default"):
    return comp(ASSETS.get(k, k), dark, state)

def head(ic, title, sub="", style="line"):
    return f'<div class="sec-hd"><div><h2>{icon(ic,style,20)}{title}</h2>' + (f'<p>{sub}</p>' if sub else "") + "</div></div>"

def sec(id, content, cls=""):
    return f'<section id="{id}" class="sec {cls}">{content}</section>'

def band(ic, kicker, title, text, points, image, reverse=False, dark=False):
    pts = "".join(f'<li>{icon(i,"line",17)}<span>{t}</span></li>' for i,t in points)
    return f"""<div class="band {'reverse' if reverse else ''} {'dark dark-band' if dark else ''}">
<div class="band-copy"><div class="eyebrow">{icon(ic,'line',15)}{kicker}</div><h2>{title}</h2><p>{text}</p><ul>{pts}</ul></div>
<div class="band-art">{illus(image)}</div></div>"""

CSS = """
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--ui-surface);color:var(--ui-text);font-family:var(--ui-font);font-size:14px;line-height:1.5}
a{color:inherit;text-decoration:none}
h1,h2,h3,p,ul{margin:0}
svg.ic{display:inline-block;vertical-align:middle;flex:none}
.embed{min-width:0}
.shell{display:grid;grid-template-columns:224px minmax(0,1fr);width:1440px}
.sidebar{background:var(--ui-bg);border-right:1px solid var(--ui-border)}
.side-inner{padding-top:12px}
.side-extra{margin-top:16px;padding:16px 12px;border-top:1px solid var(--ui-border)}
.side-cap{font-size:11px;color:var(--ui-text-3);padding:0 12px 8px;font-weight:600}
.side-link{display:flex;align-items:center;gap:10px;padding:9px 12px;font-size:13px;color:var(--ui-text-2)}
.side-quota{margin:16px;padding:14px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);background:var(--ui-surface)}
.side-quota strong{display:block;font-size:13px;margin:8px 0 4px}
.side-quota p{font-size:12px;color:var(--ui-text-3)}
.main{min-width:0}
.topbar{height:60px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);display:flex;align-items:center;justify-content:space-between;padding:0 28px;gap:16px}
.crumbs{width:310px}
.top-right{display:flex;align-items:center;gap:12px;font-size:12px;color:var(--ui-text-2)}
.env{display:inline-flex;gap:6px;align-items:center;padding:4px 10px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-full)}
.dot{width:7px;height:7px;border-radius:var(--ui-radius-full);background:var(--ui-success)}
.content{padding:28px;display:grid;gap:32px;min-width:0}
.sec{display:grid;gap:16px;min-width:0;grid-template-columns:minmax(0,1fr)}
.sec>*{min-width:0}
.page-head{display:flex;align-items:center;justify-content:space-between;gap:16px}
h1{font-size:28px;line-height:1.3;letter-spacing:-.02em}
.page-head p{color:var(--ui-text-3);margin-top:4px;font-size:13px}
.actions{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:38px;padding:7px 14px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-sm);background:var(--ui-bg);color:var(--ui-text);font-size:13px;font-weight:600;white-space:nowrap}
.btn.primary{background:var(--ui-primary-hover);color:var(--ui-on-primary);border-color:var(--ui-primary-hover)}
.sec-hd h2{display:flex;align-items:center;gap:8px;font-size:18px;line-height:26px}
.sec-hd h2 .ic{color:var(--ui-primary)}
.sec-hd p{font-size:12px;color:var(--ui-text-3);margin:3px 0 0 28px}
.grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;align-items:start}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:stretch}
.charts{display:grid;grid-template-columns:1.15fr 1fr;gap:16px;align-items:stretch}
.stack{display:grid;gap:16px;min-width:0;align-content:start}
.band{display:grid;grid-template-columns:minmax(0,1fr) 440px;align-items:center;gap:24px;padding:20px 28px;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);color:var(--ui-text)}
.band.reverse{grid-template-columns:440px minmax(0,1fr)}
.band.reverse .band-art{order:-1}
.band h2{font-size:24px;line-height:1.35;margin:10px 0;letter-spacing:-.015em}
.band-copy>p{color:var(--ui-text-2);font-size:14px;line-height:1.75;max-width:560px}
.band ul{list-style:none;padding:0;margin-top:18px;display:grid;gap:9px}
.band li{display:flex;align-items:center;gap:8px;color:var(--ui-text-2);font-size:13px}
.band li .ic{color:var(--ui-primary)}
.eyebrow{display:inline-flex;align-items:center;gap:6px;padding:3px 10px;border-radius:var(--ui-radius-full);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);font-size:12px;font-weight:600}
.illus{display:block;width:100%;height:auto;color:var(--ui-text-2)}
.monitor{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}
.art-card{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:16px;display:flex;align-items:center;justify-content:center;min-width:0}
.dark{background:var(--ui-bg);color:var(--ui-text)}
.dark .illus{color:var(--ui-text-2)}
.app .monitor-art .illus{max-width:280px;margin:0 auto}
.dark-sec{padding:24px;border-radius:var(--ui-radius-lg);border:1px solid var(--ui-border)}
.icon-grid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px}
.icon-cell{display:flex;flex-direction:column;align-items:center;gap:8px;padding:14px 4px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);background:var(--ui-surface);text-align:center;min-width:0}
.icon-pair{display:flex;align-items:center;justify-content:center;gap:10px;color:var(--ui-text)}
.icon-pair .fill{display:flex;color:var(--ui-primary)}
.icon-cell b{font-size:12px;font-weight:500}
.icon-cell code{font:10px/14px var(--ui-font-mono);color:var(--ui-text-3);overflow-wrap:anywhere}
.filters{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.filter-art{display:grid;grid-template-columns:repeat(1,minmax(0,1fr));gap:16px}
.filter-layout{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:stretch}
.loading{display:grid;gap:16px}
.web-footer{display:grid;grid-template-columns:minmax(0,1fr) 440px;gap:28px;padding:28px;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);align-items:center}
.web-footer h3{font-size:22px;margin-bottom:10px}
.web-footer>div>p{color:var(--ui-text-2);line-height:1.8;margin-bottom:20px}
.footer-links{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 16px}
.footer-links a{display:flex;align-items:center;gap:8px;color:var(--ui-text-2);font-size:13px}
.note{font-size:11px;color:var(--ui-text-3);display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}

body.app{width:390px}
.app-top{background:var(--ui-bg);border-bottom:1px solid var(--ui-border)}
.app-tabs{display:flex;gap:6px;padding:10px 12px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border)}
.app-tabs a{flex:1;display:flex;align-items:center;justify-content:center;gap:4px;padding:6px 2px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-sm);font-size:12px;white-space:nowrap;background:var(--ui-bg);color:var(--ui-text-2)}
.app-tabs a.active{background:var(--ui-primary-soft);border-color:var(--ui-primary);color:var(--kit-secondary-fg)}
.app .content{padding:16px 12px;gap:26px}
.app .sec{gap:12px}
.app h1{font-size:23px}
.app .page-head{align-items:flex-start;flex-direction:column;gap:12px}
.app .actions{width:100%}
.app .btn{flex:1;padding:6px 6px;font-size:12px}
.app .grid2,.app .grid3,.app .charts,.app .monitor,.app .filters,.app .filter-layout{grid-template-columns:minmax(0,1fr);gap:12px}
.app .sec-hd h2{font-size:17px}
.app .sec-hd p{margin-left:0}
.app .band{display:flex;flex-direction:column;align-items:stretch;padding:16px;gap:8px}
.app .band.reverse .band-art{order:0}
.app .band h2{font-size:21px}
.app .band-copy>p{font-size:13px}
.app .band ul{margin-top:12px;gap:6px}
.app .band-art .illus{max-width:260px;margin:0 auto}
.app .band{display:flex}
.app .art-card{padding:12px}
.app .art-card .illus{max-width:280px}
.app .dark-sec{padding:12px;border-left:0;border-right:0;border-radius:var(--ui-radius-md)}
.app .icon-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.app .icon-cell{padding:10px 2px;gap:5px}
.app .icon-cell code{font-size:9px;overflow-wrap:normal;white-space:nowrap}
.app .web-footer{display:grid;grid-template-columns:minmax(0,1fr);padding:0;border:0;background:transparent;gap:12px}
.app .footer-intro{display:none}
.app .mobile-bottom{background:var(--ui-bg)}
"""

SCRIPT = """<script>
document.querySelectorAll('.embed[data-css]').forEach(h=>{
 const t=document.getElementById(h.dataset.css);
 if(t&&h.shadowRoot)h.shadowRoot.prepend(t.content.cloneNode(true));
});
</script>"""

NEW_ASSETS = [
    "icon_arrow-right_line_both_24",
    "icon_menu_line_both_24",
    "icon_workflow_line_both_24",
    "icon_sliders-horizontal_line_both_24",
    "icon_scroll-text_line_both_24",
    "drawer_filter-panel_modern_web_auto",
    "select_multi-filter_modern_web_auto",
    "progress_quota-usage_modern_web_auto",
    "badge_status-dots_modern_web_auto",
    "icon_arrow-right_fill_both_24",
    "icon_menu_fill_both_24",
    "icon_workflow_fill_both_24",
    "icon_sliders-horizontal_fill_both_24",
    "icon_scroll-text_fill_both_24",
    "icon_handshake_line_both_24",
    "icon_handshake_fill_both_24",
    "icon_columns-3_line_both_24",
    "icon_columns-3_fill_both_24",
    "icon_list-filter_line_both_24",
    "icon_list-filter_fill_both_24",
    "icon_table-2_line_both_24",
    "icon_table-2_fill_both_24",
    "icon_user-plus_line_both_24",
    "icon_user-plus_fill_both_24",
    "icon_link_line_both_24",
    "icon_link_fill_both_24",
    "icon_braces_line_both_24",
    "icon_braces_fill_both_24",
    "icon_archive_line_both_24",
    "icon_archive_fill_both_24",
    "table_audit-log_modern_web_auto",
    "table_role-permissions_modern_web_auto",
    "skeleton_admin-table_modern_web_auto",
    "card_integrations-grid_modern_web_auto",
    "footer_saas-compact_modern_app_390xauto",
    "illustration_integrations-ecosystem_line_web_480x360",
    "illustration_system-monitoring_line_web_480x360",
    "illustration_admin-onboarding_line_web_480x360"
]

def build(which):
    global page, STYLES
    page = which
    STYLES = {}
    app = which == "app"
    width = 390 if app else 1440
    parts = []
    onboarding = band("workflow", "管理员引导", "让工作空间在几步内开始运转",
        "邀请团队成员、分配访问角色并连接日常工具。所有配置变更都会记录在审计日志中，方便团队协作与追溯。",
        [("user-plus","邀请成员并设置合适的访问角色"),("link","连接协作、代码与数据服务"),("workflow","通过工作流自动同步团队信息")],
        "admin-onboarding")
    parts.append(f"""<div class="page-head" id="overview"><div><h1>工作空间管理后台</h1><p>统一管理集成服务、资源配额、审计记录与团队权限。</p></div>
<div class="actions"><a class="btn" href="#filters">{icon('sliders-horizontal','line',16)}筛选数据</a><a class="btn primary" href="#permissions">{icon('user-plus','line',16)}管理团队</a></div></div>""")
    parts.append(sec("onboarding",
        C("card_stats-row_modern_web_auto") + onboarding))
    parts.append(sec("analytics", head("columns-3","运营概览","核心经营指标与近七日访问趋势。","fill") +
        C("card_kpi-sparkline_modern_web_auto") +
        '<div class="charts">' + C("chart_line_modern_web_auto") + C("chart_donut_modern_web_auto") + "</div>"))
    parts.append(sec("monitoring", head("table-2","服务监控与资源配额","查看服务运行状态，提前处理接近上限的资源。") +
        '<div class="monitor"><div class="stack">' + C("badge") + C("quota") + "</div>" +
        '<div class="stack"><div class="band" style="display:block;padding:16px"><div class="eyebrow">' + icon("workflow","line",15) +
        '实时监控</div><h2 style="font-size:22px">集中掌握系统运行状况</h2><p style="color:var(--ui-text-2)">汇总服务状态、资源用量与同步任务，在异常影响团队之前采取行动。</p><div class="monitor-art" style="margin-top:8px">' +
        illus("system-monitoring") + "</div></div></div></div>" +
        C("alert_system-maintenance_modern_web_auto")))
    # Register monitor image? illus already registers it.
    parts.append(sec("filters", head("sliders-horizontal","组合筛选","按运行状态、部署环境、时间范围及责任团队缩小数据范围。") +
        '<div class="filter-layout">' + C("drawer") + C("select") + "</div>"))
    parts.append(sec("audit", head("scroll-text","审计与安全追踪","追踪登录、配置变更与敏感数据操作。","fill") + C("audit")))
    parts.append(sec("permissions", head("user-plus","团队角色与权限","依据最小权限原则管理不同成员的操作范围。","fill") + C("roles")))
    parts.append(sec("integrations", head("handshake","集成生态","连接团队已有的协作工具与业务系统。","fill") +
        band("link","统一连接","把分散的工具汇入同一个工作空间",
            "通过标准 API 与 Webhook 同步组织架构、代码变更和业务事件。每个连接的状态清晰可见，异常时可以快速检查配置。",
            [("braces","使用 API 与自定义 Webhook 扩展业务流程"),("link","集中查看连接状态与最近同步时间"),("archive","按需归档不再使用的历史数据")],
            "integrations-ecosystem", reverse=True) +
        C("integrations")))
    parts.append(sec("loading", head("list-filter","成员列表同步","成员数据加载期间，以骨架屏保持页面布局稳定。") + C("skeleton")))

    cells = "".join(
        f'<div class="icon-cell"><div class="icon-pair">{icon(n,"line",22)}<span class="fill">{icon(n,"fill",22)}</span></div><b>{zh}</b><code>{n}</code></div>'
        for n, zh in ICONS)
    parts.append(sec("dark-mode", head("menu","夜间管理与后台图标","暗色模式下的服务状态与配额监控，以及 13 组线性 / 面性管理图标。") +
        '<div class="grid2">' + C("badge",True) + C("quota",True) + "</div>" +
        f'<div class="icon-grid">{cells}</div>', "dark dark-sec"))
    parts.append(f"""<footer class="web-footer"><div class="footer-intro"><h3>继续管理你的工作空间</h3>
<p>从任一管理模块开始，或查看归档数据与开发者文档。Flowly 将团队协作、系统集成和安全审计集中在一处。</p>
<div class="footer-links">
<a href="#audit">{icon('archive','line',17)}审计与归档</a><a href="#integrations">{icon('braces','line',17)}API 与集成</a>
<a href="#permissions">{icon('user-plus','line',17)}团队权限</a><a href="#overview">{icon('arrow-right','line',17)}返回总览</a>
</div></div>{C('footer')}</footer>
<div class="note"><span>UI 素材库 · 2027-01-01 r3 · {'App 390' if app else 'Web 1440'} · 页面数据均为示例</span><span>本期：Web 后台　|　下期：App 首页</span></div>""")

    content = '<div class="content">' + "\n".join(parts) + "</div>"
    if not app:
        sidebar = f"""<aside class="sidebar"><div class="side-inner">
{C('nav_sidebar-accordion_modern_web_240x900')}
<div class="side-extra"><div class="side-cap">快捷入口</div>
<a class="side-link" href="#filters">{icon('list-filter','line',18)}组合筛选</a>
<a class="side-link" href="#loading">{icon('table-2','line',18)}数据同步</a>
<a class="side-link" href="#audit">{icon('archive','line',18)}归档记录</a>
<a class="side-link" href="#integrations">{icon('braces','line',18)}开发者接口</a>
<a class="side-link" href="#dark-mode">{icon('menu','line',18)}夜间管理</a></div>
<div class="side-quota">{icon('link','fill',20)}<strong>集成连接状态</strong><p>已连接 3 / 6 项服务<br>1 项服务需要检查配置</p></div>
</div></aside>"""
        body = f"""<div class="shell">{sidebar}<div class="main"><header class="topbar">
<div class="crumbs">{C('nav_breadcrumbs-base_modern_web_auto')}</div>
<div class="top-right"><span class="env"><span class="dot"></span>生产环境</span><span>2027-01-01 · UTC+8</span></div>
</header><main>{content}</main></div></div>"""
    else:
        body = f"""<header class="app-top">{C('nav_status-bar_modern_app_390x32')}{C('nav_top-app-bar-small_modern_app_360x64')}</header>
<nav class="app-tabs"><a class="active" href="#overview">{icon('columns-3','line',14)}总览</a><a href="#filters">{icon('list-filter','line',14)}筛选</a><a href="#audit">{icon('scroll-text','line',14)}审计</a><a href="#integrations">{icon('link','line',14)}集成</a></nav>
<main>{content}</main><div class="mobile-bottom">{C('nav_bottom-nav-4_modern_app_360x80')}</div>"""

    new = NEW_ASSETS
    missing = [n for n in new if n not in used[page]]
    assert not missing, (page, missing)
    templates = "".join(v for k,v in STYLES.items() if k.startswith("style-"))
    name = f"admin_{which}_{width}"
    doc = (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width={width},initial-scale=1">'
           f'<title>Flowly · Web 后台（{width}）· 2027-01-01 r3</title><link rel="stylesheet" href="../../00-tokens/tokens.css">'
           f'<style>{CSS}</style></head><body class="{which}">{templates}{body}{SCRIPT}</body></html>')
    (OUT / f"{name}.html").write_text(doc, encoding="utf-8")
    print(f"Built {name}.html ({len(doc)} bytes), unique assets: {len(used[page])}")

if __name__ == "__main__":
    build("web")
    build("app")
    (OUT / ".used.json").write_text(json.dumps(used, ensure_ascii=False, indent=2), encoding="utf-8")
