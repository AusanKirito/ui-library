#!/usr/bin/env python3
"""2026-12-31_r3 App 首页展示页（第十三期）：日日安好 DailyWell。"""
import json, re
from pathlib import Path
from bs4 import BeautifulSoup

L = Path("/workspace/ui-library")
OUT = L / "05-showcase/2026-12-31_r3"
OUT.mkdir(parents=True, exist_ok=True)
A = {a["name"]: a for a in json.loads((L / "index.json").read_text(encoding="utf-8"))["assets"]}
used = {"web": [], "app": []}
page = "app"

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

CSS = """
.media-group{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);overflow:hidden}
.media-group .media{border:0;border-radius:0;border-bottom:1px solid var(--ui-border);padding:var(--kit-space-2) var(--kit-space-4)}
.media-group .media-art{width:148px;justify-self:end}
.media-group .media{grid-template-columns:minmax(0,1fr) 148px}

*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:var(--ui-surface);color:var(--ui-text);font-family:var(--ui-font);font-size:var(--kit-text-sm);line-height:1.5;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
h1,h2,h3{font-weight:var(--kit-font-bold);letter-spacing:0}
svg{display:block;flex-shrink:0}
.ic{display:block}
.illustration{width:100%;height:auto;color:var(--ui-text-2)}
.embed{display:block;min-width:0}
.top{height:80px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);padding:var(--kit-space-3) var(--kit-space-4);display:flex;align-items:center;justify-content:space-between;gap:var(--kit-space-3)}
.brand{display:flex;align-items:center;gap:var(--kit-space-3);min-width:0}
.avatar{width:44px;height:44px;border-radius:var(--ui-radius-full);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);display:flex;align-items:center;justify-content:center;font-weight:var(--kit-font-bold);font-size:var(--kit-text-md);flex-shrink:0}
.location{display:flex;align-items:center;gap:var(--kit-space-1);font-size:var(--kit-text-xs);color:var(--ui-text-3)}
.brand-name{font-size:var(--kit-text-lg);font-weight:var(--kit-font-bold);line-height:1.4}
.actions{display:flex;gap:var(--kit-space-2)}
.iconbtn{position:relative;width:36px;height:36px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-full);display:flex;align-items:center;justify-content:center;color:var(--ui-text-2);background:var(--ui-bg)}
.count{position:absolute;top:-4px;right:-4px;min-width:18px;height:18px;padding:0 var(--kit-space-1);display:flex;align-items:center;justify-content:center;border-radius:var(--ui-radius-full);background:var(--ui-danger);color:var(--ui-on-primary);font-size:var(--kit-text-xs);line-height:1;font-weight:var(--kit-font-medium)}
.stack>*{flex-shrink:0}
.stack{display:flex;flex-direction:column;gap:var(--kit-space-4);padding:var(--kit-space-4);flex:1;min-width:0}
.search{height:48px;display:flex;align-items:center;gap:var(--kit-space-3);padding:0 var(--kit-space-4);background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);color:var(--ui-text-3)}
.search span{flex:1;min-width:0;white-space:nowrap}
.chips{display:flex;gap:var(--kit-space-2);flex-wrap:nowrap}
.chip,.tag,.eyebrow{display:inline-flex;align-items:center;justify-content:center;gap:var(--kit-space-1);border-radius:var(--ui-radius-full);font-size:var(--kit-text-xs);font-weight:var(--kit-font-medium);white-space:nowrap}
.chip{padding:var(--kit-space-1) var(--kit-space-3);border:1px solid var(--ui-border);background:var(--ui-bg);color:var(--ui-text-2)}
.chip.selected{background:var(--ui-primary);border-color:var(--ui-primary);color:var(--ui-on-primary)}
.tag,.eyebrow{padding:var(--kit-space-1) var(--kit-space-2);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);align-self:flex-start}
.section{display:flex;align-items:center;justify-content:space-between;gap:var(--kit-space-2)}
.section h2{display:flex;align-items:center;gap:var(--kit-space-2);font-size:var(--kit-text-md);line-height:1.5}
.stack>.section{margin-top:var(--kit-space-2);margin-bottom:calc(-1 * var(--kit-space-1))}
.more{display:flex;align-items:center;color:var(--ui-text-3);font-size:var(--kit-text-xs)}
.media{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;gap:var(--kit-space-2);padding:var(--kit-space-3) var(--kit-space-4);background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.media-copy{display:flex;flex-direction:column;gap:var(--kit-space-2);align-items:flex-start}
.media h3,.delivery h3{font-size:var(--kit-text-md);line-height:1.5}
.media p,.muted{font-size:var(--kit-text-xs);color:var(--ui-text-3);line-height:1.6}
.bottom{height:80px;background:var(--ui-bg);border-top:1px solid var(--ui-border);padding:var(--kit-space-2) var(--kit-space-2) var(--kit-space-3);display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:auto}
.tab{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:var(--kit-space-1);font-size:var(--kit-text-xs);color:var(--ui-text-3)}
.tabicon{width:64px;height:32px;display:flex;align-items:center;justify-content:center;border-radius:var(--ui-radius-full)}
.tab.active{color:var(--ui-primary);font-weight:var(--kit-font-bold)}
.tab.active .tabicon{background:var(--ui-primary-soft);color:var(--kit-secondary-fg)}
.delivery{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:var(--kit-space-4);display:flex;flex-direction:column;gap:var(--kit-space-3)}
.delivery-art{width:100%;max-width:280px;margin:0 auto}
.delivery .muted{font-size:var(--kit-text-sm);margin-top:var(--kit-space-2)}
.delivery-actions{display:flex;gap:var(--kit-space-2);flex-wrap:wrap;margin-top:auto}
.btn-primary,.btn-secondary{min-height:36px;padding:var(--kit-space-1) var(--kit-space-3);border-radius:var(--ui-radius-sm);display:inline-flex;align-items:center;justify-content:center;gap:var(--kit-space-1);font-size:var(--kit-text-sm);font-weight:var(--kit-font-medium);white-space:nowrap}
.btn-primary{background:var(--ui-primary);color:var(--ui-on-primary);border:1px solid var(--ui-primary)}
.dark .btn-primary,.dark .chip.selected{color:var(--ui-bg)}
.btn-secondary{background:var(--ui-bg);color:var(--ui-text-2);border:1px solid var(--ui-border)}
.app{width:390px;display:flex;flex-direction:column;background:var(--ui-surface);color:var(--ui-text)}
.end{text-align:center;color:var(--ui-text-3);font-size:var(--kit-text-xs);padding:var(--kit-space-1) 0}
"""

