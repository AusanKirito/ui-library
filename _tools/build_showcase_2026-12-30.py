#!/usr/bin/env python3
"""2026-12-30 App 首页展示页：城间日常 Cityday。"""
import json, re
from pathlib import Path
from bs4 import BeautifulSoup, Comment

L = Path("/workspace/ui-library")
OUT = L / "05-showcase/2026-12-30"
OUT.mkdir(parents=True, exist_ok=True)
A = {a["name"]: a for a in json.loads((L / "index.json").read_text())["assets"]}
used = {"app": [], "web": []}
page = "app"

def use(n):
    assert n in A, n
    if n not in used[page]:
        used[page].append(n)
    return A[n]

def find(prefix):
    m = [n for n in A if n.startswith(prefix + "_") and "_app_" in n]
    assert len(m) == 1, (prefix, m)
    return m[0]

def svg(n, cls="ic", size=None):
    s = (L / use(n)["file"]).read_text().strip()
    s = re.sub(r"<\?xml.*?\?>", "", s)
    def repl(m):
        t = m.group(0)
        t = re.sub(r'\s(?:width|height|class)="[^"]*"', "", t)
        extra = f' class="{cls}"'
        if size:
            extra += f' width="{size}" height="{size}"'
        return t[:-1] + extra + ">"
    return re.sub(r"<svg\b[^>]*>", repl, s, count=1)

def ic(name, style="line", size=24):
    return svg(f"icon_{name}_{style}_both_24", "ic", size)

def ill(which):
    names = {
        "city": "illustration_hero-city-travel_line_app_390x300",
        "media": "illustration_hero-media-player_line_app_390x300",
        "delivery": "illustration_delivery-issue_line_app_360x270",
    }
    return svg(names[which], "illustration")

def frag(s):
    return BeautifulSoup(s, "html.parser")

def comp(prefix, dark=False, variant=""):
    n = find(prefix)
    a = use(n)
    src = (L / a["file"]).read_text()
    soup = BeautifulSoup(src, "html.parser")
    css = "\n".join(t.get_text() for t in soup.select("style"))
    root = soup.select_one(".ui-item,.adm")
    extra = """
:host{display:block;min-width:0}
.embed-inner{min-width:0}
.ui-item,.adm{width:100%;max-width:none;background:var(--ui-bg);border-radius:var(--ui-radius-lg)}
.adm{font-family:var(--ui-font)}
.adm-foot{display:none}
.dark .ui-item .badge.active{background:var(--ui-primary-soft)}
"""
    if prefix == "nav_quick-actions":
        entries = [
            ("扫一扫", "qrcode", "fill"),
            ("火车票", "train-front", "fill"),
            ("公交车", "bus", "fill"),
            ("领优惠", "badge-percent", "line"),
            ("听播客", "podcast", "fill"),
            ("看电影", "film", "fill"),
            ("旅行笔记", "notebook-pen", "line"),
            ("同城好友", "users", "fill"),
        ]
        for b, (label, name, style) in zip(root.select(".quick"), entries):
            box = b.select_one(".iconbox")
            old = box.find("svg")
            old.replace_with(frag(ic(name, style)))
            count = box.select_one(".count")
            if count:
                count.decompose()
            b.select_one(".qlabel").string = label
        # 保留原组件中的提醒角标样式
        b = root.select(".quick")[3]
        b.select_one(".iconbox").append(frag('<span class="count" aria-label="1 条提醒">1</span>'))


    if prefix == "card_carousel-banner":
        media = variant == "media"
        slides = root.select(".slide")
        idx = 1 if media else 0
        art = slides[idx].select_one(".slide-art")
        art.clear()
        art.append(frag(ill("media" if media else "city")))
        for j, sl in enumerate(slides):
            if j == idx:
                if sl.has_attr("hidden"): del sl["hidden"]
            else:
                sl["hidden"] = ""
        for j, d in enumerate(root.select(".dot-button")):
            d["aria-current"] = "true" if j == idx else "false"
        root.select_one(".slide-number").string = f"{idx+1} / 3"
        root["style"] = "background:var(--ui-primary-soft)"
        extra += """
.ui-item{background:var(--ui-primary-soft)!important;border-color:var(--ui-primary-soft);color:var(--ui-text)}
.slide{flex-wrap:wrap;gap:var(--kit-space-3)}
.slide-art.iconbox{width:100%;height:auto;order:-1;border:0;border-radius:var(--ui-radius-md);background:transparent;color:var(--ui-text-2);padding:0}
.slide-art.iconbox svg{width:100%;max-width:264px;height:auto;aspect-ratio:390/300}
.slide-copy{width:100%;gap:var(--kit-space-2)}
.slide-title{font-size:calc(var(--kit-text-md) + var(--kit-space-1));line-height:1.4}
.ui-item .badge.active{background:var(--ui-bg);border-color:var(--ui-bg);color:var(--kit-secondary-fg)}
.carousel-controls{border-top-color:var(--ui-border);padding-top:var(--kit-space-3)}
.ui-item .control{background:var(--ui-bg)}
.ui-item .muted{color:var(--ui-text-2)}
.dot{background:var(--ui-text-3)}
.dot-button[aria-current="true"] .dot{background:var(--ui-primary)}
.dark .primary-action{color:var(--ui-bg)}
"""
        # 将文字与按钮改为横向排列，减少纵向长度
        cp = slides[idx].select_one(".slide-copy")
        title = cp.select_one(".slide-title")
        desc = cp.select_one("p")
        action = cp.select_one(".primary-action").parent
        text = soup.new_tag("div", attrs={"class": "copy-text"})
        badge = cp.select_one(".badge")
        badge.extract(); text.append(badge)
        title.extract(); text.append(title)
        desc.extract(); text.append(desc)
        cp.insert(0, text)
        extra += """
.slide-copy{display:flex;flex-direction:row;align-items:center;justify-content:space-between;gap:var(--kit-space-3)}
.copy-text{display:flex;flex-direction:column;align-items:flex-start;gap:var(--kit-space-1);min-width:0;flex:1}
.copy-text .slide-title{font-size:var(--kit-text-lg)}
"""
    if prefix == "card_daily-goal":
        root.select_one(".adm-sub").string = "2026 年 12 月 30 日 · 星期三"
    if prefix == "card_audio-player":
        extra += ".ui-item{border:0;border-radius:0}\n"
        cover = root.select_one(".cover")
        cover.clear()
        cover.append(frag(ic("podcast", "fill")))
    if prefix == "card_social-feed":
        root.select_one("time")["datetime"] = "2026-12-30T02:10:00+08:00"

    root_s = str(root)
    # html.parser 会把 SVG 的大小写敏感属性转成小写
    for attr in ["viewBox", "preserveAspectRatio", "gradientUnits", "gradientTransform", "clipPath", "clip-path"]:
        root_s = re.sub(r'\b' + attr.lower() + r'=', attr + '=', root_s)
    theme = " dark" if dark else ""
    return (
        f'<div class="embed" data-asset="{n}"><template shadowrootmode="open">'
        f'<style>{css}\n{extra}</style><div class="embed-inner{theme}">{root_s}</div>'
        f'</template></div>'
    )

