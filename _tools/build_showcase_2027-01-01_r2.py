#!/usr/bin/env python3
"""2027-01-01 r2 Web 落地页（第十六期）：DesignKit Cloud 一体化 SaaS 协作与交付平台。"""
import json, re, sys
from pathlib import Path
from bs4 import BeautifulSoup

L = Path(__file__).resolve().parent.parent
OUT = L / "05-showcase/2027-01-01_r2"
OUT.mkdir(parents=True, exist_ok=True)
A = {a["name"]: a for a in json.loads((L / "index.json").read_text())["assets"]}
used = {"web": [], "app": []}
page = "web"
STYLE_IDS = {}

ICONS = [
    ("gauge", "性能监控"), ("blocks", "模块化集成"), ("monitor-smartphone", "多端同步"),
    ("git-pull-request", "版本协作"), ("milestone", "版本里程碑"), ("funnel", "转化分析"),
    ("feather", "轻量接入"), ("puzzle", "插件扩展"), ("cast", "多屏展示"),
    ("git-commit", "变更追踪"), ("messages-square", "团队沟通"), ("badge-check", "合规认证"),
    ("message-square-quote", "客户反馈"),
]

def use(n):
    assert n in A, n
    if n not in used[page]:
        used[page].append(n)
    return A[n]

def restore(s):
    for attr in ["viewBox", "preserveAspectRatio", "clipPath", "clip-path", "gradientUnits", "gradientTransform", "linearGradient", "radialGradient"]:
        s = s.replace(attr.lower() + "=", attr + "=")
    return s

def icon(name, style="line", size=20):
    n = f"icon_{name}_{style}_both_24"
    s = (L / use(n)["file"]).read_text().strip()
    end = s.index(">")
    head = re.sub(r' (?:width|height)="[^"]*"', "", s[:end])
    return head + f' width="{size}" height="{size}" class="ic" data-asset="{n}">' + s[end + 1:]

def illus(name):
    s = (L / use(name)["file"]).read_text().strip()
    end = s.index(">")
    head = re.sub(r' (?:width|height)="[^"]*"', "", s[:end])
    return head + f' class="illus" data-asset="{name}">' + s[end + 1:]

MOBILE = """
[data-root]{padding:16px!important}
.ui-item.alert[data-root]{padding:12px!important}
.lh-nav[data-root]{padding:12px!important;flex-wrap:wrap;gap:10px}
.lh-links{order:3;width:100%;justify-content:space-between;border-top:1px solid var(--ui-border);padding-top:8px;gap:0}
.lh-link{padding:5px 8px;font-size:13px;white-space:nowrap}
.lh-ver{display:none}
.lh-ghost{display:none}
.lh-pri{height:32px;padding:0 10px;white-space:nowrap}
.lc-field{min-width:0;flex:1 1 100%;width:100%}
.lc-form{gap:8px}
.lc-btn{width:100%}
.fh-grid,.rm-grid{grid-template-columns:minmax(0,1fr)!important}
.ui-item [data-root]{max-width:100%}
.tabs{gap:2px;padding:3px}
.tab{padding:6px 4px;font-size:12px;white-space:normal}
.pe-meta{flex-wrap:wrap;gap:8px}
.pe-price-box{text-align:left}
.pe-cta{width:100%;justify-content:center}
.pe-ticks{font-size:10px}
.pricing-head{align-items:stretch}
.billing-wrap{width:100%}
.tiers{gap:12px}
.tier{padding:16px}
.tier.featured{padding:15px}
.faq-toolbar{gap:12px}
.announcement{display:flex;flex-wrap:wrap}
.announcement .close{margin-left:auto}
.question{font-size:14px;padding:12px}
blockquote p{font-size:17px;line-height:28px}
[data-component="Logo Cloud"]{padding:4px 0!important;gap:14px!important}
[data-component="Logo Cloud"]>div{gap:12px 24px!important}
[data-component="Logo Cloud"] span{font-size:16px!important}
.ui-saas-columns .top{grid-template-columns:1fr!important;gap:24px}
.ui-saas-columns .links{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:16px}
.ui-saas-columns .bottom{flex-wrap:nowrap;flex-direction:column;align-items:flex-start}
.ui-saas-columns .field{max-width:100%}

.ui-item .billing-wrap{flex-direction:row;align-items:center;justify-content:space-between;gap:8px}
.billing-wrap .tabs{flex:1;min-width:140px}
.ui-item .announcement{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px;align-items:center}
.ui-item .announcement>.badge{grid-column:1;grid-row:1;justify-self:start}
.ui-item .announcement>.close{grid-column:2;grid-row:1;width:32px;min-height:32px;margin:0}
.ui-item .announcement-text{grid-column:1 / -1;grid-row:2}
.ui-item .announcement>.btn:not(.close){grid-column:1 / -1;grid-row:3;width:100%}

.cmp-table{display:block;width:100%}
.cmp-table thead{display:none}
.cmp-table tbody{display:grid;gap:12px}
.cmp-table tr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);overflow:hidden}
.cmp-table tbody tr td{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:4px;padding:10px 6px;border:0;font-size:12px;line-height:18px;text-align:center;overflow-wrap:normal;word-break:normal}
.cmp-table tbody tr td:first-child{grid-column:1 / -1;align-items:flex-start;text-align:left;background:var(--ui-surface);border-bottom:1px solid var(--ui-border);font-size:13px}
.cmp-table td[data-label]::before{content:attr(data-label);font-size:11px;font-weight:500;color:var(--ui-text-3)}
.cmp-table td svg{margin:2px auto 0}

"""