webcss = """
body{width:1440px}
.webnav{height:80px;padding:0 calc(var(--kit-space-4) * 4);background:var(--ui-bg);border-bottom:1px solid var(--ui-border);display:flex;align-items:center;justify-content:space-between;gap:calc(var(--kit-space-4)*2)}
.logo{width:40px;height:40px;border-radius:var(--ui-radius-md);background:var(--ui-primary);color:var(--ui-on-primary);display:flex;align-items:center;justify-content:center}
.weblogo{font-size:var(--kit-text-lg);font-weight:var(--kit-font-bold)}
.webmenu{display:flex;gap:calc(var(--kit-space-4)*2);color:var(--ui-text-2);font-weight:var(--kit-font-medium)}
.webmenu .on{color:var(--ui-primary);font-weight:var(--kit-font-bold)}
.container{padding:calc(var(--kit-space-4)*2) calc(var(--kit-space-4)*4);display:flex;flex-direction:column;gap:calc(var(--kit-space-4)*2)}
.intro{display:flex;align-items:flex-end;justify-content:space-between;gap:var(--kit-space-4)}
.intro h1{font-size:calc(var(--kit-text-lg) + var(--kit-space-3));line-height:1.35;margin:var(--kit-space-2) 0}
.intro p{color:var(--ui-text-2);font-size:var(--kit-text-md)}
.intro-side{display:flex;gap:var(--kit-space-2)}
.screens{display:flex;justify-content:space-between;align-items:stretch;gap:calc(var(--kit-space-4)*2)}
.screen-col{width:390px;display:flex;flex-direction:column;gap:var(--kit-space-3)}
.screen-label{display:flex;justify-content:space-between;align-items:center;padding:0 var(--kit-space-1)}
.screen-label>div{display:flex;align-items:center;gap:var(--kit-space-2)}
.num{font-size:var(--kit-text-xs);font-weight:var(--kit-font-bold);color:var(--ui-primary)}
.theme-label{font-size:var(--kit-text-xs);color:var(--ui-text-3)}
.phone{flex:1;border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);overflow:hidden;width:390px}
.desktop{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:calc(var(--kit-space-4)*2);display:flex;flex-direction:column;gap:calc(var(--kit-space-4)*1.5)}
.desktop-head{display:flex;justify-content:space-between;align-items:center;gap:var(--kit-space-4)}
.desktop h2.big{font-size:calc(var(--kit-text-lg) + var(--kit-space-1));}
.desktop-head p{color:var(--ui-text-3);margin-top:var(--kit-space-1)}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:calc(var(--kit-space-4)*1.5);align-items:start}
.desktop-dark{background:var(--ui-bg);color:var(--ui-text);border-color:var(--ui-border)}
.dark .grid3{align-items:start}
.footer{display:flex;justify-content:space-between;align-items:center;color:var(--ui-text-3);font-size:var(--kit-text-xs);padding-top:var(--kit-space-4);border-top:1px solid var(--ui-border)}
"""


