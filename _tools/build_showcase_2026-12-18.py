#!/usr/bin/env python3
"""生成 2026-12-18 展示页（Web 后台 1440px + App 移动后台 390px）。所有图标与插画 SVG 均从库内文件内联。"""
import re
from pathlib import Path

L = Path(__file__).resolve().parent.parent
OUT = L / "05-showcase/2026-12-18"
OUT.mkdir(parents=True, exist_ok=True)

def icon(name, style="line", size=20):
    s = (L / f"01-icons/{style}/icon_{name}_{style}_both_24.svg").read_text()
    s = re.sub(r'\s(width|height)="24"', ' ', s, count=2)
    return s.replace("<svg", f'<svg width="{size}" height="{size}" aria-hidden="true"', 1)

def illus(name, folder, cls="art"):
    s = (L / f"03-illustrations/{folder}/illustration_{name}_line_both_480x360.svg").read_text()
    return s.replace("<svg", f'<svg class="{cls}"', 1)

COMMON_CSS = """
*{box-sizing:border-box}
body{margin:0;font-family:var(--ui-font);color:var(--ui-text);background:var(--ui-surface);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
button,input,select{font-family:inherit}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:40px;padding:0 16px;border-radius:var(--ui-radius-sm);border:1px solid var(--ui-primary);font-size:14px;font-weight:500;white-space:nowrap;cursor:pointer}
.btn-sm{height:34px;padding:0 12px;font-size:13px}
.btn-primary{background:var(--ui-primary);color:var(--ui-on-primary)}
.btn-secondary{background:var(--ui-bg);color:var(--ui-text-2);border-color:var(--ui-border)}
.btn-danger{background:var(--ui-danger);border-color:var(--ui-danger);color:var(--ui-on-primary)}
.badge{display:inline-flex;align-items:center;gap:4px;padding:2px 10px;border-radius:var(--ui-radius-full);font-size:12px;font-weight:500;line-height:18px;white-space:nowrap}
.badge-success{background:var(--ui-surface);color:var(--ui-success);border:1px solid var(--ui-success)}
.badge-warning{background:var(--ui-surface);color:var(--ui-warning);border:1px solid var(--ui-warning)}
.badge-danger{background:var(--ui-surface);color:var(--ui-danger);border:1px solid var(--ui-danger)}
.badge-primary{background:var(--ui-primary-soft);color:var(--ui-primary)}
.count-badge{position:absolute;top:-4px;right:-6px;min-width:18px;height:16px;padding:0 4px;border-radius:var(--ui-radius-full);background:var(--ui-danger);color:var(--ui-on-primary);font-size:10px;font-weight:700;display:flex;align-items:center;justify-content:center}
.card{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:20px}
.chk{width:18px;height:18px;border-radius:var(--ui-radius-sm);border:1px solid var(--ui-border);background:var(--ui-bg);display:inline-flex;align-items:center;justify-content:center;flex:none}
.chk.checked{background:var(--ui-primary);border-color:var(--ui-primary);color:var(--ui-on-primary)}
.chk.indet{background:var(--ui-primary);border-color:var(--ui-primary);color:var(--ui-on-primary)}
.radio-dot{width:18px;height:18px;border-radius:var(--ui-radius-full);border:1.5px solid var(--ui-border);background:var(--ui-bg);display:inline-flex;align-items:center;justify-content:center;flex:none}
.radio-dot.on{border-color:var(--ui-primary);border-width:5px}
.art{width:100%;max-width:240px;height:auto;display:block;color:var(--ui-text-2);margin:0 auto}
.avatars{display:flex;align-items:center}
.av{width:32px;height:32px;border-radius:var(--ui-radius-full);border:2px solid var(--ui-bg);background:var(--ui-primary-soft);color:var(--ui-primary);font-size:12px;font-weight:600;display:flex;align-items:center;justify-content:center;margin-left:-8px}
.av:first-child{margin-left:0}
.av.more{background:var(--kit-surface-2);color:var(--ui-text-2)}
.page-nav{display:inline-flex;align-items:center;gap:4px}
.pg{min-width:32px;height:32px;padding:0 8px;border-radius:var(--ui-radius-sm);border:1px solid var(--ui-border);background:var(--ui-bg);color:var(--ui-text-2);font-size:13px;font-weight:500;display:inline-flex;align-items:center;justify-content:center}
.pg.on{background:var(--ui-primary);border-color:var(--ui-primary);color:var(--ui-on-primary)}
.pg.ghost{border-color:transparent;background:transparent;color:var(--ui-text-3)}
"""