BASE = """
*,*::before,*::after{box-sizing:border-box}
:host{display:block;min-width:0;width:100%;font-family:var(--ui-font);color:var(--ui-text);font-size:var(--kit-text-sm);line-height:1.5}
.inner{min-width:0;width:100%;color:var(--ui-text)}
[data-root]{width:100%!important;max-width:100%!important;margin:0!important}
*,*::before,*::after{transition:none!important;animation:none!important}
"""

def comp(n, dark=False):
    use(n)
    soup = BeautifulSoup((L / A[n]["file"]).read_text(), "html.parser")
    css = "\n".join(t.get_text() for t in soup.select("style"))
    theme = soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
    if theme is not None:
        root = theme.select_one(".block").find_all(recursive=False)[-1]
    elif n == "card_logo-cloud_modern_web_auto":
        root = soup.select_one('[data-component="Logo Cloud"]')
    else:
        root = next(c for c in soup.body.find_all(recursive=False) if c.name not in ["style", "script"])
    if page == "app" and n == "table_feature-comparison_modern_web_auto":
        heads = [th.contents[0].strip() for th in root.select("thead th")]
        for tr in root.select("tbody tr"):
            for i, td in enumerate(tr.find_all("td", recursive=False)):
                if i:
                    td["data-label"] = heads[i]
    root["data-root"] = ""
    if n not in STYLE_IDS:
        sid = f"style-{len(STYLE_IDS)}"
        STYLE_IDS[n] = sid
        STYLE_IDS[sid] = f'<template id="{sid}"><style>{css}{BASE}{MOBILE if page == "app" else ""}</style></template>'
    sid = STYLE_IDS[n]
    return (
        f'<div class="embed" data-asset="{n}" data-css="{sid}">'
        f'<template shadowrootmode="open"><div class="inner {"dark" if dark else ""}">{restore(str(root))}</div></template></div>'
    )

