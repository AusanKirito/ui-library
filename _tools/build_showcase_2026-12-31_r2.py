#!/usr/bin/env python3
"""2026-12-31_r2 Web 后台展示页（第十二期）：云枢开放平台 CloudPivot Console（API 网关、Webhook 与微服务可观测性后台）。"""
import json, re
from pathlib import Path
from bs4 import BeautifulSoup

L = Path("/workspace/ui-library")
OUT = L / "05-showcase/2026-12-31_r2"
OUT.mkdir(parents=True, exist_ok=True)
A = {a["name"]: a for a in json.loads((L / "index.json").read_text(encoding="utf-8"))["assets"]}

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

def icon(name, style="line", size=18):
    n = f"icon_{name}_{style}_both_24"
    s = (L / use(n)["file"]).read_text(encoding="utf-8").strip()
    end = s.index(">")
    head = re.sub(r' (?:width|height)="[^"]*"', "", s[:end])
    return head + f' width="{size}" height="{size}" class="ic" data-asset="{n}">' + s[end + 1:]

def illus(name, cls="illus-svg"):
    s = (L / use(name)["file"]).read_text(encoding="utf-8").strip()
    end = s.index(">")
    head = re.sub(r' (?:width|height)="[^"]*"', "", s[:end])
    return head + f' class="{cls}" data-asset="{name}">' + s[end + 1:]

STYLE_IDS = {}
CACHE = {}

def get_soup(n):
    if n not in CACHE:
        CACHE[n] = (L / A[n]["file"]).read_text(encoding="utf-8")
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
    root = None
    if soup.select_one(".ui-item"):
        root = soup.select_one(".ui-item")
        root["data-state"] = state
    else:
        theme = soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
        if theme is not None:
            root = theme.select_one(f'[data-state="{state}"]')
            if root is None:
                blk = theme.select_one(".block")
                if blk is not None:
                    kids = [c for c in blk.find_all(recursive=False) if "cap" not in (c.get("class") or [])]
                    if kids:
                        root = kids[0]
        if root is None:
            # Fallback for collected single-root components (e.g. .ui-kpi-sparkline, .ui-drawer-panel, .ui-saas-footer)
            root = soup.select_one(f'[data-state="{state}"]') or soup.body.find(recursive=False)
            if root is not None:
                root["data-state"] = state
    assert root is not None, f"Could not extract root from {n} (dark={dark}, state={state})"
    root["data-root"] = ""
    return wrap(n, root, css, dark, extra)

# Extra responsive CSS for App 390 inside Shadow DOM embeds so wide web components stack cleanly on 390px
APP_STACK_CSS = """
[data-root]{padding:12px!important}
.kpi-grid,.sh-grid,.ft-grid,.drw-meta,.ak-head,.wd-head,.sh-head,.we-head,.sm-bar{grid-template-columns:1fr!important;flex-direction:column!important;align-items:stretch!important}
.ak-table-wrap,.wd-list{overflow-x:auto!important}
table{font-size:11px!important}
th,td{padding:8px 6px!important;white-space:nowrap!important}
.sm-actions,.ak-actions,.drw-foot,.ft-bottom{flex-wrap:wrap!important;gap:8px!important}
.wd-item,.wd-row{flex-direction:column!important;align-items:stretch!important;gap:8px!important}
.wd-actions,.wd-acts{justify-content:flex-start!important;flex-wrap:wrap!important}
"""

SIDEBAR_NAV = [
    ("运维总览", [
        ("activity", "实时监控大盘", True),
        ("server", "集群与节点", False),
        ("hard-drive", "存储与配额", False),
        ("network", "边缘路由拓扑", False),
    ]),
    ("开放平台", [
        ("key-round", "API 密钥管理", False),
        ("webhook", "Webhook 投递", False),
        ("plug", "第三方集成", False),
        ("fingerprint", "身份与鉴权", False),
    ]),
    ("研发与治理", [
        ("git-branch", "发布分支", False),
        ("git-merge", "变更审批", False),
        ("bug", "异常工单", False),
        ("user-cog", "角色权限", False),
        ("file-spreadsheet", "合规报表", False),
    ]),
]