def ic(name, style="line", size=24):
    return icon(name, style, size)

def C(prefix, dark=False, state_index=0):
    n=f"{prefix}_modern_app_360xauto"
    soup=get_soup(n)
    css="\n".join(t.get_text() for t in soup.select("style"))
    theme=soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
    assert theme is not None,n
    block=theme.select(".block")[state_index]
    root=[c for c in block.find_all(recursive=False) if "cap" not in (c.get("class") or [])][0]
    root["data-root"]=""
    extra=""
    if prefix=="list_horizontal-cards":
        extra=".h-card{flex:1 1 0;min-width:0}[data-root]{padding:12px!important}.h-track{gap:8px}.h-body{padding:8px}.h-title{white-space:normal;overflow:visible;text-overflow:clip;text-wrap:balance;line-break:strict}.h-thumb svg{max-width:100%} "
    if prefix=="input_search-suggest":
        extra+="[data-root]{padding:12px!important}.chips-wrap{gap:6px}.chips{gap:4px}.chip{padding:2px 6px}"
    if prefix=="card_inbox-digest":
        extra+=".digest-item{display:grid;grid-template-columns:auto minmax(0,1fr) auto;column-gap:8px;row-gap:2px}.digest-item>.dot{grid-column:1;grid-row:1}.digest-item>.item-body{display:contents}.digest-item .item-top{grid-column:2;grid-row:1}.digest-item>.item-act{grid-column:3;grid-row:1}.digest-item .item-desc{grid-column:2/4;grid-row:2;white-space:normal}"
    return wrap(n,root,css,dark,extra)

def art(kind):
    return illus(f"illustration_{kind}_line_app_360x270")

def top(dark=False,title="日日安好"):
    use("nav_top-app-bar-small_modern_app_360x64")
    use("badge_count_modern_app_24x16")
    time="20:30" if dark else "08:30"
    sub="晚安，林先生 · 放松结束这一天" if dark else "早上好，林先生 · 祝今天顺利"
    return f"""<div class="status"><span>{time}</span><span class="status-right">{ic('moon' if dark else 'sun','line',14)}{'夜间模式' if dark else '白天模式'}</span></div>
<header class="top" data-asset="nav_top-app-bar-small_modern_app_360x64">
<div class="brand"><span class="avatar" data-asset="{use('avatar_group-initials_modern_app_200x40')['name']}">林</span><div><div class="brand-name">{title}</div><div class="location">{ic('map-pin','line',13)}杭州 · 12 月 31 日</div></div></div>
<div class="actions"><span class="iconbtn" aria-label="客服">{ic('headset','line',20)}</span><span class="iconbtn" aria-label="消息">{ic('bell-ring','line',20)}<b class="count" data-asset="badge_count_modern_app_24x16">3</b></span></div>
</header>"""