CSS = """
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--ui-bg);color:var(--ui-text);font-family:var(--ui-font);line-height:1.5;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
h1,h2,h3,h4,p{margin:0}
svg.ic{display:block;flex:none}
.embed{min-width:0}
.wrap{max-width:1280px;margin:0 auto;padding:0 32px}
.top{padding:16px 0;border-bottom:1px solid var(--ui-border);background:var(--ui-bg)}
.top .wrap{display:grid;gap:12px}
.sec{padding:64px 0}
.surface{background:var(--ui-surface);border-top:1px solid var(--ui-border);border-bottom:1px solid var(--ui-border)}
.dark-sec{background:var(--ui-bg);color:var(--ui-text)}
.sec-head{max-width:760px;margin-bottom:32px}
.center{margin-left:auto;margin-right:auto;text-align:center}
.eyebrow{display:inline-flex;align-items:center;gap:6px;padding:4px 12px;border-radius:var(--ui-radius-full);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);font-size:12px;font-weight:600;margin-bottom:12px}
h1{font-size:52px;line-height:1.16;letter-spacing:-.03em;margin-bottom:20px}
h1 span{display:block;color:var(--ui-primary)}
h2{text-wrap:balance;font-size:32px;line-height:1.28;letter-spacing:-.02em;margin-bottom:10px}
h3{font-size:20px;line-height:1.4}
.sec-head>p{font-size:16px;color:var(--ui-text-2)}
.hero{padding:56px 0 48px}
.hero-grid{display:grid;grid-template-columns:1fr 1.12fr;gap:48px;align-items:center}
.lead{font-size:17px;line-height:1.75;color:var(--ui-text-2);margin-bottom:28px}
.actions{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:10px 22px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-sm);font-size:15px;font-weight:600;background:var(--ui-bg);color:var(--ui-text)}
.btn.primary{background:var(--ui-primary);border-color:var(--ui-primary);color:var(--ui-on-primary)}
.proof{display:flex;flex-wrap:wrap;gap:12px 24px;margin-top:28px;padding-top:20px;border-top:1px solid var(--ui-border);font-size:13px;color:var(--ui-text-2)}
.proof span{display:inline-flex;align-items:center;gap:6px}
.proof .ic{color:var(--ui-primary)}
.hero-art{background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:20px}
.illus{display:block;width:100%;height:auto;color:var(--ui-text-2)}
.dark .illus{color:var(--ui-text)}
.art-foot{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--ui-border);padding-top:16px;margin-top:8px;gap:8px}
.art-foot div{display:flex;align-items:center;justify-content:center;gap:8px;font-size:13px;color:var(--ui-text-2);font-weight:500}
.art-foot .ic{color:var(--ui-primary)}
.hero-lead{margin-top:40px}
.logos{padding:8px 0;border-bottom:1px solid var(--ui-border)}
.split{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.split .sec-head{margin-bottom:24px}
.art-panel{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:24px}
.dark .art-panel{background:var(--ui-surface)}
.points{display:grid;gap:16px;margin:0}
.point{display:flex;gap:14px;align-items:flex-start}
.point-icon{width:40px;height:40px;display:flex;align-items:center;justify-content:center;flex:none;background:var(--ui-primary-soft);color:var(--kit-secondary-fg);border-radius:var(--ui-radius-sm)}
.point h3{font-size:16px;margin-bottom:2px}
.point p{font-size:14px;color:var(--ui-text-2)}
.mt{margin-top:32px}
.stack{display:grid;gap:24px}
.estimator{display:grid;grid-template-columns:.72fr 1.28fr;gap:40px;align-items:center;margin-bottom:40px}
.estimator .sec-head{margin:0}
.icon-grid{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.icon-cell{flex:0 0 calc((100% - 72px)/7);min-width:0;display:flex;flex-direction:column;align-items:center;gap:10px;padding:16px 8px;background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);text-align:center}
.icon-pair{display:flex;align-items:center;gap:12px;color:var(--ui-text)}
.icon-pair .fill,.fill .ic{color:var(--ui-primary)}
.icon-cell b{font-size:13px;font-weight:500}
.icon-cell code{font:11px/1.4 var(--ui-font-mono);color:var(--ui-text-3);overflow-wrap:anywhere;max-width:100%}
.security{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center;margin-bottom:32px}
.security .sec-head{margin-bottom:28px}
.narrow{max-width:1000px;margin:0 auto}
.closing{padding:56px 0;background:var(--ui-bg);color:var(--ui-text)}
.closing .sec-head{margin-bottom:28px}
.footer{padding:40px 0 24px;background:var(--ui-surface);border-top:1px solid var(--ui-border)}
.footer-note{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:32px;padding-top:20px;border-top:1px solid var(--ui-border);font-size:12px;color:var(--ui-text-3)}
.app{width:390px;margin:0 auto}
.app .wrap{padding:0 16px}
.app .top{padding:12px 0}
.app .sec{padding:36px 0}
.app .sec-head{margin-bottom:20px}
.app h1{font-size:32px;letter-spacing:-.02em;margin-bottom:14px}
.app h2{font-size:24px;margin-bottom:8px}
.app .sec-head>p{font-size:14px}
.app .hero{padding:32px 0 28px}
.app .hero-grid,.app .split,.app .estimator,.app .security{grid-template-columns:minmax(0,1fr);gap:24px}
.app .lead{font-size:14px;margin-bottom:20px}
.app .actions{flex-direction:column;align-items:stretch}
.app .proof{gap:8px 16px;margin-top:20px;font-size:12px}
.app .hero-art{padding:12px}
.app .hero-lead{margin-top:20px}
.app .logos{padding:20px 0}
.app .art-panel{padding:12px}
.app .mt{margin-top:20px}
.app .stack{gap:16px}
.app .estimator{margin-bottom:20px}
.app .icon-grid{gap:8px}
.app .icon-cell{flex:0 0 calc((100% - 16px)/3);padding:12px 4px;gap:6px}
.app .icon-pair{gap:6px}
.app .icon-cell b{font-size:12px}
.app .icon-cell code{font-size:9px;letter-spacing:-.2px;overflow-wrap:normal;word-break:normal}
.app .security{margin-bottom:20px}
.app .closing{padding:36px 0}
.app .footer{padding:28px 0 24px}
.app .footer-note{margin-top:24px}
"""