CHECK_SVG = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>'
MINUS_SVG = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/></svg>'
CHEV_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'

ROWS = [
    ("FL-20261218-098", "星辰云科技", "企业订阅 · 年付", "¥48,000.00", "已结算", "badge-success", "2026-12-18 13:42", True),
    ("FL-20261218-097", "青禾数字设计", "团队版 · 月付", "¥12,600.00", "已结算", "badge-success", "2026-12-18 12:18", False),
    ("FL-20261218-096", "远航跨境物流", "API 额度充值", "¥86,400.00", "待审核", "badge-warning", "2026-12-18 11:05", False),
    ("FL-20261218-095", "云帆在线教育", "企业订阅 · 季付", "¥32,500.00", "已结算", "badge-success", "2026-12-18 09:50", True),
    ("FL-20261218-094", "极光零售集团", "渠道返佣结算", "¥18,420.00", "异常挂起", "badge-danger", "2026-12-17 19:24", False),
    ("FL-20261218-093", "明湖医疗数据", "团队版 · 年付", "¥24,800.00", "已结算", "badge-success", "2026-12-17 17:11", False),
]

def build_web():
    table_rows = ""
    for oid, cust, plan, amt, st, bcls, dt, checked in ROWS:
        chk = f'<span class="chk checked">{CHECK_SVG}</span>' if checked else '<span class="chk"></span>'
        act = '<a class="link-danger" href="#">撤销</a>' if st == "异常挂起" else '<a class="link" href="#">详情</a>'
        table_rows += f"""
        <tr>
          <td>{chk}</td>
          <td class="mono">{oid}</td>
          <td><strong>{cust}</strong><div class="sub">{plan}</div></td>
          <td class="num">{amt}</td>
          <td><span class="badge {bcls}">{st}</span></td>
          <td class="muted">{dt}</td>
          <td class="act">{act}</td>
        </tr>"""

    web_css = """
.shell{display:grid;grid-template-columns:240px 1fr;min-height:100vh;width:1440px}
.side{background:var(--ui-bg);border-right:1px solid var(--ui-border);padding:20px 16px;display:flex;flex-direction:column;gap:20px}
.brand{display:flex;align-items:center;gap:10px;padding:4px 8px;font-weight:700;font-size:18px;color:var(--ui-text)}
.brand-ic{width:34px;height:34px;border-radius:var(--ui-radius-sm);background:var(--ui-primary);color:var(--ui-on-primary);display:flex;align-items:center;justify-content:center}
.nav-group-title{font-size:11px;font-weight:600;color:var(--ui-text-3);text-transform:uppercase;letter-spacing:.06em;padding:0 10px;margin:4px 0 6px}
.nav-list{display:flex;flex-direction:column;gap:2px}
.nav-item{display:flex;align-items:center;gap:10px;height:38px;padding:0 10px;border-radius:var(--ui-radius-sm);font-size:14px;font-weight:500;color:var(--ui-text-2)}
.nav-item.active{background:var(--ui-primary-soft);color:var(--ui-primary);font-weight:600}
.nav-item .pill{margin-left:auto;padding:1px 7px;border-radius:var(--ui-radius-full);background:var(--ui-surface);border:1px solid var(--ui-border);font-size:11px;color:var(--ui-text-3)}
.side-status{margin-top:auto;padding:14px;border-radius:var(--ui-radius-md);background:var(--ui-surface);border:1px solid var(--ui-border)}
.side-status-row{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:600;color:var(--ui-text)}
.side-status p{margin:6px 0 0;font-size:12px;color:var(--ui-text-3);line-height:1.5}
.main{display:flex;flex-direction:column;min-width:0}
.topbar{height:64px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);padding:0 28px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.crumbs{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--ui-text-3)}
.crumbs strong{color:var(--ui-text);font-weight:600}
.top-right{display:flex;align-items:center;gap:16px}
.search-box{display:flex;align-items:center;gap:8px;width:260px;height:38px;padding:0 12px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-sm);background:var(--ui-surface);color:var(--ui-text-3);font-size:13px}
.icon-btn{position:relative;width:36px;height:36px;border-radius:var(--ui-radius-sm);border:1px solid var(--ui-border);background:var(--ui-bg);color:var(--ui-text-2);display:flex;align-items:center;justify-content:center}
.content{padding:24px 28px 32px;display:flex;flex-direction:column;gap:20px}
.page-head{display:flex;align-items:flex-end;justify-content:space-between;gap:16px}
.page-head h1{margin:0;font-size:22px;font-weight:700;letter-spacing:-.01em}
.page-head p{margin:4px 0 0;font-size:13px;color:var(--ui-text-3)}
.head-actions{display:flex;gap:10px}
.kpi-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.kpi{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:18px 20px;display:flex;flex-direction:column;gap:10px}
.kpi-top{display:flex;align-items:center;justify-content:space-between}
.kpi-label{font-size:13px;color:var(--ui-text-3);font-weight:500}
.kpi-ic{width:36px;height:36px;border-radius:var(--ui-radius-sm);background:var(--ui-primary-soft);color:var(--ui-primary);display:flex;align-items:center;justify-content:center}
.kpi-val{font-size:26px;font-weight:700;letter-spacing:-.02em;color:var(--ui-text)}
.kpi-foot{display:flex;align-items:center;justify-content:space-between;font-size:12px;color:var(--ui-text-3)}
.up{color:var(--ui-success);font-weight:600}.down{color:var(--ui-danger);font-weight:600}
.filter-bar{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:16px 20px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px}
.filter-left{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.input-f{height:38px;width:220px;padding:0 12px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-sm);background:var(--ui-bg);color:var(--ui-text-3);font-size:13px;display:flex;align-items:center;gap:8px}
.select-f{height:38px;min-width:156px;padding:0 12px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-sm);background:var(--ui-bg);color:var(--ui-text);font-size:13px;display:flex;align-items:center;justify-content:space-between;gap:8px}
.radio-group{display:flex;align-items:center;gap:14px;padding:0 8px}
.radio-item{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:var(--ui-text-2)}
.chk-item{display:inline-flex;align-items:center;gap:8px;font-size:13px;color:var(--ui-text-2)}
.table-card{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);overflow:hidden}
.table-head{padding:16px 20px;border-bottom:1px solid var(--ui-border);display:flex;align-items:center;justify-content:space-between}
.table-head h2{margin:0;font-size:15px;font-weight:700}
.table-meta{font-size:12px;color:var(--ui-text-3)}
table{width:100%;border-collapse:collapse;font-size:13px}
th{text-align:left;padding:11px 16px;background:var(--ui-surface);color:var(--ui-text-3);font-weight:600;font-size:12px;border-bottom:1px solid var(--ui-border)}
td{padding:13px 16px;border-bottom:1px solid var(--ui-border);vertical-align:middle}
tr:last-child td{border-bottom:none}
.mono{font-family:ui-monospace,'SF Mono',Menlo,monospace;font-size:12px;color:var(--ui-text-2)}
.sub{font-size:12px;color:var(--ui-text-3);margin-top:2px}
.num{font-weight:600;font-variant-numeric:tabular-nums}
.muted{color:var(--ui-text-3);font-size:12px}
.act{text-align:right}
.link{color:var(--ui-primary);font-weight:500}.link-danger{color:var(--ui-danger);font-weight:500}
.table-foot{padding:14px 20px;border-top:1px solid var(--ui-border);display:flex;align-items:center;justify-content:space-between;background:var(--ui-bg);font-size:13px;color:var(--ui-text-3)}
.bottom-grid{display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:16px}
.state-card{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:20px;display:flex;flex-direction:column;justify-content:space-between;gap:12px}
.state-card h3{margin:0;font-size:15px;font-weight:700}
.state-card p{margin:4px 0 0;font-size:13px;color:var(--ui-text-3);line-height:1.6}
.modal-stage{background:var(--ui-surface);border:1px dashed var(--ui-border);border-radius:var(--ui-radius-md);padding:16px;display:flex;flex-direction:column;gap:10px}
.modal-stage-label{font-size:11px;font-weight:600;color:var(--ui-text-3);letter-spacing:.04em}
.modal-box{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:20px;box-shadow:0 4px 12px rgba(15,23,43,.08);display:flex;flex-direction:column;gap:14px}
.modal-top{display:flex;align-items:flex-start;gap:12px}
.modal-ic{width:38px;height:38px;border-radius:var(--ui-radius-full);background:var(--ui-surface);border:1px solid var(--ui-danger);color:var(--ui-danger);display:flex;align-items:center;justify-content:center;flex:none}
.modal-box h4{margin:0;font-size:15px;font-weight:700}
.modal-box p{margin:4px 0 0;font-size:13px;color:var(--ui-text-3);line-height:1.55}
.modal-actions{display:flex;justify-content:flex-end;gap:10px;padding-top:4px}
"""

    html = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Flowly 财务后台 · Web 1440</title>
