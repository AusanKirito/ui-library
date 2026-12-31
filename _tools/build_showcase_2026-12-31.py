#!/usr/bin/env python3
"""2026-12-31 Web 落地页展示页（第十一期）：迅达云商 SwiftCommerce（电商极速结算与同城即时履约 SaaS 平台）。"""
import json, re
from pathlib import Path
from bs4 import BeautifulSoup

L = Path("/workspace/ui-library")
OUT = L / "05-showcase/2026-12-31"
OUT.mkdir(parents=True, exist_ok=True)
A = {a["name"]: a for a in json.loads((L / "index.json").read_text())["assets"]}

used = {"web": [], "app": []}
page = "web"

def use(n):
    assert n in A, f"Missing asset: {n}"
    if n not in used[page]:
        used[page].append(n)
    return A[n]

def restore(s):
    for a in ["viewBox", "preserveAspectRatio", "clipPath", "gradientUnits", "gradientTransform", "linearGradient", "radialGradient"]:
        s = s.replace(a.lower() + "=", a + "=")
    s = re.sub(r"var\((--[a-zA-Z0-9-]+),\s*#[0-9a-fA-F]{3,8}\s*\)", lambda m: f"var({m.group(1)})", s)
    return s

def icon(name, style="line", size=20):
    n = f"icon_{name}_{style}_both_24"
    s = (L / use(n)["file"]).read_text().strip()
    end = s.index(">")
    head = re.sub(r' (?:width|height)="[^"]*"', "", s[:end])
    return head + f' width="{size}" height="{size}" class="ic" data-asset="{n}">' + s[end + 1:]

def illus(name, cls="illus-svg"):
    s = (L / use(name)["file"]).read_text().strip()
    end = s.index(">")
    head = re.sub(r' (?:width|height)="[^"]*"', "", s[:end])
    return head + f' class="{cls}" data-asset="{name}">' + s[end + 1:]

STYLE_IDS = {}
CACHE = {}

def get_soup(n):
    if n not in CACHE:
        CACHE[n] = (L / A[n]["file"]).read_text()
    return BeautifulSoup(CACHE[n], "html.parser")

ALIAS = """
*,*::before,*::after{box-sizing:border-box}
:host{display:block;min-width:0;width:100%;font-family:var(--ui-font);color:var(--ui-text);font-size:var(--kit-text-sm);line-height:1.5}
.inner{min-width:0;width:100%;color:var(--ui-text);
--kit-primary:var(--ui-primary);--kit-primary-fg:var(--ui-on-primary);
--kit-secondary:var(--ui-primary-soft);--kit-bg:var(--ui-bg);--kit-surface:var(--ui-surface);
--kit-border:var(--ui-border);--kit-text:var(--ui-text);--kit-text-2:var(--ui-text-2);--kit-text-3:var(--ui-text-3);}
.inner.dark{--kit-surface-2:var(--ui-border);}
.inner:not(.dark){--kit-surface-2:var(--ui-press-bg);}
[data-root]{width:100%!important;max-width:100%!important;margin:0!important}
*,*::before,*::after{transition:none!important;animation:none!important}
"""

def wrap(n, content, css, dark, extra=""):
    use(n)
    if n not in STYLE_IDS:
        sid = f"style-{len(STYLE_IDS)}"
        STYLE_IDS[n] = (sid, f'<template id="{sid}"><style>{restore(css)}{ALIAS}</style></template>')
    sid = STYLE_IDS[n][0]
    d = "dark" if dark else ""
    return (
        f'<div class="embed" data-asset="{n}" data-css="{sid}">'
        f'<template shadowrootmode="open"><div class="inner {d}">{restore(str(content))}</div>'
        + (f"<style>{extra}</style>" if extra else "")
        + "</template></div>"
    )

def comp(n, dark=False, state="default", extra=""):
    soup = get_soup(n)
    css = "\n".join(t.get_text() for t in soup.select("style"))
    if soup.select_one(".ui-item"):
        root = soup.select_one(".ui-item")
        root["data-state"] = state
    else:
        theme = soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
        root = theme.select_one(f'[data-state="{state}"]') if theme else None
        if root is None and theme is not None:
            blk = theme.select_one(".block")
            if blk is not None:
                kids = [c for c in blk.find_all(recursive=False) if "cap" not in (c.get("class") or [])]
                if kids:
                    root = kids[0]
    assert root is not None, f"Could not extract root from {n} (dark={dark}, state={state})"
    root["data-root"] = ""
    return wrap(n, root, css, dark, extra)