def top(title="城间日常", sub=None):
    use("nav_top-app-bar-small_modern_app_360x64")
    use("badge_count_modern_app_24x16")
    return f"""<header class="top" data-asset="nav_top-app-bar-small_modern_app_360x64">
<div class="brand"><span class="avatar">林</span><div><div class="location">{ic('map-pin','line',14)}杭州 · 12 月 30 日</div><div class="brand-name">{title}</div></div></div>
<div class="actions"><span class="iconbtn" aria-label="分享">{ic('share-2','line',20)}</span><span class="iconbtn" aria-label="消息">{ic('bell','line',20)}<b class="count">2</b></span></div>
</header>"""

def bottom(active=0):
    use("nav_bottom-nav-4_modern_app_360x80")
    tabs = [("首页", "home"), ("探索", "search"), ("消息", "inbox"), ("我的", "user")]
    h = ""
    for j, (label, name) in enumerate(tabs):
        st = "fill" if j == active else "line"
        h += f'<div class="tab{" active" if j==active else ""}"><span class="tabicon">{ic(name,st,22)}</span><span>{label}</span></div>'
    return f'<nav class="bottom" data-asset="nav_bottom-nav-4_modern_app_360x80">{h}</nav>'

def search():
    use("input_search-bar_modern_app_360x48")
    return f'<div class="search" data-asset="input_search-bar_modern_app_360x48">{ic("search","line",20)}<span>搜索城市、路线、播客或好物</span>{ic("sliders","line",20)}</div>'

def chips():
    use("badge_filter-chips_modern_app_360x40")
    return '<div class="chips" data-asset="badge_filter-chips_modern_app_360x40">' + "".join(
        f'<span class="chip{" selected" if j==0 else ""}">{t}</span>'
        for j, t in enumerate(["推荐", "城市出行", "健康生活", "影音娱乐"])
    ) + "</div>"

def section(title, link="", icon=None):
    return f'<div class="section"><h2>{ic(icon,"line",20) if icon else ""}{title}</h2>' + (
        f'<span class="more">{link}{ic("chevron-right","line",16)}</span>' if link else ""
    ) + "</div>"

def media(dark=False):
    return f"""<div class="media-group"><section class="media">
<div class="media-copy"><span class="eyebrow">{ic('radio','line',16)}城市声音</span><h3>听声音，漫步城市</h3><p>通勤与周末，来听城市故事。</p></div>
<div class="media-art">{ill('media')}</div>
</section>
{comp('card_audio-player',dark)}</div>"""