SCRIPT = """<script>
document.querySelectorAll('.embed[data-css]').forEach(h=>{
 const t=document.getElementById(h.dataset.css);
 if(t&&h.shadowRoot)h.shadowRoot.prepend(t.content.cloneNode(true));
});
const targets={'产品能力':'features','方案定价':'pricing','更新路线':'roadmap','开发文档':'integrations'};
document.querySelectorAll('.embed').forEach(h=>{
 if(!h.shadowRoot)return;
 h.shadowRoot.querySelectorAll('.lh-link').forEach(b=>b.addEventListener('click',()=>{
   const id=targets[b.textContent.trim()];if(id)location.hash=id;
 }));
 h.shadowRoot.querySelectorAll('.lh-pri').forEach(b=>b.addEventListener('click',()=>location.hash='start'));
});
</script>"""

def head(ic, label, title, desc, center=False):
    return f'<div class="sec-head {"center" if center else ""}"><span class="eyebrow">{icon(ic,"line",14)}{label}</span><h2>{title}</h2><p>{desc}</p></div>'

def point(ic, title, desc):
    return f'<div class="point"><span class="point-icon">{icon(ic,"line",20)}</span><div><h3>{title}</h3><p>{desc}</p></div></div>'

def section(id, body, cls=""):
    return f'<section class="sec {cls}" id="{id}"><div class="wrap">{body}</div></section>'