def bottom(active=0):
    use("nav_bottom-nav-4_modern_app_360x80")
    tabs=[("首页","home"),("待办","list-todo"),("消息","inbox"),("我的","user")]
    h=""
    for j,(label,name) in enumerate(tabs):
        st="fill" if j==active else "line"
        if f"icon_{name}_{st}_both_24" not in A: st="line"
        h+=f'<div class="tab{" active" if j==active else ""}"><span class="tabicon">{ic(name,st,22)}</span><span>{label}</span></div>'
    return f'<nav class="bottom" data-asset="nav_bottom-nav-4_modern_app_360x80">{h}</nav>'

def welcome(dark=False):
    return f"""<section class="media welcome">
<div class="media-copy"><span class="tag">{ic('moon' if dark else 'sun','line',13)}{'晚间问候' if dark else '晨间问候'}</span>
<h3>{'今晚，留给自己' if dark else '新的一天，从容开始'}</h3>
<p>{'完成今日打卡后，听听音乐或和朋友玩一局游戏。' if dark else '把账单、待办和生活服务放在一起，轻松安排今天。'}</p>
<span class="more">开始我的一天{ic('chevron-right','line',15)}</span></div>
<div class="art">{art('app-home-welcome')}</div></section>"""

def checkin():
    return f"""<section class="media">
<div class="art">{art('daily-checkin-done')}</div>
<div class="media-copy"><span class="tag">{ic('trophy','line',13)}连续签到</span>
<h3>今日签到已完成</h3>
<p>坚持让小习惯变成成就，明天继续领取签到积分。</p>
<span class="more">查看签到记录{ic('chevron-right','line',15)}</span></div></section>"""

def empty():
    return f"""<section class="media">
<div class="media-copy"><span class="tag">{ic('bell-ring','line',13)}消息中心</span>
<h3>暂时没有新通知</h3>
<p>其他消息分类已全部读完，有新动态时会在这里提醒你。</p></div>
<div class="art">{art('empty-notifications')}</div></section>"""

def section(title,icon_name):
    return f'<div class="section"><h2>{ic(icon_name,"line",20)}{title}</h2></div>'

PAIRS=[("headset","客服"),("crown","会员"),("bell-ring","提醒"),("list-todo","待办"),("receipt","账单"),("trophy","成就"),("sun","晴天"),("moon","夜间"),("smile","心情"),("umbrella","雨伞"),("alarm-clock","闹钟"),("piggy-bank","储蓄"),("gamepad-2","游戏")]

def iconboard():
    h=""
    for name,label in PAIRS:
        h+=f'<div class="icon-tile"><div class="pair">{ic(name,"line",24)}{ic(name,"fill",24)}</div><strong>{label}</strong><span>{name}</span></div>'
    return h

def leisure():
    items=[("smile","记录心情"),("piggy-bank","储蓄目标"),("gamepad-2","休闲游戏"),("crown","会员权益"),("trophy","我的成就"),("moon","夜间阅读")]
    return '<div class="leisure" data-asset="'+use("nav_quick-actions_modern_app_360xauto")["name"]+'">'+''.join(
        f'<div><span>{ic(n,"fill" if i%2==0 else "line",22)}</span>{label}</div>' for i,(n,label) in enumerate(items))+'</div>'