<link rel="stylesheet" href="../../00-tokens/tokens.css">
<style>{COMMON_CSS}{web_css}</style></head>
<body>
<div class="shell">
  <aside class="side">
    <div class="brand"><span class="brand-ic">{icon("wallet","fill",18)}</span><span>Flowly Admin</span></div>
    <div>
      <div class="nav-group-title">核心工作台</div>
      <nav class="nav-list">
        <a class="nav-item active" href="#">{icon("home","fill",18)}<span>财务总览</span></a>
        <a class="nav-item" href="#">{icon("shopping-bag","line",18)}<span>订阅订单</span><span class="pill">38</span></a>
        <a class="nav-item" href="#">{icon("wallet","line",18)}<span>资金结算</span></a>
        <a class="nav-item" href="#">{icon("ticket","line",18)}<span>优惠券与返佣</span></a>
        <a class="nav-item" href="#">{icon("calendar","line",18)}<span>账期排程</span></a>
      </nav>
    </div>
    <div>
      <div class="nav-group-title">系统与配置</div>
      <nav class="nav-list">
        <a class="nav-item" href="#">{icon("file-text","line",18)}<span>对账单归档</span></a>
        <a class="nav-item" href="#">{icon("user","line",18)}<span>成员与权限</span></a>
        <a class="nav-item" href="#">{icon("mail","line",18)}<span>邮件通知模板</span></a>
        <a class="nav-item" href="#">{icon("settings","line",18)}<span>基础设置</span></a>
      </nav>
    </div>
    <div class="side-status">
      <div class="side-status-row"><span style="color:var(--ui-primary);display:flex">{icon("play","fill",16)}</span><span>自动对账任务运行中</span></div>
      <p>下次银行流水拉取：今日 16:00（UTC+8）</p>
    </div>
  </aside>

  <div class="main">
    <header class="topbar">
      <div class="crumbs"><span>工作台</span><span>/</span><span>财务管理</span><span>/</span><strong>结算与订单</strong></div>
      <div class="top-right">
        <div class="search-box">{icon("search","line",16)}<span>搜索结算单号、商户名称…</span></div>
        <div class="icon-btn">{icon("bell","line",18)}<span class="count-badge">3</span></div>
        <div class="avatars" aria-label="在线管理员">
          <span class="av">林</span><span class="av">陈</span><span class="av">周</span><span class="av more">+3</span>
        </div>
      </div>
    </header>

    <main class="content">
      <div class="page-head">
        <div>
          <h1>结算与订阅后台</h1>
          <p>2026 年 12 月账期 · 实时同步各支付渠道结算明细</p>
        </div>
        <div class="head-actions">
          <button class="btn btn-secondary">{icon("file-text","line",16)}导出对账单</button>
          <button class="btn btn-primary">{icon("wallet","fill",16)}发起批量结算</button>
        </div>
      </div>

      <section class="kpi-grid">
        <article class="kpi">
          <div class="kpi-top"><span class="kpi-label">本月结算总额</span><span class="kpi-ic">{icon("wallet","fill",18)}</span></div>
          <div class="kpi-val">¥1,284,600</div>
          <div class="kpi-foot"><span class="up">+12.4% 较上月</span><span>共 416 笔</span></div>
        </article>
        <article class="kpi">
          <div class="kpi-top"><span class="kpi-label">待审核订单</span><span class="kpi-ic">{icon("shopping-bag","fill",18)}</span></div>
          <div class="kpi-val">38</div>
          <div class="kpi-foot"><span class="up">+4.2% 今日新增</span><span>需 18:00 前处理</span></div>
        </article>
        <article class="kpi">
          <div class="kpi-top"><span class="kpi-label">结算成功率</span><span class="kpi-ic">{icon("ticket","fill",18)}</span></div>
          <div class="kpi-val">99.4%</div>
          <div class="kpi-foot"><span class="up">+0.6% 稳定性提升</span><span>自动重试已开启</span></div>
        </article>
        <article class="kpi">
          <div class="kpi-top"><span class="kpi-label">异常挂起金额</span><span class="kpi-ic">{icon("bell","fill",18)}</span></div>
          <div class="kpi-val">¥18,420</div>
          <div class="kpi-foot"><span class="down">1 笔待人工核验</span><span>风控拦截</span></div>
        </article>
      </section>

      <section class="filter-bar">
        <div class="filter-left">
          <div class="input-f">{icon("search","line",16)}<span>输入商户名或单号</span></div>
          <div class="select-f"><span>状态：全部状态</span>{CHEV_SVG}</div>
          <div class="select-f"><span>渠道：全部渠道</span>{CHEV_SVG}</div>
          <div class="radio-group" role="radiogroup" aria-label="时间范围">
            <span class="radio-item"><span class="radio-dot on"></span>近 7 天</span>
            <span class="radio-item"><span class="radio-dot"></span>近 30 天</span>
            <span class="radio-item"><span class="radio-dot"></span>本季度</span>
          </div>
          <span class="chk-item"><span class="chk"></span>仅看异常挂起</span>
        </div>
        <div style="display:flex;gap:8px">
          <button class="btn btn-secondary btn-sm">重置</button>
          <button class="btn btn-primary btn-sm">应用筛选</button>
        </div>
      </section>

      <section class="table-card">
        <div class="table-head">
          <h2>最近结算明细</h2>
          <span class="table-meta">已勾选 2 项 · 共 128 条记录</span>
        </div>
        <table>
          <thead>
            <tr>
              <th style="width:44px"><span class="chk indet">{MINUS_SVG}</span></th>
              <th>结算单号</th>
              <th>商户与方案</th>
              <th>结算金额</th>
              <th>状态</th>
              <th>创建时间</th>
              <th style="text-align:right">操作</th>
            </tr>
          </thead>
          <tbody>{table_rows}</tbody>
        </table>
        <div class="table-foot">
          <span>显示第 1–6 条，共 128 条</span>
          <div class="page-nav">
            <span class="pg">&lt;</span><span class="pg on">1</span><span class="pg">2</span><span class="pg">3</span><span class="pg ghost">…</span><span class="pg">12</span><span class="pg">&gt;</span>
          </div>
        </div>
      </section>

      <section class="bottom-grid">
        <article class="state-card">
          <div>
            <span class="badge badge-primary">同步队列</span>
            <h3 style="margin-top:8px">银行对账单上传中</h3>
            <p>正在校验 12 月第 3 周 248 条流水，预计剩余 25 秒。</p>
          </div>
          {illus("uploading","loading-state")}
        </article>
        <article class="state-card">
          <div>
            <span class="badge badge-success">自动结算</span>
            <h3 style="margin-top:8px">今日批次打款完成</h3>
            <p>142 笔企业订阅结算已全部入账，回执已归档。</p>
          </div>
          {illus("payment-success","success-state")}
        </article>
        <div class="modal-stage">
          <span class="modal-stage-label">危险操作确认弹窗（组件状态预览）</span>
          <div class="modal-box" role="dialog" aria-label="确认撤销结算">
            <div class="modal-top">
              <span class="modal-ic">{icon("bell","line",18)}</span>
              <div>
                <h4>确认撤销结算单 #FL-20261218-094？</h4>
                <p>该笔订单（极光零售集团 · ¥18,420.00）当前处于异常挂起状态。撤销后资金将退回待审核池，此操作不可恢复。</p>
              </div>
            </div>
            <div class="modal-actions">
              <button class="btn btn-secondary btn-sm">取消</button>
              <button class="btn btn-danger btn-sm">确认撤销</button>
            </div>
          </div>
        </div>
      </section>
    </main>
  </div>