def build(which):
    global page, STYLE_IDS
    page = which
    STYLE_IDS = {}
    app = which == "app"
    width = 390 if app else 1440
    label = "App 390" if app else "Web 1440"
    C = lambda n, dark=False: comp(n + "_modern_web_auto", dark)

    parts = []
    parts.append(f'<header class="top"><div class="wrap">{C("alert_announcement-bar")}{C("nav_landing-header")}</div></header>')
    parts.append(f"""<section class="hero"><div class="wrap">
<div class="hero-grid"><div>
<span class="eyebrow">{icon("blocks","line",14)}DesignKit Cloud · 一体化 SaaS 协作平台</span>
<h1>把团队的工作，<span>连接成一条增长曲线</span></h1>
<p class="lead">从协作、集成到数据分析，在同一个云端工作台内完成产品交付。统一的体验覆盖桌面与移动端，让每个团队都能更快上手、持续迭代。</p>
<div class="actions"><a class="btn primary" href="#start">免费开始使用{icon("feather","line",18)}</a><a class="btn" href="#compare">查看方案对比{icon("blocks","line",18)}</a></div>
<div class="proof"><span>{icon("badge-check","fill",16)}无需绑定信用卡</span><span>{icon("monitor-smartphone","line",16)}Web 与移动端同步</span></div>
</div>
<div class="hero-art">{illus("illustration_hero-saas-platform_line_web_640x400")}
<div class="art-foot"><div>{icon("gauge","line",18)}实时性能监控</div><div>{icon("git-commit","line",18)}全程变更追踪</div><div>{icon("cast","line",18)}多屏实时展示</div></div>
</div></div>
<div class="hero-lead" id="start">{C("input_lead-capture-bar")}</div>
</div></section>""")
    parts.append(f'<div class="logos"><div class="wrap">{comp("card_logo-cloud_modern_web_auto")}</div></div>')
    parts.append(section("features",
        head("blocks","核心产品能力","一个平台，覆盖团队交付全流程","以高性能、模块化和多端一致性为基础，按需组合工作流。",True)
        + C("card_feature-highlights"), "surface"))
    parts.append(section("compare", f"""<div class="split">
<div class="art-panel">{illus("illustration_feature-comparison_line_web_480x360")}</div>
<div>{head("puzzle","整合与扩展","告别分散工具，让协作更轻量","集中管理项目、数据和沟通，减少多系统切换。").replace('class="sec-head "','class="sec-head split-head"')}
<div class="points">
{point("feather","快速接入","通过标准 API 与统一设计规范连接现有系统，缩短上线准备时间。")}
{point("puzzle","按需扩展","使用插件与集成能力连接团队正在使用的业务工具。")}
{point("messages-square","围绕工作沟通","让讨论与决策留在对应的项目上下文中，方便追溯与交接。")}
</div></div></div>
<div class="mt">{comp("table_feature-comparison_modern_web_auto")}</div>"""))

    cells = "".join(
        f'<div class="icon-cell"><div class="icon-pair">{icon(n,"line",24 if app else 28)}<span class="fill">{icon(n,"fill",24 if app else 28)}</span></div><b>{zh}</b><code>{n}</code></div>'
        for n,zh in ICONS
    )
    parts.append(section("integrations",
        head("puzzle","统一的能力语言","每个环节，都有一致的视觉表达","13 组核心能力图标，提供线性与面性风格，适配亮暗界面。",True)
        + f'<div class="icon-grid">{cells}</div>', "dark-sec dark"))
    parts.append(section("pricing", f"""<div class="estimator">
{head("funnel","灵活定价","透明定价，适应不同团队","先估算团队席位与月度费用，再选择适合的订阅方案。支持月付与年付，随时调整。")}
{C("slider_pricing-estimator")}
</div>{C("card_pricing-tiers")}"""))
    parts.append(section("roadmap",
        head("milestone","产品路线图","持续迭代，和用户一起塑造产品","公开每一个版本的进展，从已发布功能到下一步计划，团队可以随时了解更新。")
        + C("timeline_product-roadmap"), "surface"))
    parts.append(section("security", f"""<div class="security">
<div>{head("badge-check","安全与合规","从第一次接入开始，保护团队数据","内置访问控制、审计记录与合规能力，让企业团队放心地在云端协作。")}
<div class="points">
{point("badge-check","统一身份与权限","结合单点登录与细粒度角色权限，控制敏感数据的访问范围。")}
{point("git-pull-request","可追溯的协作流程","保留关键变更与审核记录，明确每一次操作的责任与结果。")}
</div></div>
<div class="art-panel">{illus("illustration_security-compliance_line_both_480x360")}</div>
</div>""", "dark-sec dark"))
    parts.append(section("customers",
        head("message-square-quote","客户之声","用客户成果，见证产品价值","了解统一工作台如何改善团队协作与业务表现。",True)
        + C("card_testimonial-metrics",True), "dark-sec dark"))
    parts.append(section("faq",
        head("messages-square","常见问题","开始之前，你可能还想了解","按主题查找产品接入、计费与安全合规相关问题。",True)
        + f'<div class="narrow">{C("accordion_faq-categorized")}</div>', "surface"))
    parts.append(section("contact",
        head("funnel","立即开始","立即体验 DesignKit Cloud","留下工作邮箱，获取产品演示与版本更新通知。",True)
        + f'<div class="narrow">{C("input_lead-capture-bar",True)}</div>', "dark-sec dark"))
    parts.append(f'<footer class="footer"><div class="wrap">{comp("footer_saas-columns_modern_web_auto")}<div class="footer-note"><span>UI 素材库 · 2027-01-01 r2 · {label} · 页面品牌、数据与价格均为示例</span><span>本期：Web 落地页　|　下期：Web 后台</span></div></div></footer>')

    body = "\n".join(parts)
    missing = [f"icon_{n}_{s}_both_24" for n,_ in ICONS for s in ["line","fill"] if f"icon_{n}_{s}_both_24" not in used[page]]
    assert not missing, missing
    templates = "".join(v for k,v in STYLE_IDS.items() if k.startswith("style-"))
    name = f"landing_{which}_{width}"
    doc = (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width={width},initial-scale=1">'
           f'<title>DesignKit Cloud · Web 落地页（{label}）· 2027-01-01 r2</title>'
           f'<link rel="stylesheet" href="../../00-tokens/tokens.css">'
           f'<style>{CSS}.split-head,.security .sec-head{{margin-bottom:24px}}</style></head>'
           f'<body class="{"app" if app else "web"}">{templates}<main>{body}</main>{SCRIPT}</body></html>')
    (OUT / f"{name}.html").write_text(doc)
    print(f"Built {name}.html ({len(doc)} bytes), unique assets: {len(used[which])}")

if __name__ == "__main__":
    build("web")
    build("app")
    (OUT / ".used.json").write_text(json.dumps(used, ensure_ascii=False, indent=2))