PAIRED_ICONS = [
    ("server", "服务器"), ("activity", "监控"), ("key-round", "密钥"),
    ("webhook", "回调"), ("user-cog", "权限"), ("file-spreadsheet", "报表"),
    ("bug", "工单"), ("git-branch", "分支"), ("hard-drive", "磁盘"),
    ("git-merge", "合并"), ("network", "网络"), ("fingerprint", "鉴权"),
    ("plug", "插件"),
]

COMMON_CSS = """
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--ui-surface);color:var(--ui-text);font-family:var(--ui-font);font-size:var(--kit-text-sm);line-height:1.5}
h1,h2,h3,h4,p{margin:0}
button{font-family:var(--ui-font);cursor:pointer}
.ic{display:inline-block;vertical-align:middle;flex-shrink:0}
.illus-svg{display:block;width:100%;height:auto;max-width:340px;margin:0 auto;color:var(--ui-text-2)}
.dark{color:var(--ui-text)}
.dark .illus-svg{color:var(--ui-text)}
.pill{display:inline-flex;align-items:center;gap:6px;padding:3px 10px;border-radius:var(--ui-radius-full);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);font-size:12px;font-weight:600}
.pill.ok{background:var(--ui-surface);border:1px solid var(--ui-success);color:var(--ui-success)}
.pill.warn{background:var(--ui-surface);border:1px solid var(--ui-warning);color:var(--ui-warning)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:36px;padding:0 14px;border-radius:var(--ui-radius-sm);border:1px solid var(--ui-border);background:var(--ui-bg);color:var(--ui-text);font-size:13px;font-weight:600;white-space:nowrap}
.btn.primary{background:var(--ui-primary);border-color:var(--ui-primary);color:var(--ui-on-primary)}
.card{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:20px}
.card-hd{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:14px}
.card-title{font-size:15px;font-weight:700;color:var(--ui-text)}
.card-sub{font-size:12px;color:var(--ui-text-3);margin-top:2px}
.sec-hd{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}
.sec-title{font-size:16px;font-weight:700;color:var(--ui-text);display:flex;align-items:center;gap:8px}
.sec-sub{font-size:12px;color:var(--ui-text-3)}
"""

HYDRATE_JS = """
<script>
document.querySelectorAll('.embed[data-css]').forEach(el => {
  const tpl = document.getElementById(el.dataset.css);
  if (tpl && el.shadowRoot) {
    el.shadowRoot.prepend(tpl.content.cloneNode(true));
  }
});
</script>
"""