EXTRA_CSS = """
body{width:390px}
.status{height:32px;padding:0 20px;display:flex;align-items:center;justify-content:space-between;background:var(--ui-bg);color:var(--ui-text);font-size:12px;font-weight:500}
.status-right{display:flex;align-items:center;gap:6px;color:var(--ui-text-2)}
.top{height:76px;padding:12px 16px}
.app .stack{padding:16px;gap:16px}
.stack{min-width:0}
.welcome{background:var(--ui-primary-soft);border-color:var(--ui-primary-soft)}
.welcome .tag{background:var(--ui-bg)}
.welcome p{color:var(--ui-text-2)}
.media .art{min-width:0}
.illustration{display:block;width:100%;height:auto;color:var(--ui-text-2)}
.dark .illustration{color:var(--ui-text-2)}
.ic{display:block;flex-shrink:0}
.dark .count{color:var(--ui-on-primary)}
.leisure{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:4px;padding:16px 8px;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.leisure>div{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:12px;color:var(--ui-text-2);white-space:nowrap}
.leisure span{width:36px;height:36px;display:flex;align-items:center;justify-content:center;border-radius:var(--ui-radius-md);background:var(--ui-surface);color:var(--ui-primary)}
.web .container{gap:32px}
.hero{display:flex;align-items:center;justify-content:space-between;padding:32px 40px;background:var(--ui-primary-soft);border:1px solid var(--ui-primary-soft);border-radius:var(--ui-radius-lg);gap:32px}
.hero h1{font-size:36px;line-height:1.3;margin:12px 0}
.hero p{font-size:16px;color:var(--ui-text-2)}
.hero .tag{background:var(--ui-bg)}
.stats{display:flex;gap:12px;margin-top:20px}
.stat{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:10px 16px;min-width:120px}
.stat b{display:block;font-size:20px;line-height:1.3;color:var(--ui-text)}
.stat span{font-size:12px;color:var(--ui-text-3)}
.hero>.art{width:260px;flex:none}
.screens{display:grid;grid-template-columns:390px 390px minmax(0,1fr);justify-content:initial;align-items:stretch;gap:24px}
.side{display:flex;flex-direction:column;gap:24px;min-width:0;padding-top:33px}
.panel{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:20px;display:flex;flex-direction:column;gap:16px;min-width:0}
.panel.grow{flex:1;justify-content:flex-start}
.panel-hd{display:flex;justify-content:space-between;align-items:center;gap:8px}
.panel-hd p,.sub{font-size:12px;color:var(--ui-text-3);margin-top:2px}
.side-icons{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;flex:1;align-content:start}
.icon-tile{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:14px 4px;background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);min-width:0}
.pair{display:flex;align-items:center;justify-content:center;gap:16px;height:32px;margin-bottom:4px;color:var(--ui-primary)}
.icon-tile strong{font-size:13px;color:var(--ui-text);font-weight:500}
.icon-tile>span{font-size:11px;color:var(--ui-text-3)}
.feature{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;background:var(--ui-surface);border-radius:var(--ui-radius-md);padding:16px}
.feature .art{width:280px;max-width:100%}
.board-title{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:16px}
.board-title h2{font-size:22px;line-height:1.35}
.board-title p{color:var(--ui-text-3);margin-top:4px}
.grid3 .asset{display:flex;flex-direction:column;gap:8px;min-width:0}
.code{font:400 11px/16px var(--ui-font-mono);color:var(--ui-text-3);overflow-wrap:anywhere}
.dark .code{color:var(--ui-text-3)}
.icon-grid{display:flex;flex-wrap:wrap;gap:12px}.icon-grid .icon-tile{flex:1 1 calc((100% - 72px)/7);min-width:120px}
.darkpanel.dark{background:var(--ui-bg);color:var(--ui-text)}
.icon-grid .icon-tile{padding:16px 4px}
.qa{display:flex;gap:12px;align-items:center}
"""