# Extra responsive CSS for App 390 inside Shadow DOM embeds so wide web components stack cleanly on 390px
APP_STACK_CSS = """
.ui-item{padding:16px!important}
.hms,.trb,.bat{flex-direction:column!important;align-items:stretch!important;border-radius:var(--ui-radius-lg)!important;gap:12px!important}
.hms-metrics,.tb-badges,.bat-actions,.cta-grid,.demo-grid,.checkout-grid{grid-template-columns:1fr!important;flex-direction:column!important}
.hms-metrics{display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important}
.tb-actions,.bat-left,.bat-right{flex-wrap:wrap!important}
.cmp-table-wrap{overflow-x:auto!important}
table{font-size:12px!important}
th,td{padding:8px 6px!important}
"""

FEATURES = [
    ("zap", "毫秒级极速结算", "单页双栏结算架构与智能地址预填，将移动端下单转化率平均提升 28%。"),
    ("cloud", "多云高可用集群", "全国 32 个边缘接入节点自动容灾，大促峰值 10 万 TPS 稳定承载零抖动。"),
    ("code", "开箱即用 SDK 与 API", "提供 TypeScript / React / Vue / 小程序统一接入组件，30 分钟完成上线。"),
    ("cpu", "同城运力智能调度", "结合实时路况与骑手热力图动态派单，核心商圈平均 26 分钟极速送达。"),
    ("bar-chart-2", "全链路营收分析", "实时监控支付成功率、客单价、优惠券核销与履约时效，异常波动秒级预警。"),
    ("smartphone", "全端一致设计系统", "Web、iOS、Android 与小程序共享同一套 00-tokens 亮暗令牌，零维护割裂。"),
]

ICON_STRIP = [
    ("rocket", "极速上线"), ("sparkles", "智能推荐"), ("globe", "全球支付"),
    ("terminal", "命令行工具"), ("layers", "模块化架构"), ("pie-chart", "转化漏斗"),
    ("laptop", "商家工作台"), ("smartphone", "买家移动端"),
]

