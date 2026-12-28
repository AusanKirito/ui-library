#!/usr/bin/env python3
"""生成 2026-12-11 展示页（Web 落地页 + App 390 版）。素材 SVG 内联自库内文件。"""
import re
from pathlib import Path
L=Path(__file__).resolve().parent.parent; OUT=L/"05-showcase/2026-12-11"
def icon(n,style="line",size=24):
    s=(L/f"01-icons/{style}/icon_{n}_{style}_both_24.svg").read_text()
    s=re.sub(r'\s(width|height)="24"',' ',s,count=2)
    return s.replace("<svg",f'<svg width="{size}" height="{size}" aria-hidden="true"',1)
def illus(n,folder):
    s=(L/f"03-illustrations/{folder}/illustration_{n}_line_both_480x360.svg").read_text()
    return s.replace("<svg",'<svg class="hero-art"',1)
CSS="""
*{box-sizing:border-box}
body{margin:0;font-family:var(--ui-font);color:var(--ui-text);background:var(--ui-bg);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:44px;padding:0 24px;border-radius:var(--ui-radius-sm);border:1px solid var(--ui-primary);font-size:14px;font-weight:600;white-space:nowrap}
.btn-primary{background:var(--ui-primary);color:var(--ui-on-primary);box-shadow:0 1px 2px rgba(15,23,43,.06)}
.btn-secondary{background:var(--ui-bg);color:var(--ui-text-2);border-color:var(--ui-border);box-shadow:0 1px 2px rgba(15,23,43,.06)}
.nav{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--ui-border);background:var(--ui-bg)}
.logo{display:flex;align-items:center;gap:8px;font-weight:700;font-size:20px;color:var(--ui-primary)}
.links{display:flex;gap:32px;font-size:14px;font-weight:500;color:var(--ui-text-2)}
.right{display:flex;align-items:center;gap:16px;color:var(--ui-text-2)}
.eyebrow{display:inline-flex;align-items:center;gap:8px;padding:4px 12px;border-radius:var(--ui-radius-full);background:var(--ui-primary-soft);color:var(--ui-primary);font-size:12px;font-weight:600}
h1{margin:16px 0;font-weight:700;letter-spacing:-.02em;line-height:1.15}
.lead{color:var(--ui-text-3);line-height:1.7}
.hero-art{color:var(--ui-text-2);width:100%;height:auto;display:block}
.card{border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);background:var(--ui-bg);padding:24px;box-shadow:0 1px 2px rgba(15,23,43,.06)}
.ic{display:inline-flex;width:48px;height:48px;align-items:center;justify-content:center;border-radius:var(--ui-radius-sm);background:var(--ui-primary-soft);color:var(--ui-primary)}
.card h3{margin:16px 0 8px;font-size:18px}.card p{margin:0;color:var(--ui-text-3);font-size:14px;line-height:1.7}
.section-title{text-align:center;font-weight:700;margin:0 0 8px}
.foot{background:var(--ui-surface);border-top:1px solid var(--ui-border);color:var(--ui-text-3);font-size:14px}
.foot h4{margin:0 0 12px;color:var(--ui-text);font-size:14px}.foot li{list-style:none;margin:8px 0}.foot ul{margin:0;padding:0}
.contact{display:flex;align-items:center;gap:8px;margin:8px 0;color:var(--ui-text-2)}
"""
FEAT=[("wallet","账户总览","把银行卡、电子钱包和现金账户汇到一个页面，余额一眼看清。"),
      ("qrcode","扫码收付","生成收款码或扫码付款，转账、对账都在同一流程里完成。"),
      ("bell","到账提醒","每笔到账、预算超支和账单到期都会提醒，不再错过。")]
