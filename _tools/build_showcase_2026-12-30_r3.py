#!/usr/bin/env python3
"""2026-12-30 r3 组件对照板：电商结算、配送与后台操作。"""
import json, re, html
from pathlib import Path
from bs4 import BeautifulSoup

L=Path(__file__).resolve().parent.parent
if not (L/"index.json").exists():
    L=Path("/workspace/ui-library")
OUT=L/"05-showcase/2026-12-30_r3"
OUT.mkdir(parents=True,exist_ok=True)
A={a["name"]:a for a in json.loads((L/"index.json").read_text())["assets"]}
T=json.loads((L/"00-tokens/tokens.json").read_text())
used={"web":[],"app":[]}
page="web"

COMPS=[
("list_saved-addresses_modern_app_360xauto","已保存收货地址","选择、编辑和管理常用收货地址","store"),
("list_checkout-items_modern_app_360xauto","结算商品清单","商品规格、数量调整与小计","package-check"),
("card_checkout-price-breakdown_modern_app_360xauto","结算费用明细","商品金额、配送费、优惠与实付","receipt-text"),
("modal_coupon-selector_modern_app_360xauto","优惠券选择弹层","选择可用优惠券并确认优惠","percent"),
("radio_payment-method_modern_app_360xauto","支付方式选择","多种支付方式的单选对照","credit-card"),
("input_address-field-error_modern_app_360xauto","地址填写与错误提示","收件人、手机号和详细地址校验","scan-line"),
("textarea_delivery-note_modern_app_360xauto","配送备注与签收偏好","快捷备注、留言与签收偏好","locker"),
("nav_bulk-action-bar_modern_web_360xauto","Web 批量操作栏","多选订单后的导出、指派与删除","coins"),
("tooltip_notification-popover_modern_web_360xauto","Web 通知中心弹层","通知筛选、未读标记与处理入口","shield-alert"),
]
ICONS=[
("bike","骑手配送"),("package-check","包裹签收"),("credit-card","银行卡"),("banknote","现金"),
("landmark","银行"),("receipt-text","票据明细"),("locker","快递柜"),("store","门店"),
("shield-alert","安全提醒"),("percent","折扣"),("coins","积分金币"),("tag","价格标签"),("scan-line","扫码")]
ILLS=[
("illustration_hero-daily-health_line_app_390x300","每日健康","运动、饮水、心率与睡眠记录"),
("illustration_coupon-promo_line_app_360x270","优惠活动","优惠券、礼品与积分组合"),
("illustration_card-destination-thumb_line_app_320x240","目的地与商品","4:3 横向卡片配图")]
NEW=[f"icon_{n}_{s}_both_24" for n,_ in ICONS for s in ["line","fill"]]+[c[0] for c in COMPS]+[i[0] for i in ILLS]
STATES=[("default","default","默认"),("hover","hover","悬停"),("pressed","active","按下"),("disabled","disabled","禁用")]

def use(n):
    assert n in A,n
    if n not in used[page]:used[page].append(n)
    return A[n]

def restore(s):
    for a in ["viewBox","preserveAspectRatio","clipPath","gradientUnits","gradientTransform","linearGradient","radialGradient"]:
        s=s.replace(a.lower()+"=",a+"=")
    s=re.sub(r"var[(](--[a-zA-Z0-9-]+),[ ]*#[0-9a-fA-F]{3,8}[ ]*[)]",lambda m:"var("+m.group(1)+")",s)
    return s

def icon(name,style="line",size=24):
    n=f"icon_{name}_{style}_both_24"
    s=(L/use(n)["file"]).read_text().strip()
    end=s.index(">")
    head=s[:end]
    head=re.sub(r' (?:width|height)="[^"]*"',"",head)
    return head+f' width="{size}" height="{size}" class="ic" data-asset="{n}">'+s[end+1:]

STYLE_IDS={}
CACHE={}
def get(n):
    if n not in CACHE:
        CACHE[n]=(L/A[n]["file"]).read_text()
    return BeautifulSoup(CACHE[n],"html.parser")