def delivery():
    return f"""<section class="delivery">
<div class="section"><h2>物流服务提醒</h2><span class="tag">待处理</span></div>
<div class="delivery-art">{ill('delivery')}</div>
<div><h3>一件包裹暂未联系上收件人</h3><p class="muted">请确认收件地址或预约配送时间，<br>快递员会再次上门配送。</p></div>
<div class="delivery-actions"><span class="btn-primary">更新配送信息</span><span class="btn-secondary">{ic('phone','line',16)}联系快递员</span></div>
</section>"""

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

def document(title, body, width, css=""):
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width={width}, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../../00-tokens/tokens.css">
<style>{CSS}{css}</style>
</head>
<body>
{body}
</body>
</html>
"""

page = "app"
app = f"""<div class="app">
{top()}
<main class="stack">
{search()}
{chips()}
{comp('card_carousel-banner')}
{comp('nav_quick-actions')}
{comp('card_daily-goal')}
{comp('card_coupon')}
{section('边走边听','更多内容','podcast')}
{media()}
{section('生活数据','12 月月报','chart-column')}
{comp('chart_line')}
{comp('chart_donut')}
{comp('chart_bar')}
{comp('list_order-card')}
{comp('card_social-feed')}
{comp('card_notification-center')}
<p class="end">今天的城市日常，慢慢发现。</p>
</main>
{bottom()}
</div>"""
(OUT / "home_app_390.html").write_text(document("城间日常 · App 首页（390px）", app, 390, "body{width:390px}"))

page = "web"
use("nav_top-bar_modern_web_auto")

def phone(num, title, theme, content, dark=False, active=0, head="城间日常"):
    return f"""<div class="screen-col">
<div class="screen-label"><div><span class="num">{num}</span><strong>{title}</strong></div><span class="theme-label">{theme}</span></div>
<article class="app phone{' dark' if dark else ''}">
{top(head)}
<div class="stack">{content}</div>
{bottom(active)}
</article></div>"""

p1 = phone("01", "发现首页", "亮色", f"""
{search()}
{chips()}
{comp('card_carousel-banner')}
{comp('nav_quick-actions')}
{comp('card_coupon')}
""")
p2 = phone("02", "我的日常", "暗色", f"""
{media(True)}
{comp('card_daily-goal',True)}
{comp('chart_line',True)}
""", dark=True, active=3, head="我的日常")
p3 = phone("03", "同城与消息", "亮色", f"""
{comp('card_social-feed')}
{comp('card_notification-center')}
{comp('list_order-card')}
""", active=2, head="同城动态")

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

web = f"""<header class="webnav" data-asset="nav_top-bar_modern_web_auto">
<div class="brand"><span class="logo">{ic('train-front','fill',24)}</span><span class="weblogo">城间日常 <span style="font-weight:400;color:var(--ui-text-3)">Cityday</span></span></div>
<nav class="webmenu"><span class="on">首页</span><span>发现城市</span><span>我的日常</span><span>同城动态</span></nav>
<div class="actions"><span class="iconbtn">{ic('search','line',20)}</span><span class="iconbtn">{ic('bell','line',20)}</span><span class="avatar" style="width:36px;height:36px">林</span></div>
</header>
<main class="container">
<div class="intro"><div><span class="eyebrow">App 首页 · 2026-12-30</span><h1>把城市生活，装进每一天</h1><p>从周末出行、日常习惯到城市声音，手机与桌面共享同一份生活记录。</p></div>
<div class="intro-side"><span class="tag">{ic('map-pin','line',14)}杭州</span><span class="tag">三屏联动 · 亮色 / 暗色</span></div></div>
<section class="screens">{p1}{p2}{p3}</section>
<section class="desktop desktop-dark dark">
<div class="desktop-head"><div><h2 class="big">桌面伴生视图 · 本月回顾</h2><p>消费、学习与物流提醒，在宽屏上并排查看。</p></div><span class="tag">{ic('refresh','line',14)}已与手机同步</span></div>
<div class="grid3">{comp('chart_donut',True)}{comp('chart_bar',True)}{delivery()}</div>
</section>
<footer class="footer"><span>城间日常 Cityday · UI 素材库组合展示页</span><span>页面内容均为示例数据</span></footer>
</main>"""

# 上述服务区在较宽布局中重排，避免单张卡片显得突兀
webcss += """
.service-grid{display:grid;grid-template-columns:1fr 1fr;gap:calc(var(--kit-space-4)*2);align-items:stretch}
.service-info{display:flex;flex-direction:column;justify-content:center;gap:var(--kit-space-4)}
.service-row{display:flex;align-items:center;gap:var(--kit-space-4);padding:var(--kit-space-4);background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);color:var(--ui-primary)}
.service-row h3{font-size:var(--kit-text-md);color:var(--ui-text)}
.service-row p{color:var(--ui-text-3);margin-top:var(--kit-space-1)}
"""

(OUT / "home_web_1440.html").write_text(document("城间日常 · App 首页多屏展示（1440px）", web, 1440, webcss))
print({k: len(v) for k, v in used.items()})