def feats(): return "".join(f'<article class="card"><span class="ic">{icon(n)}</span><h3>{t}</h3><p>{d}</p></article>' for n,t,d in FEAT)
def head(t,extra): return f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><link rel="stylesheet" href="../../00-tokens/tokens.css"><style>{CSS}{extra}</style></head>'
WEB=head("Flowly 落地页 · Web 1440","""
.nav{padding:0 80px;height:72px}.wrap{max-width:1280px;margin:0 auto;padding:0 80px}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center;padding:96px 80px}
h1{font-size:52px}.lead{font-size:18px;max-width:520px}.cta{display:flex;gap:16px;margin-top:32px}
.feat{background:var(--ui-surface);padding:96px 80px;border-top:1px solid var(--ui-border);border-bottom:1px solid var(--ui-border)}
.feat h2{font-size:32px}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:48px;max-width:1280px;margin-left:auto;margin-right:auto}
.foot .in{display:grid;grid-template-columns:2fr 1fr 1fr 1.5fr;gap:48px;padding:64px 80px 32px;max-width:1440px;margin:auto}
.copy{border-top:1px solid var(--ui-border);padding:24px 80px;text-align:center;font-size:12px}
""")+f"""<body>
<header class="nav"><a class="logo" href="#">{icon('wallet',size=28)}Flowly</a>
<nav class="links"><a href="#">功能</a><a href="#">价格</a><a href="#">安全</a><a href="#">帮助中心</a></nav>
<div class="right">{icon('search')}{icon('user')}<a class="btn btn-primary" href="#">免费开始</a></div></header>
<section class="hero"><div><span class="eyebrow">{icon('megaphone',size=16)}新版本 2.0 上线</span>
<h1>把每一笔钱，<br>管得清清楚楚</h1><p class="lead">Flowly 是为个人和小团队准备的记账与收付工具：账户总览、扫码收付、到账提醒，一个应用全部搞定。</p>
<div class="cta"><a class="btn btn-primary" href="#">免费开始</a><a class="btn btn-secondary" href="#">了解更多</a></div></div>
<div>{illus('get-started','onboarding')}</div></section>
<section class="feat"><h2 class="section-title">为什么选择 Flowly</h2><p class="lead" style="text-align:center;margin:0 auto;max-width:none">三个核心功能，覆盖日常收支的全流程。</p><div class="grid">{feats()}</div></section>
<footer class="foot"><div class="in"><div><a class="logo" href="#">{icon('wallet',size=28)}Flowly</a><p style="line-height:1.7;max-width:280px">简单、安全的个人财务工具。</p></div>
<div><h4>产品</h4><ul><li>功能</li><li>价格</li><li>更新日志</li></ul></div><div><h4>支持</h4><ul><li>帮助中心</li><li>隐私政策</li><li>服务条款</li></ul></div>
<div><h4>联系我们</h4><div class="contact">{icon('mail',size=20)}hello@flowly.example</div><div class="contact">{icon('map-pin',size=20)}上海市浦东新区</div><div class="contact">{icon('chat',size=20)}在线客服 9:00–18:00</div></div></div>
<div class="copy">© 2026 Flowly. 保留所有权利。</div></footer></body></html>"""
APP=head("Flowly 落地页 · App 390","""
body{width:390px}.nav{padding:0 16px;height:56px}.right{gap:12px}.btn{height:44px}
.hero{padding:32px 16px 40px}h1{font-size:32px}.lead{font-size:16px}.cta{display:flex;flex-direction:column;gap:12px;margin-top:24px}.cta .btn{width:100%}.hero-art{margin-top:32px}
.feat{background:var(--ui-surface);padding:40px 16px;border-top:1px solid var(--ui-border);border-bottom:1px solid var(--ui-border)}.feat h2{font-size:24px}
.grid{display:grid;gap:16px;margin-top:24px}.foot .in{padding:32px 16px 16px}.cols{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin:24px 0}
.copy{border-top:1px solid var(--ui-border);padding:16px;text-align:center;font-size:12px}
""")+f"""<body>
<header class="nav"><a class="logo" href="#">{icon('wallet',size=24)}Flowly</a><div class="right">{icon('search')}{icon('user')}</div></header>
<section class="hero"><span class="eyebrow">{icon('megaphone',size=16)}新版本 2.0 上线</span><h1>把每一笔钱，<br>管得清清楚楚</h1>
<p class="lead">个人和小团队的记账与收付工具：账户总览、扫码收付、到账提醒。</p>
<div class="cta"><a class="btn btn-primary" href="#">免费开始</a><a class="btn btn-secondary" href="#">了解更多</a></div>{illus('get-started','onboarding')}</section>
<section class="feat"><h2 class="section-title">为什么选择 Flowly</h2><p class="lead" style="text-align:center;margin:0;font-size:14px">三个核心功能，覆盖日常收支全流程。</p><div class="grid">{feats()}</div></section>
<footer class="foot"><div class="in"><a class="logo" href="#">{icon('wallet',size=24)}Flowly</a>
<div class="cols"><div><h4>产品</h4><ul><li>功能</li><li>价格</li><li>更新日志</li></ul></div><div><h4>支持</h4><ul><li>帮助中心</li><li>隐私政策</li><li>服务条款</li></ul></div></div>
<div class="contact">{icon('mail',size=20)}hello@flowly.example</div><div class="contact">{icon('chat',size=20)}在线客服 9:00–18:00</div></div>
<div class="copy">© 2026 Flowly. 保留所有权利。</div></footer></body></html>"""
(OUT/"landing_web_1440.html").write_text(WEB); (OUT/"landing_app_390.html").write_text(APP)