def document(title,body,width):
    templates="\n".join(v[1] for v in STYLE_IDS.values())
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width={width}, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../../00-tokens/tokens.css">
<style>{CSS}
{webcss}
{EXTRA_CSS}
body{{width:{width}px}}
</style>
</head>
<body class="{'web' if width==1440 else 'mobile'}">
{templates}
{body}
{HYDRATE_JS}
</body>
</html>
"""


EXTRA_CSS += """
.col{display:flex;flex-direction:column;gap:24px;min-width:0}
.card-title{font-size:16px;line-height:1.5}
.state-label{font-size:12px;font-weight:500;color:var(--ui-text-3);margin-bottom:8px}
.desktop-dark .col{min-width:0}
"""

page="app"
app=f"""<div class="app">
{top()}
<main class="stack">
{C('input_search-suggest')}
{welcome()}
{leisure()}
{C('card_member-assets')}
{C('card_lifestyle-shortcuts')}
{C('card_bill-todo-summary')}
{checkin()}
{C('list_horizontal-cards')}
{C('card_inbox-digest')}
{empty()}
{section('账户与服务保障','shield-check')}
{C('list_service-status-compact')}
{C('list_api-keys-compact')}
<p class="end">日日安好 · 今天的生活，安排得刚刚好。</p>
</main>
{bottom()}
</div>"""
(OUT/"home_app_390.html").write_text(document("日日安好 · App 首页（390px）",app,390),encoding="utf-8")

page="web"
def phone(num,title,content,dark=False,active=0):
    theme="暗色" if dark else "亮色"
    return f"""<div class="screen-col">
<div class="screen-label"><div><span class="num">{num}</span><strong>{title}</strong></div><span class="theme-label">{theme}</span></div>
<article class="app phone{' dark' if dark else ''}">
{top(dark)}
<div class="stack">{content}</div>
{bottom(active)}
</article></div>"""

p1=phone("01","晨间首页",f"""
{C('input_search-suggest')}
{welcome()}
{C('card_member-assets')}
{C('card_lifestyle-shortcuts')}
{C('list_horizontal-cards')}
""")
p2=phone("02","晚间日常",f"""
{C('input_search-suggest',True)}
{welcome(True)}
{C('card_bill-todo-summary',True)}
{checkin()}
{C('card_inbox-digest',True)}
""",dark=True,active=1)

def labeled(n,content):
    return f'<div class="asset">{content}<div class="code">{n}</div></div>'

def gallery(prefix,dark=False):
    return labeled(prefix+"_modern_app_360xauto",C(prefix,dark))

use("nav_top-bar_modern_web_auto")
total=len(A)
web=f"""<header class="webnav" data-asset="nav_top-bar_modern_web_auto">
<div class="brand"><span class="logo">{ic('sun','fill',24)}</span><span class="weblogo">日日安好 <span style="font-weight:400;color:var(--ui-text-3)">DailyWell</span></span></div>
<nav class="webmenu"><span class="on">首页</span><span>生活服务</span><span>账单待办</span><span>账户安全</span></nav>
<div class="actions"><span class="iconbtn">{ic('headset','line',20)}</span><span class="iconbtn">{ic('bell-ring','line',20)}</span><span class="avatar" style="width:36px;height:36px">林</span></div>
</header>
<main class="container">
<section class="hero">
<div><span class="tag">App 首页 · 2026-12-31_r3 · 第十三期</span>
<h1>照顾好每一天的生活小事</h1>
<p>从晨间问候到晚间复盘，会员权益、生活服务与账单待办在亮色和暗色界面中保持一致。</p>
<div class="stats"><div class="stat"><b>{total}</b><span>素材库现有素材</span></div><div class="stat"><b>26</b><span>本轮新增图标</span></div><div class="stat"><b>8</b><span>本轮新增组件</span></div><div class="stat"><b>3</b><span>本轮新增插画</span></div></div>
</div>
<div class="art">{art('app-home-welcome')}</div>
</section>