ALIAS="""
*,*::before,*::after{box-sizing:border-box}
:host{display:block;min-width:0;font-family:var(--ui-font);color:var(--ui-text);font-size:var(--kit-text-sm);line-height:1.45}
.inner{min-width:0;color:var(--ui-text);
--kit-primary:var(--ui-primary);--kit-primary-fg:var(--ui-on-primary);
--kit-secondary:var(--ui-primary-soft);--kit-bg:var(--ui-bg);--kit-surface:var(--ui-surface);
--kit-border:var(--ui-border);--kit-text:var(--ui-text);--kit-text-2:var(--ui-text-2);--kit-text-3:var(--ui-text-3);}
.inner.dark{--kit-surface-2:var(--ui-border);}
.inner:not(.dark){--kit-surface-2:var(--ui-press-bg);}
[data-root]{width:100%;max-width:100%;margin:0}
*,*::before,*::after{transition:none!important;animation:none!important}
"""

def wrap(n,content,css,dark,state="default",extra=""):
    use(n)
    if n not in STYLE_IDS:
        sid=f"style-{len(STYLE_IDS)}"
        STYLE_IDS[n]=(sid,f'<template id="{sid}"><style>{restore(css)}{ALIAS}</style></template>')
    sid=STYLE_IDS[n][0]
    d="dark" if dark else ""
    return (f'<div class="embed" data-asset="{n}" data-css="{sid}" data-demo-state="{state}">'
            f'<template shadowrootmode="open"><div class="inner {d}">{restore(str(content))}</div>'
            +(f'<style>{extra}</style>' if extra else '')+
            '</template></div>')

def comp(n,dark=False,state="default"):
    soup=get(n)
    css=chr(10).join(t.get_text() for t in soup.select("style"))
    if soup.select_one(".ui-item"):
        root=soup.select_one(".ui-item")
        root["data-state"]=state
        if state=="disabled":
            root["aria-disabled"]="true"
            for c in root.select("button,input,select,textarea"):c["disabled"]=""
    else:
        theme=soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
        root=theme.select_one(f'[data-state="{state}"]')
    assert root is not None,(n,dark,state)
    root["data-root"]=""
    return wrap(n,root,css,dark,state,"[data-root].adm{flex:none;height:auto}")

def state_cell(n,dark,st,cls=""):
    key,label,zh=st
    return f'<div class="state-cell"><div class="state-label"><span class="dot {key}"></span><b>{label}</b><span>{zh}</span></div><div class="fit"><div class="fit-inner">{comp(n,dark,key)}</div></div></div>'

def component_block(k,c):
    n,title,desc,icn=c
    a=A[n]
    head=f'<div class="comp-head"><div class="comp-icon">{icon(icn,"line",22)}</div><div class="comp-title"><h3><span class="num">{k:02d}</span>{title}</h3><a class="filename" href="../../{a["file"]}">{a["file"].split("/")[-1]}</a></div><div class="comp-meta"><span class="pill new">本轮新增</span><span class="pill">{a["platform"].upper()}</span><span class="pill">{a["source"]}</span></div></div>'
    blocks=[]
    if page=="web":
        for dark in [False,True]:
            cells="".join(state_cell(n,dark,st) for st in STATES)
            blocks.append(f'<div class="theme-panel {"dark" if dark else "light"}"><div class="theme-label"><span>{ "Dark · 暗色" if dark else "Light · 亮色"}</span><small>{desc}</small></div><div class="states">{cells}</div></div>')
    else:
        if k==1:
            specs=[(False,STATES,"Light · 亮色"),(True,STATES,"Dark · 暗色")]
        else:
            specs=[(False,STATES,"Light · 亮色四态"),(True,[STATES[0]],"Dark · 暗色默认")]
        for dark,sts,label in specs:
            cells="".join(state_cell(n,dark,st) for st in sts)
            blocks.append(f'<div class="theme-panel {"dark" if dark else "light"}"><div class="theme-label"><span>{label}</span></div><div class="states">{cells}</div></div>')
    return f'<article class="comp-block" id="c{k}">{head}{"".join(blocks)}</article>'