CSS = """
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--ui-bg);color:var(--ui-text);font-family:var(--ui-font);line-height:1.5;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
h1,h2,h3,h4,p{margin:0}
svg.ic{display:block;flex:none}
.illus-svg{display:block;width:100%;height:auto;color:var(--ui-text-2)}
.dark .illus-svg{color:var(--ui-text)}

/* Header */
.topbar{border-bottom:1px solid var(--ui-border);background:var(--ui-bg)}
.topbar-in{max-width:1280px;margin:0 auto;height:68px;padding:0 32px;display:flex;align-items:center;justify-content:space-between;gap:24px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:17px;color:var(--ui-text)}
.brand-mark{width:34px;height:34px;border-radius:var(--ui-radius-sm);background:var(--ui-primary);color:var(--ui-on-primary);display:flex;align-items:center;justify-content:center}
.brand small{display:block;font-size:11px;font-weight:500;color:var(--ui-text-3);line-height:1.2}
.nav-links{display:flex;align-items:center;gap:8px}
.nav-links a{padding:8px 14px;border-radius:var(--ui-radius-sm);font-size:14px;font-weight:500;color:var(--ui-text-2)}
.nav-links a.active{color:var(--ui-primary);background:var(--ui-primary-soft)}
.nav-cta{display:flex;align-items:center;gap:10px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:40px;padding:0 18px;border-radius:var(--ui-radius-sm);font-size:14px;font-weight:600;border:1px solid transparent;cursor:pointer}
.btn-lg{height:46px;padding:0 22px;font-size:15px}
.btn-primary{background:var(--ui-primary);color:var(--ui-on-primary)}
.btn-outline{background:var(--ui-bg);color:var(--ui-text);border-color:var(--ui-border)}
.btn-soft{background:var(--ui-primary-soft);color:var(--ui-primary)}

/* Containers & Sections */
.wrap{max-width:1280px;margin:0 auto;padding:0 32px}
.sec{padding:64px 0}
.sec-surface{background:var(--ui-surface);border-top:1px solid var(--ui-border);border-bottom:1px solid var(--ui-border)}
.sec-dark{background:var(--ui-bg);color:var(--ui-text);border-top:1px solid var(--ui-border);border-bottom:1px solid var(--ui-border)}
.sec-head{max-width:720px;margin-bottom:32px}
.sec-head.center{margin:0 auto 36px;text-align:center}
.eyebrow{display:inline-flex;align-items:center;gap:6px;padding:4px 12px;border-radius:var(--ui-radius-full);background:var(--ui-primary-soft);color:var(--ui-primary);font-size:12px;font-weight:600;margin-bottom:12px}
.sec-head h2{font-size:32px;line-height:1.25;letter-spacing:-0.02em;margin-bottom:10px}
.sec-head p{font-size:15px;color:var(--ui-text-2)}

/* Hero */
.hero-sec{padding:36px 0 60px}
.hero-strip{margin-bottom:36px}
.hero-grid{display:grid;grid-template-columns:1.05fr 1.15fr;gap:48px;align-items:center}
.hero-copy h1{font-size:46px;line-height:1.15;letter-spacing:-0.025em;margin-bottom:16px;color:var(--ui-text)}
.hero-copy h1 span{color:var(--ui-primary)}
.hero-copy .lead{font-size:17px;line-height:1.65;color:var(--ui-text-2);margin-bottom:24px}
.hero-actions{display:flex;align-items:center;gap:12px;margin-bottom:28px;flex-wrap:wrap}
.hero-proof{display:flex;align-items:center;gap:14px;padding-top:20px;border-top:1px solid var(--ui-border)}
.avatars{display:flex}
.av{width:32px;height:32px;border-radius:var(--ui-radius-full);border:2px solid var(--ui-bg);background:var(--ui-primary-soft);color:var(--ui-primary);font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-left:-8px}
.av:first-child{margin-left:0;background:var(--ui-primary);color:var(--ui-on-primary)}
.hero-proof p{font-size:13px;color:var(--ui-text-2)}
.hero-proof b{color:var(--ui-text)}
.hero-art{background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:20px}
.hero-art-cap{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:12px;padding-top:12px;border-top:1px solid var(--ui-border);font-size:12px;color:var(--ui-text-3)}
.hero-art-cap span{display:inline-flex;align-items:center;gap:6px}

/* Feature Grid */
.feat-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.feat-card{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:24px;display:flex;flex-direction:column;gap:12px}
.feat-ic{width:42px;height:42px;border-radius:var(--ui-radius-sm);background:var(--ui-primary-soft);color:var(--ui-primary);display:flex;align-items:center;justify-content:center}
.feat-card h3{font-size:17px;font-weight:700;color:var(--ui-text)}
.feat-card p{font-size:14px;color:var(--ui-text-2);line-height:1.6}

/* Icon Strip */
.icon-strip{display:grid;grid-template-columns:repeat(8,1fr);gap:12px;margin-top:28px}
.ic-chip{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-sm);padding:12px 10px;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center}
.ic-pair{display:flex;align-items:center;gap:10px;color:var(--ui-text)}
.ic-pair .fill-c{color:var(--ui-primary)}
.ic-chip span{font-size:12px;color:var(--ui-text-2);font-weight:500}

/* Embed wrapper */
.embed-box{width:100%}
.embed-stack{display:grid;gap:24px}

/* Dark Resilience Section */
.resil-grid{display:grid;grid-template-columns:1.15fr 0.85fr;gap:28px;align-items:start}
.resil-col{display:grid;gap:16px}
.illus-card{background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:20px;display:grid;grid-template-columns:180px 1fr;gap:16px;align-items:center}
.illus-card h4{font-size:15px;margin-bottom:6px;color:var(--ui-text)}
.illus-card p{font-size:13px;color:var(--ui-text-2);line-height:1.55}

/* Footer */
.site-footer{background:var(--ui-surface);border-top:1px solid var(--ui-border);padding:48px 0 32px}
.foot-grid{display:grid;grid-template-columns:1.6fr 1fr 1fr 1fr;gap:32px;padding-bottom:32px;border-bottom:1px solid var(--ui-border)}
.foot-col h4{font-size:13px;font-weight:700;color:var(--ui-text);margin-bottom:12px}
.foot-col ul{list-style:none;margin:0;padding:0;display:grid;gap:8px;font-size:13px;color:var(--ui-text-2)}
.foot-bottom{padding-top:20px;display:flex;align-items:center;justify-content:space-between;font-size:12px;color:var(--ui-text-3);gap:12px;flex-wrap:wrap}

/* App 390 Overrides */
.app .topbar-in{height:56px;padding:0 16px}
.app .nav-links{display:none}
.app .nav-cta .btn-outline{display:none}
.app .nav-cta .btn{height:34px;padding:0 12px;font-size:13px}
.app .wrap{padding:0 16px}
.app .sec{padding:36px 0}
.app .hero-sec{padding:20px 0 36px}
.app .hero-strip{margin-bottom:20px}
.app .hero-grid{grid-template-columns:1fr;gap:24px}
.app .hero-copy h1{font-size:28px}
.app .hero-copy .lead{font-size:14px}
.app .hero-actions{flex-direction:column;align-items:stretch}
.app .hero-actions .btn{width:100%}
.app .sec-head h2{font-size:23px}
.app .feat-grid{grid-template-columns:1fr;gap:12px}
.app .feat-card{padding:16px}
.app .icon-strip{grid-template-columns:repeat(4,1fr);gap:8px}
.app .resil-grid{grid-template-columns:1fr;gap:20px}
.app .illus-card{grid-template-columns:1fr;text-align:center}
.app .illus-card .illus-svg{max-width:220px;margin:0 auto}
.app .foot-grid{grid-template-columns:1fr 1fr;gap:20px}
.app .foot-brand{grid-column:1 / -1}
"""