<section class="screens">
{p1}{p2}
<aside class="side">
<div class="panel">
<div class="panel-hd"><div><h2 class="card-title">消息空状态</h2><p>illustration_empty-notifications</p></div>{ic('bell-ring','line',22)}</div>
<div class="feature"><div class="art">{art('empty-notifications')}</div><h3>暂时没有新通知</h3><p class="sub">所有消息都已读完，安心休息。</p></div>
</div>
<div class="panel">
<div class="panel-hd"><div><h2 class="card-title">签到完成反馈</h2><p>illustration_daily-checkin-done</p></div>{ic('trophy','line',22)}</div>
<div class="feature"><div class="art">{art('daily-checkin-done')}</div><h3>今日签到已完成</h3><p class="sub">坚持小习惯，积累每日成就。</p></div>
</div>
<div class="panel grow">
<div class="panel-hd"><h2 class="card-title">生活灵感入口</h2><span class="sub">Line / Fill</span></div>
<div class="side-icons">{''.join(f'<div class="icon-tile"><div class="pair">{ic(n,"line",24)}{ic(n,"fill",24)}</div><strong>{label}</strong></div>' for n,label in PAIRS[6:12])}</div>
</div>
</aside>
</section>

<section class="desktop">
<div class="desktop-head"><div><h2 class="big">精选组件与插画</h2><p>通知、签到与移动端服务监控，附本轮其他首页内容。</p></div><span class="tag">亮色展示</span></div>
<div class="grid3">
<div class="col">{gallery('card_inbox-digest')}{gallery('list_service-status-compact')}</div>
<div class="col">{gallery('card_bill-todo-summary')}
<div class="panel feature-panel"><div class="feature"><div class="art">{art('daily-checkin-done')}</div><h3>每日签到完成</h3><p class="sub">连续坚持，积累每日成就。</p></div><div class="code">illustration_daily-checkin-done_line_app_360x270</div></div>
</div>
<div class="col">{gallery('list_api-keys-compact')}
{empty()}
</div>
</div>
</section>

<section class="desktop dark darkpanel">
<div class="desktop-head"><div><h2 class="big">暗色组件与交互状态</h2><p>会员资产、生活服务与内容推荐的暗色呈现，以及悬停、按下和禁用状态。</p></div><span class="tag">{ic('moon','line',14)}暗色展示</span></div>
<div class="grid3">
<div class="col">{gallery('card_member-assets',True)}
<div><div class="state-label">悬停 Hover</div>{C('input_search-suggest',True,1)}</div></div>
<div class="col">{gallery('card_lifestyle-shortcuts',True)}{gallery('list_horizontal-cards',True)}</div>
<div class="col">{gallery('list_service-status-compact',True)}{gallery('list_api-keys-compact',True)}</div>
</div>
</section>

<section class="desktop">
<div class="desktop-head"><div><h2 class="big">本轮新增图标 · 线性与面性</h2><p>13 组共 26 个生活场景图标；每组左侧为线性图标，右侧为面性图标。</p></div><span class="tag">24 × 24 · currentColor</span></div>
<div class="icon-grid">{iconboard()}</div>
</section>

<section class="desktop">
<div class="desktop-head"><div><h2 class="big">交互状态对照</h2><p>同一组件在悬停、按下与禁用状态下均使用设计令牌。</p></div></div>
<div class="grid3">
<div><div class="state-label">悬停 Hover</div>{C('card_lifestyle-shortcuts',False,1)}</div>
<div><div class="state-label">按下 Pressed</div>{C('card_lifestyle-shortcuts',False,2)}</div>
<div><div class="state-label">禁用 Disabled</div>{C('card_lifestyle-shortcuts',False,3)}</div>
</div>
</section>
<footer class="footer"><span>日日安好 DailyWell · UI 素材库组合展示页 · 2026-12-31_r3</span><span>页面内容均为示例数据</span></footer>
</main>
"""

(OUT/"home_web_1440.html").write_text(document("日日安好 · App 首页亮暗对照（1440px）",web,1440),encoding="utf-8")
Path("/tmp/showcase_r3_used.json").write_text(json.dumps(used,ensure_ascii=False,indent=2))
print({k:len(v) for k,v in used.items()})