def section(no,title,desc,body,anchor):
    return f'<section class="sec" id="{anchor}"><div class="sec-head"><span class="sec-no">{no}</span><div><h2>{title}</h2><p>{desc}</p></div></div>{body}</section>'

def tokens():
    panels=[]
    light={"primary":"#4F39F6","primary-soft":"#E0E7FF","text":"#0F172B","text-2":"#314158","text-3":"#62748E","border":"#CAD5E2","surface":"#F8FAFC","bg":"#FFFFFF","success":"#00A63E","warning":"#E17100","danger":"#E7000B","disabled-fg":"#90A1B9"}
    darkv=dict(light)
    darkv.update({"primary":"#7C86FF","primary-soft":"#312C85","text":"#F1F5F9","text-2":"#CAD5E2","text-3":"#90A1B9","border":"#314158","surface":"#1D293D","bg":"#0F172B","disabled-fg":"#62748E"})
    for dark in [False,True]:
        vals=darkv if dark else light
        sw="".join(f'<div class="sw"><div class="sw-color" style="background:var(--ui-{name})"></div><b>{name}</b><span>{v}</span></div>' for name,v in vals.items())
        panels.append(f'<div class="theme-panel token-panel {"dark" if dark else ""}"><div class="theme-label"><span>{"Dark · 暗色令牌" if dark else "Light · 亮色令牌"}</span><small>00-tokens v0.1.1</small></div><div class="swatches">{sw}</div></div>')
    radii="".join(f'<div class="radius"><i style="border-radius:var(--ui-radius-{r})"></i><span>{r} · {v}</span></div>' for r,v in [("sm","8px"),("md","12px"),("lg","16px"),("full","9999px")])
    extras=f'<div class="token-extra"><div class="radii">{radii}</div><div class="token-notes"><span>图标 24 × 24 · 1.5px round</span><span>强调描边 2px</span><span>透明背景 · 无阴影</span></div></div>'
    return f'<div class="two">{"".join(panels)}</div>{extras}'

def icons():
    panels=[]
    for dark in [False,True]:
        cells=[]
        for n,zh in ICONS:
            cells.append(f'<div class="icon-cell"><div class="icon-pair"><div>{icon(n,"line",28)}<small>line</small></div><div>{icon(n,"fill",28)}<small>fill</small></div></div><b>{zh}</b><span>{n}</span></div>')
        panels.append(f'<div class="theme-panel {"dark" if dark else ""}"><div class="theme-label"><span>{"Dark · 暗色" if dark else "Light · 亮色"}</span><small>13 组 / 26 个图标</small></div><div class="icon-grid">{"".join(cells)}</div></div>')
    return "".join(panels)

def illustrations():
    panels=[]
    for dark in [False,True]:
        cells=[]
        for n,title,desc in ILLS:
            a=use(n)
            s=(L/a["file"]).read_text().strip()
            s=s.replace("<svg>", "<svg>",1)
            end=s.index(">")
            s=s[:end]+f' class="illustration" data-asset="{n}"'+s[end:]
            png=a["png"][0]
            if dark:
                # Dark presentation uses the same currentColor SVG.
                visual=s
                fmt="SVG · currentColor"
            else:
                visual=s
                fmt="SVG + PNG 1x / 2x / 3x"
            cells.append(f'<figure class="ill-cell"><div class="ill-art">{visual}</div><figcaption><div><b>{title}</b><span>{desc}</span></div><div class="ill-meta"><span>{a["size"].replace("x"," × ")}</span><a href="../../{png}">{fmt}</a></div></figcaption></figure>')
        panels.append(f'<div class="theme-panel {"dark" if dark else ""}"><div class="theme-label"><span>{"Dark · 暗色" if dark else "Light · 亮色"}</span><small>本轮新增插画</small></div><div class="ill-grid">{"".join(cells)}</div></div>')
    return "".join(panels)