SCRIPT = """
<script>
document.querySelectorAll('.embed[data-css]').forEach(h => {
  const t = document.getElementById(h.dataset.css);
  if (t && h.shadowRoot) h.shadowRoot.prepend(t.content.cloneNode(true));
});
</script>
"""

def build(which):
    global page, STYLE_IDS
    page = which
    STYLE_IDS = {}
    is_app = (which == "app")
    width = 390 if is_app else 1440
    label = "App 390" if is_app else "Web 1440"
    extra_css = APP_STACK_CSS if is_app else ""

    # 1. Header
    header = f"""
    <header class="topbar">
      <div class="topbar-in">
        <a class="brand" href="#top">
          <span class="brand-mark">{icon("rocket", "fill", 18)}</span>
          <span>迅达云商 SwiftCommerce<small>极速结算与同城履约 SaaS</small></span>
        </a>
        <nav class="nav-links" aria-label="主导航">
          <a href="#features" class="active">核心能力</a>
          <a href="#checkout">结算体验</a>
          <a href="#resilience">暗色容错</a>
          <a href="#pricing">版本对比</a>
          <a href="#demo">预约演示</a>
        </nav>
        <div class="nav-cta">
          <a href="#demo" class="btn btn-outline">登录工作台</a>
          <a href="#demo" class="btn btn-primary">{icon("zap", "fill", 16)}免费试用</a>
        </div>
      </div>
    </header>
    """

    # 2. Hero
    hero = f"""
    <section class="hero-sec" id="top">
      <div class="wrap">
        <div class="hero-strip">
          {comp("card_hero-metrics-strip_modern_web_auto", dark=False, extra=extra_css)}
        </div>
        <div class="hero-grid">
          <div class="hero-copy">
            <span class="eyebrow">{icon("sparkles", "fill", 14)}2026 极速履约引擎 v4.2 正式发布</span>
            <h1>让每一笔电商订单<br><span>毫秒结算，半小时达</span></h1>
            <p class="lead">迅达云商将双栏极速结算、智能优惠券核销、多通道支付容错与同城即时运力融为一体，帮助零售品牌与 O2O 商家以更低研发成本实现高转化履约。</p>
            <div class="hero-actions">
              <a href="#demo" class="btn btn-primary btn-lg">{icon("rocket", "line", 18)}免费接入 14 天</a>
              <a href="#checkout" class="btn btn-outline btn-lg">{icon("laptop", "line", 18)}查看在线结算演示</a>
            </div>
            <div class="hero-proof">
              <div class="avatars">
                <span class="av">林</span><span class="av">陈</span><span class="av">周</span><span class="av">吴</span>
              </div>
              <p>已服务 <b>3,800+</b> 连锁零售与即时电商团队 · 支付成功率 <b>99.94%</b></p>
            </div>
          </div>
          <div class="hero-art">
            {illus("illustration_hero-express-checkout_line_web_960x600")}
            <div class="hero-art-cap">
              <span>{icon("globe", "line", 14)} 960×600 透明底线性主视觉插画（00-tokens currentColor）</span>
              <span>MIT · self-made</span>
            </div>
          </div>
        </div>
      </div>
    </section>
    """

    # 3. Trust Banner
    trust = f"""
    <section class="sec sec-surface" id="trust">
      <div class="wrap">
        {comp("card_trust-banner_modern_web_auto", dark=False, extra=extra_css)}
      </div>
    </section>
    """

    # 4. Features + Icon Strip
    feat_cards = "".join(
        f'<article class="feat-card"><div class="feat-ic">{icon(ic, "line", 22)}</div><h3>{t}</h3><p>{d}</p></article>'
        for ic, t, d in FEATURES
    )
    ic_chips = "".join(
        f'<div class="ic-chip"><div class="ic-pair">{icon(ic, "line", 20)}<span class="fill-c">{icon(ic, "fill", 20)}</span></div><span>{zh}</span></div>'
        for ic, zh in ICON_STRIP
    )
    features = f"""
    <section class="sec" id="features">
      <div class="wrap">
        <div class="sec-head">
          <span class="eyebrow">{icon("layers", "line", 14)}全栈产品能力</span>
          <h2>从下单结算到骑手签收，一站式闭环</h2>
          <p>覆盖前端交互组件、支付通道风控、商家批量运营与多端分析图表，全部基于统一设计令牌构建。</p>
        </div>
        <div class="feat-grid">{feat_cards}</div>
        <div class="icon-strip">{ic_chips}</div>
      </div>
    </section>
    """

    # 5. Checkout & Bulk Operations Preview
    checkout = f"""
    <section class="sec sec-surface" id="checkout">
      <div class="wrap">
        <div class="sec-head">
          <span class="eyebrow">{icon("code", "line", 14)}实战组件体验</span>
          <h2>开箱即用的双栏结算与商家批量履约工具</h2>
          <p>买家端提供清晰直观的费用拆解与配送选择，商家后台支持跨页批量导出、指派运力与状态流转。</p>
        </div>
        <div class="embed-stack">
          <div class="embed-box">{comp("card_checkout-two-column_modern_web_auto", dark=False, extra=extra_css)}</div>
          <div class="embed-box">{comp("nav_bulk-action-toolbar_modern_web_auto", dark=False, extra=extra_css)}</div>
        </div>
      </div>
    </section>
    """

    # 6. Dark Theme Resilience & Exception Handling
    resilience = f"""
    <section class="sec sec-dark dark" id="resilience">
      <div class="wrap">
        <div class="sec-head">
          <span class="eyebrow">{icon("terminal", "line", 14)}暗色主题 · 异常态与空态兜底</span>
          <h2>支付波动与卡券失效场景，依然从容转化</h2>
          <p>原生支持亮暗双主题切换。遇到银行通道抖动或无可用优惠券时，提供清晰的错误指引、一键重试与领券激活入口。</p>
        </div>
        <div class="resil-grid">
          <div class="resil-col">
            {comp("modal_payment-status_modern_both_auto", dark=True, extra=extra_css)}
            <div class="illus-card">
              <div>{illus("illustration_payment-failed_line_both_480x360")}</div>
              <div>
                <h4>支付异常状态插画 · 480×360</h4>
                <p>纯透明底 currentColor 线稿，在暗色面板上自动适配浅色令牌，直观传达银行卡失败原因与重试引导。</p>
              </div>
            </div>
          </div>
          <div class="resil-col">
            {comp("card_coupon-empty-expired_modern_app_360xauto", dark=True, extra=extra_css)}
            <div class="illus-card">
              <div>{illus("illustration_empty-coupons_line_both_480x360")}</div>
              <div>
                <h4>无可用优惠券插画 · 480×360</h4>
                <p>搭配兑换码即时激活与领券中心入口，避免用户在结算页因无券可用而流失。</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
    """

    # 7. Feature Comparison Table
    pricing = f"""
    <section class="sec" id="pricing">
      <div class="wrap">
        <div class="sec-head center">
          <span class="eyebrow">{icon("pie-chart", "line", 14)}版本与方案对比</span>
          <h2>按业务规模灵活选型，透明计费无隐性成本</h2>
          <p>无论初创电商品牌还是全国连锁即时零售集团，都能找到匹配的技术支持与 SLA 保障。</p>
        </div>
        <div class="embed-box">
          {comp("table_feature-comparison_modern_web_auto", dark=False, extra=extra_css)}
        </div>
      </div>
    </section>
    """

    # 8. App Download CTA
    app_cta = f"""
    <section class="sec sec-surface" id="download">
      <div class="wrap">
        {comp("card_app-download-cta_modern_web_auto", dark=False, extra=extra_css)}
      </div>
    </section>
    """

    # 9. Newsletter & Demo Booking
    demo = f"""
    <section class="sec" id="demo">
      <div class="wrap">
        {comp("input_newsletter-demo_modern_web_auto", dark=False, extra=extra_css)}
      </div>
    </section>
    """

    # 10. Footer
    footer = f"""
    <footer class="site-footer">
      <div class="wrap">
        <div class="foot-grid">
          <div class="foot-brand">
            <div class="brand" style="margin-bottom:10px">
              <span class="brand-mark">{icon("rocket", "fill", 18)}</span>
              <span>迅达云商 SwiftCommerce</span>
            </div>
            <p style="font-size:13px;color:var(--ui-text-2);max-width:300px;line-height:1.6">基于公开 UI 素材库 00-tokens 统一设计令牌拼装的第十一期静态展示页（Web 落地页）。页面品牌、指标与价格均为示例数据。</p>
          </div>
          <div class="foot-col">
            <h4>产品矩阵</h4>
            <ul><li>双栏极速结算</li><li>同城即时运力</li><li>智能卡券营销</li><li>多通道支付容错</li></ul>
          </div>
          <div class="foot-col">
            <h4>开发者资源</h4>
            <ul><li>设计令牌 00-tokens</li><li>API 参考文档</li><li>React / Vue SDK</li><li>服务状态监控</li></ul>
          </div>
          <div class="foot-col">
            <h4>安全与合规</h4>
            <ul><li>ISO 27001 认证</li><li>等保三级合规</li><li>PCI-DSS 支付安全</li><li>MIT 开源协议</li></ul>
          </div>
        </div>
        <div class="foot-bottom">
          <span>© 2026 迅达云商 SwiftCommerce · UI 素材库展示页（2026-12-31 · {label}）</span>
          <span>本期：Web 落地页　|　下期：Web 后台</span>
        </div>
      </div>
    </footer>
    """

    body = header + hero + trust + features + checkout + resilience + pricing + app_cta + demo + footer
    name = f"landing_{which}_{width}"
    doc = (
        f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width={width},initial-scale=1">'
        f'<title>迅达云商 SwiftCommerce · Web 落地页（{label}）· 2026-12-31</title>'
        f'<link rel="stylesheet" href="../../00-tokens/tokens.css">'
        f'<style>{CSS}</style></head>'
        f'<body class="{"app" if is_app else "web"}">'
        f'{"".join(v[1] for v in STYLE_IDS.values())}'
        f'{body}{SCRIPT}</body></html>'
    )
    (OUT / f"{name}.html").write_text(doc)
    print(f"Built {name}.html ({len(doc)} bytes), unique assets used: {len(used[which])}")

if __name__ == "__main__":
    build("web")
    build("app")
    (OUT / ".used.json").write_text(json.dumps(used, ensure_ascii=False, indent=2))