def build_web():
    global page
    page = "web"
    STYLE_IDS.clear()

    nav_html = []
    for grp, items in SIDEBAR_NAV:
        rows = []
        for ic_name, label, active in items:
            st = "fill" if active else "line"
            cls = "nav-item active" if active else "nav-item"
            rows.append(f'<div class="{cls}">{icon(ic_name, st, 16)}<span>{label}</span></div>')
        nav_html.append(f'<div class="nav-grp"><div class="nav-grp-t">{grp}</div>{"".join(rows)}</div>')

    paired_html = "".join(
        f'<div class="pair-chip"><div class="pair-ics">{icon(n,"line",18)}{icon(n,"fill",18)}</div><span>{lbl}</span></div>'
        for n, lbl in PAIRED_ICONS
    )

    body = f"""
<div class="shell">
  <aside class="sidebar">
    <div class="brand">
      <div class="brand-ic">{icon("network", "fill", 20)}</div>
      <div>
        <div class="brand-name">云枢 Console</div>
        <div class="brand-sub">CloudPivot v4.2 · 生产环境</div>
      </div>
    </div>
    <div class="nav-wrap">{"".join(nav_html)}</div>
    <div class="sb-quota">
      <div class="sb-q-top"><span>网关集群负载</span><strong>68%</strong></div>
      <div class="sb-bar"><div class="sb-fill" style="width:68%"></div></div>
      <div class="sb-q-sub">华东 / 华北 / 华南 18 节点在线</div>
    </div>
  </aside>

  <div class="main">
    <header class="topbar">
      <div class="tb-left">
        <div class="crumb">控制台 <span>/</span> 开放平台 <span>/</span> <strong>API 与服务运维</strong></div>
      </div>
      <div class="tb-right">
        <div class="search-box">{icon("search", "line", 15)}<span>搜索密钥前缀、Endpoint 或节点 ID…</span><kbd>⌘K</kbd></div>
        <button class="btn">{icon("file-spreadsheet", "line", 15)}导出合规报表</button>
        <button class="btn primary">{icon("key-round", "line", 15)}新建 API 密钥</button>
        <div class="avatar">符</div>
      </div>
    </header>

    <div class="content">
      <!-- 1. 系统维护通知 -->
      <section class="sec">
        {comp("alert_system-maintenance_modern_web_auto", dark=False, state="default")}
      </section>

      <!-- 2. 核心指标趋势卡 -->
      <section class="sec">
        <div class="sec-hd">
          <div>
            <div class="sec-title">{icon("activity", "fill", 18)}核心服务指标与实时趋势</div>
            <div class="sec-sub">近 24 小时 API 网关吞吐、延迟与 Webhook 投递成功率（示例数据）</div>
          </div>
          <span class="pill ok">SLO 99.98% 达标</span>
        </div>
        {comp("card_kpi-sparkline_modern_web_auto", dark=False, state="default")}
      </section>

      <!-- 3. 微服务健康度 + 实时分析加载预览 -->
      <section class="sec grid-2-wide">
        <div class="col">
          <div class="sec-hd">
            <div class="sec-title">{icon("server", "fill", 18)}核心微服务健康巡检</div>
            <span class="sec-sub">每 30 秒自动探测</span>
          </div>
          {comp("card_service-health_modern_web_auto", dark=False, state="default")}
        </div>
        <div class="col">
          <div class="sec-hd">
            <div class="sec-title">{icon("activity", "line", 18)}实时聚合分析引擎</div>
            <span class="pill">同步中</span>
          </div>
          <div class="card illus-card">
            {illus("illustration_loading-analytics_line_web_480x360")}
            <div class="illus-cap">
              <h3>正在聚合跨区链路指标…</h3>
              <p>已同步 14/18 边缘接入点（P99 延迟与错误预算），预计 8 秒内完成全量刷新。</p>
            </div>
            <div class="illus-acts">
              <button class="btn">{icon("bug", "line", 15)}查看异常日志</button>
              <button class="btn primary">{icon("activity", "line", 15)}立即强制刷新</button>
            </div>
          </div>
        </div>
      </section>

      <!-- 4. API 密钥管理 + 右侧详情抽屉 -->
      <section class="sec">
        <div class="sec-hd">
          <div>
            <div class="sec-title">{icon("key-round", "fill", 18)}API 密钥管理与详情抽屉</div>
            <div class="sec-sub">左侧列表管理多环境凭证生命周期，右侧详情面板实时核验权限范围与调用审计</div>
          </div>
          <span class="pill">{icon("fingerprint", "line", 14)}已开启双因素轮换策略</span>
        </div>
        <div class="grid-drawer">
          <div class="col">{comp("table_api-keys_modern_web_auto", dark=False, state="default")}</div>
          <div class="col">{comp("drawer_detail-panel_modern_web_auto", dark=False, state="default")}</div>
        </div>
      </section>

      <!-- 5. Webhook 投递记录与事件订阅 -->
      <section class="sec">
        <div class="sec-hd">
          <div>
            <div class="sec-title">{icon("webhook", "fill", 18)}Webhook 投递监控与事件订阅</div>
            <div class="sec-sub">实时追踪回调响应码与指数退避重试，按需启停业务事件订阅</div>
          </div>
          <span class="sec-sub">HMAC-SHA256 签名验签</span>
        </div>
        <div class="grid-2">
          <div class="col">{comp("list_webhook-deliveries_modern_web_auto", dark=False, state="default")}</div>
          <div class="col">{comp("toggle_webhook-events_modern_web_auto", dark=False, state="default")}</div>
        </div>
      </section>

      <!-- 6. 暗色模式运维巡检与异常兜底（.dark） -->
      <section class="sec dark-panel dark">
        <div class="sec-hd">
          <div>
            <div class="sec-title">{icon("user-cog", "fill", 18)}夜间值守暗色模式（.dark 令牌切换）</div>
            <div class="sec-sub">所有组件、图标与透明底线稿插画均通过 00-tokens 亮暗语义变量自动适配</div>
          </div>
          <span class="pill">Dark Mode Verified</span>
        </div>

        <div class="pair-strip">{paired_html}</div>

        <div class="grid-2" style="margin-top:16px">
          <div class="card illus-card">
            {illus("illustration_empty-table-filter_line_both_480x360")}
            <div class="illus-cap">
              <h3>筛选条件下暂无高危告警</h3>
              <p>当前筛选条件（环境：生产 · 级别：P0/P1 · 时间：近 6 小时）未命中任何异常工单。</p>
            </div>
            <div class="illus-acts">
              <button class="btn">清空筛选条件</button>
              <button class="btn primary">查看全部历史记录</button>
            </div>
          </div>
          <div class="card illus-card">
            {illus("illustration_system-maintenance_line_both_480x360")}
            <div class="illus-cap">
              <h3>计划性网关内核升级窗口</h3>
              <p>华东二区边缘节点将于 02:00–02:30 进行热切换升级，流量自动切至备用集群零中断。</p>
            </div>
            <div style="width:100%;margin-top:12px">
              {comp("alert_system-maintenance_modern_web_auto", dark=True, state="default")}
            </div>
          </div>
        </div>
      </section>

      <!-- 7. 企业级多栏页脚 -->
      <section class="sec">
        {comp("footer_saas-columns_modern_web_auto", dark=False, state="default")}
      </section>
    </div>
  </div>
</div>
"""

    templates = "\n".join(v[1] for v in STYLE_IDS.values())
    web_css = COMMON_CSS + """
.shell{display:grid;grid-template-columns:248px 1fr;min-height:100vh;width:1440px}
.sidebar{background:var(--ui-bg);border-right:1px solid var(--ui-border);padding:20px 14px;display:flex;flex-direction:column;gap:20px}
.brand{display:flex;align-items:center;gap:10px;padding:4px 8px}
.brand-ic{width:36px;height:36px;border-radius:var(--ui-radius-md);background:var(--ui-primary);color:var(--ui-on-primary);display:flex;align-items:center;justify-content:center}
.brand-name{font-size:15px;font-weight:700;color:var(--ui-text)}
.brand-sub{font-size:11px;color:var(--ui-text-3)}
.nav-wrap{display:flex;flex-direction:column;gap:18px}
.nav-grp-t{font-size:11px;font-weight:700;color:var(--ui-text-3);padding:0 10px 6px;letter-spacing:0.04em}
.nav-item{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:var(--ui-radius-sm);color:var(--ui-text-2);font-size:13px;font-weight:500}
.nav-item.active{background:var(--ui-primary-soft);color:var(--kit-secondary-fg);font-weight:700}
.sb-quota{margin-top:auto;padding:14px;border-radius:var(--ui-radius-md);background:var(--ui-surface);border:1px solid var(--ui-border)}
.sb-q-top{display:flex;justify-content:space-between;font-size:12px;margin-bottom:8px}
.sb-bar{height:6px;border-radius:var(--ui-radius-full);background:var(--ui-border);overflow:hidden}
.sb-fill{height:100%;background:var(--ui-primary);border-radius:var(--ui-radius-full)}
.sb-q-sub{font-size:11px;color:var(--ui-text-3);margin-top:8px}
.main{min-width:0;display:flex;flex-direction:column}
.topbar{height:64px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);padding:0 28px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.crumb{font-size:13px;color:var(--ui-text-3);display:flex;align-items:center;gap:8px}
.crumb strong{color:var(--ui-text)}
.tb-right{display:flex;align-items:center;gap:10px}
.search-box{display:flex;align-items:center;gap:8px;height:36px;padding:0 12px;border-radius:var(--ui-radius-sm);border:1px solid var(--ui-border);background:var(--ui-surface);color:var(--ui-text-3);font-size:12px;min-width:250px}
.search-box kbd{margin-left:auto;padding:1px 6px;border-radius:4px;border:1px solid var(--ui-border);background:var(--ui-bg);font-size:11px;font-family:var(--ui-font)}
.avatar{width:34px;height:34px;border-radius:var(--ui-radius-full);background:var(--ui-primary);color:var(--ui-on-primary);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:13px}
.content{padding:24px 28px 36px;display:flex;flex-direction:column;gap:24px}
.sec{min-width:0}
.grid-2{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
.grid-2-wide{display:grid;grid-template-columns:1.35fr 0.65fr;gap:20px;align-items:start}
.grid-drawer{display:grid;grid-template-columns:1.35fr 0.65fr;gap:20px;align-items:start}
.col{min-width:0}
.illus-card{display:flex;flex-direction:column;align-items:center;text-align:center;gap:12px;padding:24px 20px}
.illus-cap h3{font-size:15px;font-weight:700;color:var(--ui-text);margin-bottom:6px}
.illus-cap p{font-size:12px;color:var(--ui-text-3);max-width:360px}
.illus-acts{display:flex;gap:10px;margin-top:4px}
.dark-panel{background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:24px}
.pair-strip{display:grid;grid-template-columns:repeat(13,1fr);gap:8px;padding:12px;border-radius:var(--ui-radius-md);background:var(--ui-bg);border:1px solid var(--ui-border)}
.pair-chip{display:flex;flex-direction:column;align-items:center;gap:6px;padding:6px 4px;border-radius:var(--ui-radius-sm);background:var(--ui-surface);border:1px solid var(--ui-border)}
.pair-ics{display:flex;gap:6px;color:var(--ui-text)}
.pair-chip span{font-size:11px;color:var(--ui-text-3)}
"""

    html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1440">