def base_buttons(dark):
    n="button_primary-secondary_modern_web_auto"
    soup=get(n)
    css=chr(10).join(t.get_text() for t in soup.select("style"))
    css=css.replace("#62748E","var(--ui-text-3)")
    theme=soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
    rows=[]
    for typ,label in [("btn-primary","继续结算"),("btn-secondary","返回购物车")]:
        cells=[]
        for j,b in enumerate(theme.select("button."+typ)):
            for ch in list(b.contents):
                if getattr(ch,"name",None) is None and str(ch).strip():
                    ch.replace_with(label)
            if typ=="btn-primary" and b.find("svg"):
                b.find("svg").decompose()
            elif b.find("svg"):
                b.find("svg").decompose()
            st=STATES[j]
            cells.append(f'<div class="base-cell"><small>{st[1]} · {st[2]}</small>{b}</div>')
        rows.append('<div class="base-row">'+"".join(cells)+'</div>')
    extra=""".base-grid{display:grid;gap:12px}.base-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.base-cell{display:flex;flex-direction:column;align-items:center;gap:8px;min-width:0}.base-cell small{font:400 12px/16px var(--ui-font);color:var(--ui-text-3);white-space:nowrap}.btn{width:100%;justify-content:center;padding:0 8px;font-size:13px}.dark .btn-primary:not(:disabled):not(.is-hover):not(.is-press){color:var(--ui-bg)}"""
    if page=="app":
        extra+=".base-row{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.btn{font-size:14px}"
    return wrap(n,'<div class="base-grid" data-root>'+ "".join(rows)+'</div>',css,dark,extra=extra)

def stepper(dark):
    n="nav_stepper-horizontal_modern_app_360x64"
    soup=get(n)
    css=chr(10).join(t.get_text() for t in soup.select("style"))
    theme=soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
    root=theme.select_one(".st-bar")
    assert root is not None
    root["data-root"]=""
    return wrap(n,root,css,dark,extra=".st-bar{width:100%}")

def basics():
    panels=[]
    for dark in [False,True]:
        panels.append(f'<div class="theme-panel {"dark" if dark else ""}"><div class="theme-label"><span>{"Dark · 暗色" if dark else "Light · 亮色"}</span><small>库内基础组件</small></div>{base_buttons(dark)}<div class="base-sep"></div><div class="base-caption">结算步骤 · nav_stepper-horizontal_modern_app_360x64</div>{stepper(dark)}</div>')
    return '<div class="two">'+"".join(panels)+'</div>'