</div>
</body></html>"""
    (OUT / "admin_web_1440.html").write_text(html)


def build_app():
    app_css = """
body{width:390px;background:var(--ui-surface)}
.app{width:390px;display:flex;flex-direction:column;gap:14px;padding-bottom:16px}
.appbar{height:64px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);padding:0 16px;display:flex;align-items:center;justify-content:space-between}
.appbar-l{display:flex;align-items:center;gap:10px;font-weight:700;font-size:17px}
.brand-ic{width:32px;height:32px;border-radius:var(--ui-radius-sm);background:var(--ui-primary);color:var(--ui-on-primary);display:flex;align-items:center;justify-content:center}
.appbar-r{display:flex;align-items:center;gap:12px;color:var(--ui-text-2)}
.bell-wrap{position:relative;display:flex}
.sec{padding:0 16px;display:flex;flex-direction:column;gap:12px}
.search-bar{height:44px;padding:0 14px;border-radius:var(--ui-radius-full);background:var(--ui-bg);border:1px solid var(--ui-border);display:flex;align-items:center;gap:8px;color:var(--ui-text-3);font-size:14px}
.filter-row{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.sel-app{height:44px;padding:0 12px;border-radius:var(--ui-radius-sm);background:var(--ui-bg);border:1px solid var(--ui-border);display:flex;align-items:center;justify-content:space-between;font-size:13px;color:var(--ui-text)}
.kpi-2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.kpi-m{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:14px}
.kpi-m .lbl{font-size:12px;color:var(--ui-text-3);display:flex;align-items:center;justify-content:space-between}
.kpi-m .val{font-size:20px;font-weight:700;margin:6px 0 4px}
.kpi-m .chg{font-size:11px;font-weight:600;color:var(--ui-success)}
.kpi-m .chg.warn{color:var(--ui-danger)}
.card-list{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);overflow:hidden}
.card-list-head{padding:14px 16px;border-bottom:1px solid var(--ui-border);display:flex;align-items:center;justify-content:space-between}
.card-list-head h2{margin:0;font-size:15px;font-weight:700}
.list-row{padding:12px 16px;border-bottom:1px solid var(--ui-border);display:flex;align-items:center;gap:12px}
.list-row:last-child{border-bottom:none}
.list-av{width:38px;height:38px;border-radius:var(--ui-radius-full);background:var(--kit-surface-2);color:var(--ui-text-2);display:flex;align-items:center;justify-content:center;flex:none}
.list-mid{flex:1;min-width:0}
.list-t{font-size:14px;font-weight:600;color:var(--ui-text)}
.list-s{font-size:12px;color:var(--ui-text-3);margin-top:2px}
.list-r{text-align:right;display:flex;flex-direction:column;align-items:flex-end;gap:4px}
.list-amt{font-size:14px;font-weight:700}
.pg-wrap{padding:12px 16px;border-top:1px solid var(--ui-border);display:flex;justify-content:center}
.illus-card{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:16px;text-align:center}
.illus-card h3{margin:8px 0 4px;font-size:15px}
.illus-card p{margin:0;font-size:12px;color:var(--ui-text-3)}
.snackbar{background:var(--ui-text);color:var(--ui-on-primary);border-radius:var(--ui-radius-sm);padding:0 10px 0 14px;min-height:46px;display:flex;align-items:center;gap:8px;font-size:13px}
.snackbar .undo{margin-left:auto;color:var(--ui-primary-soft);font-weight:600;padding:6px}
.sheet{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg) var(--ui-radius-lg) 0 0;box-shadow:0 4px 12px rgba(15,23,43,.08);overflow:hidden}
.sheet-handle{width:36px;height:4px;border-radius:var(--ui-radius-full);background:var(--ui-border);margin:10px auto 6px}
.sheet-title{padding:6px 18px 10px;font-size:15px;font-weight:700;border-bottom:1px solid var(--ui-border)}
.sheet-item{padding:12px 18px;display:flex;align-items:center;gap:12px;font-size:14px;color:var(--ui-text-2)}
.sheet-item.danger{color:var(--ui-danger);border-top:1px solid var(--ui-border)}
.bnav{height:72px;background:var(--ui-bg);border-top:1px solid var(--ui-border);display:grid;grid-template-columns:repeat(4,1fr);align-items:center}
.bnav-item{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:11px;color:var(--ui-text-3)}
.bnav-item.on{color:var(--ui-primary);font-weight:600}
"""

    app_rows = ""
    for oid, cust, plan, amt, st, bcls, dt, _ in ROWS[:4]:
        app_rows += f"""
        <div class="list-row">
          <span class="list-av">{icon("wallet","line",18)}</span>
          <div class="list-mid">
            <div class="list-t">{cust}</div>
            <div class="list-s">{oid} · {plan}</div>
          </div>
          <div class="list-r">
            <span class="list-amt">{amt}</span>
            <span class="badge {bcls}">{st}</span>
          </div>
        </div>"""

    html = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Flowly 财务后台 · App 390</title>
<link rel="stylesheet" href="../../00-tokens/tokens.css">
<style>{COMMON_CSS}{app_css}</style></head>
<body>
<div class="app">
  <header class="appbar">
    <div class="appbar-l"><span class="brand-ic">{icon("wallet","fill",16)}</span><span>Flowly 后台</span></div>
    <div class="appbar-r">
      {icon("search","line",20)}
      <span class="bell-wrap">{icon("bell","line",20)}<span class="count-badge">3</span></span>
    </div>
  </header>

  <section class="sec">
    <div class="search-bar">{icon("search","line",16)}<span>搜索结算单号或商户</span></div>
    <div class="filter-row">
      <div class="sel-app"><span>状态：全部</span>{CHEV_SVG}</div>
      <div class="sel-app"><span>范围：近 7 天</span>{CHEV_SVG}</div>
    </div>

    <div class="kpi-2">
      <article class="kpi-m"><div class="lbl"><span>本月结算</span>{icon("wallet","fill",15)}</div><div class="val">¥128.4万</div><div class="chg">+12.4% 较上月</div></article>
      <article class="kpi-m"><div class="lbl"><span>待审核</span>{icon("shopping-bag","fill",15)}</div><div class="val">38 笔</div><div class="chg">+4.2% 今日</div></article>
      <article class="kpi-m"><div class="lbl"><span>成功率</span>{icon("ticket","fill",15)}</div><div class="val">99.4%</div><div class="chg">+0.6% 稳定</div></article>
      <article class="kpi-m"><div class="lbl"><span>异常挂起</span>{icon("bell","fill",15)}</div><div class="val">¥18,420</div><div class="chg warn">1 笔待核验</div></article>
    </div>

    <div class="card-list">
      <div class="card-list-head">
        <h2>最近结算明细</h2>
        <div class="avatars"><span class="av" style="width:26px;height:26px;font-size:11px">林</span><span class="av" style="width:26px;height:26px;font-size:11px">陈</span><span class="av more" style="width:26px;height:26px;font-size:10px">+3</span></div>
      </div>
      {app_rows}
      <div class="pg-wrap">
        <div class="page-nav"><span class="pg">&lt;</span><span class="pg on">1</span><span class="pg">2</span><span class="pg">3</span><span class="pg ghost">…</span><span class="pg">12</span><span class="pg">&gt;</span></div>
      </div>
    </div>

    <div class="illus-card">
      {illus("payment-success","success-state")}
      <h3>今日 142 笔自动结算完成</h3>
      <p>所有对账单回执已归档，无延迟通道。</p>
    </div>

    <div class="snackbar">
      <span>已导出 12 月对账单 CSV</span>
      <span class="undo">撤销</span>
    </div>

    <div class="sheet">
      <div class="sheet-handle"></div>
      <div class="sheet-title">订单 #FL-20261218-094 操作</div>
      <div class="sheet-item">{icon("file-text","line",18)}<span>查看结算凭证</span></div>
      <div class="sheet-item">{icon("mail","line",18)}<span>发送商户通知</span></div>
      <div class="sheet-item danger">{icon("bell","line",18)}<span>撤销该笔结算</span></div>
    </div>
  </section>

  <nav class="bnav">
    <a class="bnav-item on" href="#">{icon("home","fill",20)}<span>总览</span></a>
    <a class="bnav-item" href="#">{icon("wallet","line",20)}<span>结算</span></a>
    <a class="bnav-item" href="#">{icon("shopping-bag","line",20)}<span>订单</span></a>
    <a class="bnav-item" href="#">{icon("settings","line",20)}<span>设置</span></a>
  </nav>
</div>
</body></html>"""
    (OUT / "admin_app_390.html").write_text(html)

if __name__ == "__main__":
    build_web()
    build_app()
    print("Generated HTML in", OUT)