<title>云枢开放平台 · Web 后台展示页（2026-12-31_r2）</title>
<link rel="stylesheet" href="../../00-tokens/tokens.css">
<style>{web_css}</style>
</head>
<body>
{templates}
{body}
{HYDRATE_JS}
</body>
</html>
"""
    (OUT / "admin_web_1440.html").write_text(html, encoding="utf-8")


def build_app():
    global page
    page = "app"
    STYLE_IDS.clear()

    tabs = [("服务健康", True), ("API 密钥", False), ("Webhook", False), ("暗色巡检", False)]
    tab_html = "".join(
        f'<span class="m-tab {"on" if on else ""}">{t}</span>' for t, on in tabs
    )

    body = f"""
<div class="app">
  <header class="m-top">
    <div class="m-brand">
      <div class="m-logo">{icon("network", "fill", 16)}</div>
      <div>
        <div class="m-title">云枢运维</div>
        <div class="m-sub">生产集群 · 18 节点在线</div>
      </div>
    </div>
    <div class="m-top-acts">
      <span class="m-ic-btn">{icon("activity", "line", 16)}</span>
      <span class="m-ic-btn">{icon("bug", "line", 16)}</span>
      <span class="m-av">符</span>
    </div>
  </header>

  <div class="m-tabs">{tab_html}</div>

  <main class="m-body">
    <section class="m-sec">
      {comp("alert_system-maintenance_modern_web_auto", dark=False, state="default", extra=APP_STACK_CSS)}
    </section>

    <section class="m-sec">
      <div class="m-sec-hd"><span>{icon("activity", "fill", 16)}核心指标趋势</span><span class="pill ok">99.98%</span></div>
      {comp("card_kpi-sparkline_modern_web_auto", dark=False, state="default", extra=APP_STACK_CSS)}
    </section>

    <section class="m-sec">
      <div class="m-sec-hd"><span>{icon("server", "fill", 16)}微服务健康巡检</span><span class="m-muted">30s 刷新</span></div>
      {comp("card_service-health_modern_web_auto", dark=False, state="default", extra=APP_STACK_CSS)}
    </section>

    <section class="m-sec">
      <div class="m-sec-hd"><span>{icon("key-round", "fill", 16)}API 密钥与详情</span><span class="m-muted">双因素保护</span></div>
      {comp("table_api-keys_modern_web_auto", dark=False, state="default", extra=APP_STACK_CSS)}
      <div style="margin-top:12px">
        {comp("drawer_detail-panel_modern_web_auto", dark=False, state="default", extra=APP_STACK_CSS)}
      </div>
    </section>

    <section class="m-sec">
      <div class="m-sec-hd"><span>{icon("webhook", "fill", 16)}Webhook 投递与订阅</span></div>
      {comp("list_webhook-deliveries_modern_web_auto", dark=False, state="default", extra=APP_STACK_CSS)}
      <div style="margin-top:12px">
        {comp("toggle_webhook-events_modern_web_auto", dark=False, state="default", extra=APP_STACK_CSS)}
      </div>
    </section>

    <section class="m-sec m-dark dark">
      <div class="m-sec-hd"><span>{icon("user-cog", "fill", 16)}夜间值守暗色模式</span><span class="pill">.dark</span></div>
      <div class="card illus-card">
        {illus("illustration_empty-table-filter_line_both_480x360")}
        <div class="illus-cap">
          <h3>暂无命中异常工单</h3>
          <p>当前生产环境 P0/P1 告警已全部清零，可切换筛选条件查看历史记录。</p>
        </div>
      </div>
      <div class="card illus-card" style="margin-top:12px">
        {illus("illustration_system-maintenance_line_both_480x360")}
        <div class="illus-cap">
          <h3>计划性升级窗口提醒</h3>
          <p>华东二区边缘节点将于 02:00–02:30 进行热切换升级，全程无感。</p>
        </div>
      </div>
    </section>
  </main>

  <nav class="m-nav">
    <div class="m-nav-it on">{icon("activity", "fill", 18)}<span>概览</span></div>
    <div class="m-nav-it">{icon("key-round", "line", 18)}<span>密钥</span></div>
    <div class="m-nav-it">{icon("webhook", "line", 18)}<span>回调</span></div>
    <div class="m-nav-it">{icon("server", "line", 18)}<span>运维</span></div>
  </nav>