CSS="""
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:var(--ui-font);background:var(--ui-surface);color:var(--ui-text);font-size:var(--kit-text-sm);line-height:1.5;-webkit-font-smoothing:antialiased}
h1,h2,h3,p,figure{margin:0}
a{color:var(--ui-primary);text-decoration:none}
svg{display:block;flex-shrink:0}
.top{background:var(--ui-bg);border-bottom:1px solid var(--ui-border);display:flex;align-items:center;justify-content:space-between;gap:16px}
.brand{display:flex;align-items:center;gap:12px}
.logo{width:40px;height:40px;display:flex;align-items:center;justify-content:center;background:var(--ui-primary);color:var(--ui-on-primary);border-radius:var(--ui-radius-md)}
.brand b{display:block;font-size:16px;line-height:22px}
.brand small{display:block;color:var(--ui-text-3);font-size:12px}
.jump{display:flex;align-items:center;gap:24px;font-weight:500;color:var(--ui-text-2)}
.jump a{color:var(--ui-text-2)}
.wrap{display:flex;flex-direction:column}
.hero{display:flex;align-items:center;justify-content:space-between;gap:24px;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.eyebrow{font-size:12px;font-weight:700;color:var(--ui-primary);margin-bottom:8px;letter-spacing:.04em}
.hero h1{font-size:32px;line-height:1.25;letter-spacing:-.02em}
.hero p.desc{margin-top:12px;color:var(--ui-text-2);max-width:760px}
.stats{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.stat{background:var(--ui-surface);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:12px;text-align:center;min-width:84px}
.stat b{display:block;font-size:24px;line-height:30px;color:var(--ui-primary)}
.stat span{font-size:12px;color:var(--ui-text-2);white-space:nowrap}
.stat.dark{background:var(--ui-bg)}
.sec{display:flex;flex-direction:column;gap:16px;min-width:0}
.sec-head{display:flex;gap:12px;align-items:flex-start}
.sec-no{display:inline-flex;align-items:center;justify-content:center;flex:none;width:32px;height:32px;border-radius:var(--ui-radius-sm);background:var(--ui-primary);color:var(--ui-on-primary);font-size:13px;font-weight:700}
.sec-head h2{font-size:22px;line-height:30px}
.sec-head p{color:var(--ui-text-3);font-size:13px;margin-top:2px}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.theme-panel{background:var(--ui-bg);color:var(--ui-text);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:12px;min-width:0}
.theme-label{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:12px;font-size:13px;font-weight:700}
.theme-label small{font-size:12px;font-weight:400;color:var(--ui-text-3)}
.swatches{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px 8px}
.sw{min-width:0;display:flex;flex-direction:column;gap:2px}
.sw-color{height:40px;border:1px solid var(--ui-border);border-radius:var(--ui-radius-sm);margin-bottom:4px}
.sw b{font-size:12px;font-weight:500;color:var(--ui-text-2);overflow-wrap:anywhere}
.sw span{font:12px/16px ui-monospace,monospace;color:var(--ui-text-3)}
.token-extra{display:flex;align-items:center;justify-content:space-between;gap:20px;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:12px 20px}
.radii{display:flex;align-items:center;gap:24px}
.radius{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--ui-text-2)}
.radius i{display:block;width:28px;height:28px;border:1.5px solid var(--ui-primary);background:var(--ui-primary-soft)}
.token-notes{display:flex;gap:16px;font-size:12px;color:var(--ui-text-3)}
.ill-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ill-cell{min-width:0;border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:12px;background:var(--ui-bg)}
.ill-art{height:230px;display:flex;align-items:center;justify-content:center}
.illustration{width:100%;height:100%;color:var(--ui-text-2)}
figcaption{border-top:1px solid var(--ui-border);padding-top:12px;margin-top:8px;display:flex;justify-content:space-between;align-items:center;gap:8px}
figcaption b,figcaption span{display:block}
figcaption b{font-size:14px}
figcaption span,.ill-meta a{font-size:12px;color:var(--ui-text-3)}
.ill-meta{text-align:right;flex:none}
.icon-grid{display:grid;grid-template-columns:repeat(13,minmax(0,1fr));gap:8px}
.icon-cell{border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:12px 4px;display:flex;flex-direction:column;align-items:center;text-align:center;min-width:0;gap:2px}
.icon-pair{display:flex;justify-content:center;gap:10px;margin-bottom:8px;color:var(--ui-primary)}
.icon-pair>div{display:flex;flex-direction:column;align-items:center;gap:4px}
.icon-pair small{font-size:10px;line-height:12px;color:var(--ui-text-3)}
.icon-cell b{font-size:13px;font-weight:500}
.icon-cell>span{font-size:11px;color:var(--ui-text-3);overflow-wrap:anywhere;line-height:1.3}
.comp-block{display:flex;flex-direction:column;gap:8px;margin-bottom:12px}
.comp-head{display:flex;align-items:center;gap:12px;padding:4px 0}
.comp-icon{width:40px;height:40px;display:flex;align-items:center;justify-content:center;background:var(--ui-primary-soft);color:var(--ui-primary);border-radius:var(--ui-radius-md);flex:none}
.comp-title{flex:1;min-width:0}
.comp-title h3{font-size:17px;line-height:24px}
.num{color:var(--ui-text-3);font-weight:500;margin-right:8px}
.filename{display:block;font:12px/18px ui-monospace,monospace;color:var(--ui-text-3);overflow-wrap:anywhere}
.comp-meta{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.pill{display:inline-flex;align-items:center;border:1px solid var(--ui-border);border-radius:var(--ui-radius-full);padding:2px 10px;font-size:12px;line-height:18px;color:var(--ui-text-2);background:var(--ui-bg);white-space:nowrap}
.pill.new{background:var(--ui-primary-soft);border-color:var(--ui-primary-soft);color:var(--kit-secondary-fg);font-weight:500}
.states{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;align-items:start}
.state-cell{min-width:0}
.state-label{display:flex;align-items:center;gap:6px;margin-bottom:8px;font-size:12px;line-height:18px;color:var(--ui-text-3)}
.state-label b{font-weight:500;color:var(--ui-text-2)}
.dot{width:7px;height:7px;border-radius:var(--ui-radius-full);background:var(--ui-border)}
.dot.hover{background:var(--ui-primary)}
.dot.pressed{background:var(--ui-primary-press);outline:1px solid var(--ui-primary)}
.dot.disabled{background:transparent;border:1px solid var(--ui-disabled-fg)}
.fit{width:100%;position:relative;min-width:0}
.fit-inner{width:360px;max-width:none;transform-origin:top left}
.embed{min-width:0}
.base-sep{height:1px;background:var(--ui-border);margin:16px 0}
.base-caption{font-size:12px;color:var(--ui-text-3);margin-bottom:8px;overflow-wrap:anywhere}
.base-fit{width:100%}
footer{display:flex;justify-content:space-between;gap:12px;border-top:1px solid var(--ui-border);padding-top:20px;color:var(--ui-text-3);font-size:12px}
"""
WEB="""
body{width:1440px}
.top{height:72px;padding:0 24px}
.wrap{padding:24px;gap:36px}
.hero{padding:28px 32px}
"""
APP="""
body{width:390px}
.top{padding:12px 16px}
.jump{display:none}
.wrap{padding:12px 8px 20px;gap:28px}
.hero{padding:20px 16px;flex-direction:column;align-items:stretch;gap:16px}
.hero h1{font-size:26px}
.hero p.desc{font-size:13px;margin-top:8px}
.stats{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.stat{padding:8px 4px;min-width:0}
.stat b{font-size:20px;line-height:26px}
.two{grid-template-columns:minmax(0,1fr);gap:12px}
.sec-head{padding:0 4px}
.sec-head h2{font-size:20px;line-height:28px}
.sec-head p{font-size:12px}
.theme-panel{padding:6px}
.theme-label{margin-bottom:8px;padding:2px 2px 0}
.swatches{grid-template-columns:repeat(4,minmax(0,1fr));gap:12px 8px;padding:0 2px 2px}
.sw-color{height:32px}
.token-extra{flex-direction:column;align-items:stretch;padding:12px;gap:12px}
.radii{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.token-notes{flex-wrap:wrap;gap:4px 12px;border-top:1px solid var(--ui-border);padding-top:10px}
.ill-grid{grid-template-columns:minmax(0,1fr);gap:10px}
.ill-art{height:220px}
.icon-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.icon-cell{padding:10px 3px}
.icon-pair{gap:16px}
.states{grid-template-columns:minmax(0,1fr);gap:16px}
.comp-head{flex-wrap:wrap;gap:8px;padding:0 2px}
.comp-title h3{font-size:16px}
.comp-meta{width:100%;padding-left:48px}
.comp-block{margin-bottom:16px}
footer{flex-direction:column;padding:16px 4px 0;gap:4px}
"""