</div>
"""

    templates = "\n".join(v[1] for v in STYLE_IDS.values())
    app_css = COMMON_CSS + """
.app{width:390px;background:var(--ui-surface);min-height:100vh;display:flex;flex-direction:column}
.m-top{height:56px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);padding:0 14px;display:flex;align-items:center;justify-content:space-between}
.m-brand{display:flex;align-items:center;gap:8px}
.m-logo{width:30px;height:30px;border-radius:var(--ui-radius-sm);background:var(--ui-primary);color:var(--ui-on-primary);display:flex;align-items:center;justify-content:center}
.m-title{font-size:14px;font-weight:700;line-height:1.2}
.m-sub{font-size:11px;color:var(--ui-text-3)}
.m-top-acts{display:flex;align-items:center;gap:8px}
.m-ic-btn{width:30px;height:30px;border-radius:var(--ui-radius-sm);border:1px solid var(--ui-border);background:var(--ui-surface);display:flex;align-items:center;justify-content:center;color:var(--ui-text-2)}
.m-av{width:28px;height:28px;border-radius:var(--ui-radius-full);background:var(--ui-primary);color:var(--ui-on-primary);display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700}
.m-tabs{display:flex;gap:8px;padding:10px 14px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);overflow:hidden}
.m-tab{padding:5px 11px;border-radius:var(--ui-radius-full);font-size:12px;font-weight:600;color:var(--ui-text-2);background:var(--ui-surface);border:1px solid var(--ui-border);white-space:nowrap}
.m-tab.on{background:var(--ui-primary);border-color:var(--ui-primary);color:var(--ui-on-primary)}
.m-body{padding:14px;display:flex;flex-direction:column;gap:16px}
.m-sec{min-width:0}
.m-sec-hd{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;font-size:14px;font-weight:700}
.m-sec-hd > span:first-child{display:flex;align-items:center;gap:6px}
.m-muted{font-size:11px;font-weight:500;color:var(--ui-text-3)}
.m-dark{background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:14px}
.illus-card{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:16px}
.illus-svg{max-width:240px}
.illus-cap h3{font-size:14px;font-weight:700;margin-bottom:4px}
.illus-cap p{font-size:12px;color:var(--ui-text-3)}
.m-nav{display:grid;grid-template-columns:repeat(4,1fr);background:var(--ui-bg);border-top:1px solid var(--ui-border);padding:8px 0 10px}
.m-nav-it{display:flex;flex-direction:column;align-items:center;gap:3px;font-size:11px;color:var(--ui-text-3);font-weight:500}
.m-nav-it.on{color:var(--ui-primary);font-weight:700}
"""

    html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=390">
<title>云枢开放平台 · App 390 展示页（2026-12-31_r2）</title>
<link rel="stylesheet" href="../../00-tokens/tokens.css">
<style>{app_css}</style>
</head>
<body>
{templates}
{body}
{HYDRATE_JS}
</body>
</html>
"""
    (OUT / "admin_app_390.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build_web()
    build_app()
    print("Web assets used:", len(used["web"]), used["web"])
    print("App assets used:", len(used["app"]), used["app"])