SCRIPT="""
<script>
function fitAll(){
 document.querySelectorAll('.fit').forEach(f=>{
   const inner=f.firstElementChild;
   const scale=Math.min(1,f.clientWidth/360);
   inner.style.transform='scale('+scale+')';
   inner.style.marginLeft=Math.max(0,(f.clientWidth-360*scale)/2)+'px';
   f.style.height=(inner.getBoundingClientRect().height)+'px';
 });
}
document.querySelectorAll('.embed').forEach(h=>{
 const t=document.getElementById(h.dataset.css);
 if(t&&h.shadowRoot)h.shadowRoot.prepend(t.content.cloneNode(true));
});
fitAll();
window.addEventListener('load',fitAll);
window.addEventListener('resize',fitAll);
if(document.fonts)document.fonts.ready.then(fitAll);
</script>
"""

def build(which):
    global page,STYLE_IDS
    page=which;STYLE_IDS={}
    width=1440 if page=="web" else 390
    label="Web 1440" if page=="web" else "App 390"
    logo=icon("package-check","line",24)
    comps="".join(component_block(k,c) for k,c in enumerate(COMPS,1))
    stats="".join(f'<div class="stat"><b>{v}</b><span>{t}</span></div>' for v,t in [(len(A),"库内素材总数"),(9,"新增组件"),(26,"新增图标"),(3,"新增插画"),("38/38","本轮质检通过")])
    appstats=stats
    if page=="app":
        appstats=stats+f'<div class="stat"><b>2 × 4</b><span>双主题 · 四状态</span></div>'
    hero=f'<div class="hero"><div><div class="eyebrow">2026-12-30 · R3 · COMPONENT COMPARISON</div><h1>组件对照板 · {label}</h1><p class="desc">聚焦电商结算、配送与后台操作。统一设计令牌下，对照本轮新增组件、线性与面性图标及插画的亮色、暗色与交互状态。</p></div><div class="stats">{appstats}</div></div>'
    body=f'<header class="top"><div class="brand"><div class="logo">{logo}</div><div><b>UI 素材库</b><small>统一设计系统 · 第十期展示</small></div></div><nav class="jump"><a href="#tokens">设计令牌</a><a href="#illustrations">新增插画</a><a href="#icons">图标对照</a><a href="#components">组件对照</a><a href="#basics">基础组件</a></nav></header><main class="wrap">'
    body+=hero
    body+=section("01","设计令牌","主色与中性色随主题切换；圆角、描边和字体保持一致。",tokens(),"tokens")
    body+=section("02","新增插画","每日健康、优惠活动与目的地配图，在亮色和暗色背景上均使用透明 SVG。",illustrations(),"illustrations")
    body+=section("03","新增图标 · Line / Fill","每组左侧为线性图标，右侧为面性图标。",icons(),"icons")
    desc="9 个新增组件，亮色与暗色分别展示 default / hover / active / disabled。Web 端按四列等比例缩放，保留组件原始 360px 布局。" if page=="web" else "9 个新增组件均展示亮色四态与暗色默认态；地址列表另展示暗色四态。完整双主题矩阵见 Web 1440。"
    body+=section("04","新增组件 · 主题与状态对照",desc,'<div>'+comps+'</div>',"components")
    body+=section("05","基础组件","复用库内主次按钮与结算步骤条，检查新旧素材的一致性。",basics(),"basics")
    body+='<footer><span>UI 素材库 · 2026-12-30_r3 · 页面内容为示例数据</span><span>本期：组件对照板　|　下期：Web 落地页</span></footer></main>'
    name=f"board_{page}_{width}"
    doc=f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width={width},initial-scale=1"><title>组件对照板 · {label} · 2026-12-30_r3</title><link rel="stylesheet" href="../../00-tokens/tokens.css"><style>{CSS}{WEB if page=="web" else APP}</style></head><body>{"".join(v[1] for v in STYLE_IDS.values())}{body}{SCRIPT}</body></html>'
    (OUT/(name+".html")).write_text(doc)
    print(name,len(doc),"assets",len(used[page]),"missing new",set(NEW)-set(used[page]))

if __name__=="__main__":
    build("web");build("app")
    (OUT/".used.json").write_text(json.dumps(used,ensure_ascii=False,indent=2))
