#!/usr/bin/env python3
"""2026-12-30 r2 App 表单流程：极速达 · 订单配送与收货表单。"""
import json, re, copy
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

L = Path("/workspace/ui-library")
OUT = L / "05-showcase/2026-12-30_r2"
OUT.mkdir(parents=True, exist_ok=True)
A = {a["name"]: a for a in json.loads((L / "index.json").read_text())["assets"]}
used = {"app": [], "web": []}
page = "app"

def find(prefix):
    if prefix in A:
        return prefix
    m = [n for n in A if n.startswith(prefix + "_")]
    app = [n for n in m if A[n]["platform"] in ("app", "both")]
    if len(m) > 1 and app:
        m = app
    assert len(m) == 1, (prefix, m)
    return m[0]

def use(prefix):
    n = find(prefix)
    if n not in used[page]:
        used[page].append(n)
    return n

CASE = ["viewBox","preserveAspectRatio","gradientUnits","gradientTransform","clipPath","clipPathUnits",
        "linearGradient","radialGradient","patternUnits","patternContentUnits","patternTransform","maskUnits","stdDeviation"]

def restore(s):
    for attr in CASE:
        if attr == attr.lower():
            continue
        s = re.sub(r'\b' + attr.lower() + r'=', attr + '=', s)
        s = s.replace("<" + attr.lower(), "<" + attr).replace("</" + attr.lower(), "</" + attr)
    # 早期素材内联样式中的备用色值仅移除备用值，保留令牌变量。
    s = re.sub(r'var\((--[\w-]+),\s*#[0-9a-fA-F]{3,8}\s*\)', r'var(\1)', s)
    return s

def frag(s):
    return BeautifulSoup(s, "html.parser")

def svg(prefix, cls="ic", size=None):
    n = use(prefix)
    s = (L / A[n]["file"]).read_text().strip()
    def repl(m):
        t = re.sub(r'\s(?:width|height|class)="[^"]*"', "", m.group(0))
        extra = f' class="{cls}" data-asset="{n}"'
        if size:
            extra += f' width="{size}" height="{size}" aria-hidden="true"'
        return t[:-1] + extra + ">"
    return re.sub(r"<svg\b[^>]*>", repl, s, count=1)

def ic(name, style="line", size=20):
    return svg(f"icon_{name}_{style}_both_24", "ic", size)

def ill(name, cls="illustration"):
    m = [n for n in A if n.startswith(f"illustration_{name}_line_")]
    assert len(m) == 1, m
    return svg(m[0], cls)

def settext(root, selector, value):
    el = root.select_one(selector)
    assert el is not None, selector
    el.clear()
    el.append(value)
    return el

def replace_svg(root, selector, name, style="line", size=20, index=0):
    matches = root.select(selector)
    assert matches, selector
    old = matches[index]
    if old.name != "svg":
        children = old.find_all("svg", recursive=False)
        old = children[0] if children else old.find("svg")
    if old is None:
        raise AssertionError((selector, str(root)[:200]))
    new = frag(ic(name, style, size)).find("svg")
    if old.get("class"):
        new["class"] = old.get("class")
    old.replace_with(new)

def style_add(el, css):
    el["style"] = (el.get("style", "").rstrip(";") + ";" + css).lstrip(";")

def comp(prefix, fn=None, dark=False, extra="", state=None):
    n = use(prefix)
    soup = BeautifulSoup((L / A[n]["file"]).read_text(), "html.parser")
    css = "\n".join(t.get_text() for t in soup.select("style"))
    root = None
    if state and soup.select_one(".ui-item"):
        root = soup.select_one(".ui-item")
        root["data-state"] = state
        if state == "disabled":
            root["aria-disabled"] = "true"
            for c in root.select("button,input,select,textarea"):
                c["disabled"] = ""
    elif state:
        cssclass = {"hover":"is-hover","pressed":"is-press","disabled":"is-disabled"}[state]
        root = soup.select_one(".adm." + cssclass)
    if root is None:
        root = soup.select_one(".ui-item,.adm")
    if root is None:
        cap = soup.select_one(".cap")
        if cap:
            ch = [c for c in cap.parent.find_all(recursive=False) if c is not cap]
            if ch:
                root = ch[0]
    if root is None:
        root = soup.select_one("[data-component]")
    assert root is not None, n
    root["_root"] = ""
    del root["_root"]
    root["data-root"] = ""
    if fn:
        fn(root)
    base = """
*,*::before,*::after{box-sizing:border-box}
:host{display:block;min-width:0;font-family:var(--ui-font);color:var(--ui-text);font-size:var(--kit-text-sm);line-height:1.45}
 .embed-inner{min-width:0;color:var(--ui-text);
 --kit-primary:var(--ui-primary);--kit-primary-fg:var(--ui-on-primary);
 --kit-secondary:var(--ui-primary-soft);--kit-bg:var(--ui-bg);--kit-surface:var(--ui-surface);
 --kit-border:var(--ui-border);--kit-text:var(--ui-text);--kit-text-2:var(--ui-text-2);--kit-text-3:var(--ui-text-3);
}
[data-root]{width:100%;max-width:100%;margin:0}
[data-root].adm{flex:none}
.ui-item{background:var(--ui-bg)}
h2,h3,p,ul,ol{margin-top:0;margin-bottom:0}
button,input,select,textarea{font-family:var(--ui-font)}
"""
    return (f'<div class="embed" data-asset="{n}"><template shadowrootmode="open">'
            f'<style>{restore(css)}\n{base}\n{extra}</style>'
            f'<div class="embed-inner{" dark" if dark else ""}">{restore(str(root))}</div>'
            f'</template></div>')

CARD = "[data-root]{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:var(--kit-space-4)}"

def stepper(step=1, dark=False):
    labels = ["填写地址", "选择配送", "确认订单", "提交结果"]
    def edit(r):
        steps = r.select(".st-step")
        check = frag(ic("check", "line", 14)).find("svg")
        for i, st in enumerate(steps, 1):
            dot = st.select_one(".st-dot")
            dot.clear()
            if st.has_attr("aria-current"):
                del st["aria-current"]
            if i < step:
                st["class"] = ["st-step","is-done"]
                dot.append(copy.copy(check))
            elif i == step:
                st["class"] = ["st-step","is-active"]
                st["aria-current"] = "step"
                dot.append(str(i))
            else:
                st["class"] = ["st-step"]
                dot.append(str(i))
            settext(st, ".st-lbl", labels[i-1])
    return comp("nav_stepper-horizontal_modern_app_360x64", edit, dark,
                extra=".st-step{isolation:isolate;z-index:1}")

def actions(secondary, primary, dark=False, secondary_icon=None, primary_icon=None):
    def edit(r):
        settext(r, ".is-secondary span", secondary)
        settext(r, ".is-primary span", primary)
        if secondary_icon:
            replace_svg(r, ".is-secondary", secondary_icon[0], secondary_icon[1], 18)
        if primary_icon:
            replace_svg(r, ".is-primary", primary_icon[0], primary_icon[1], 18)
    return comp("nav_sticky-action-bar", edit, dark,
                extra=".ab-bar{border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:var(--kit-space-2) var(--kit-space-3)}"
                      ".ab-btn{white-space:nowrap;padding:0 var(--kit-space-2);font-size:var(--kit-text-sm)}"
                      ".ab-btn.is-secondary{flex:0 0 auto;min-width:104px;padding:0 var(--kit-space-3)}"
                      + (".dark .ab-btn.is-primary{color:var(--ui-bg)}" if dark else ""))

def top(title, dark=False, right="help-circle"):
    def edit(r):
        kids = r.find_all("div", recursive=False)
        kids[0].clear(); kids[0].append(frag(ic("arrow-left","line",22)))
        kids[1].clear(); kids[1].append(title)
        style_add(kids[1], "font-weight:var(--kit-font-bold);font-size:var(--kit-text-md)")
        rights = kids[2].find_all("div", recursive=False)
        rights[0].clear(); rights[0].append(frag(ic("history","line",20)))
        rights[1].clear(); rights[1].append(frag(ic(right,"line",20)))
    return comp("nav_top-app-bar-small_modern_app_360x64", edit, dark,
                extra="[data-root]{height:56px!important;border-bottom:1px solid var(--ui-border)}"
                      "[data-root]>div:first-child,[data-root]>div:last-child>div{padding:8px!important;display:flex;align-items:center}")

def button(label, icon=None, style="line", filled=True, dark=False):
    def edit(r):
        r.clear()
        if icon:
            r.append(frag(ic(icon,style,18)))
        sp=BeautifulSoup("", "html.parser")
        r.append(label)
        r["role"]="button"
        r["tabindex"]="0"
    extra="[data-root]{gap:var(--kit-space-2);height:44px!important;padding:0 var(--kit-space-3)!important;white-space:nowrap}"
    if dark and filled:
        extra += "[data-root]{color:var(--ui-bg)!important}"
    return comp("button_filled_modern_app_160x40" if filled else "button_outlined_modern_app_160x40",edit,dark,extra)

def item(title, sub, icon, style="line", dark=False, trailing="chevron-right"):
    def edit(r):
        k=r.find_all("div",recursive=False)
        k[0].clear();k[0].append(frag(ic(icon,style,20)))
        k[0]["style"]=k[0]["style"]+";background:var(--ui-primary-soft);color:var(--kit-secondary-fg)"
        t=k[1].find_all("div",recursive=False)
        t[0].string=title;t[1].string=sub
        k[2].clear();k[2].append(frag(ic(trailing,"line",18)))
    return comp("list_item-2line",edit,dark,
                extra="[data-root]{height:auto!important;min-height:64px;padding-top:var(--kit-space-2)!important;padding-bottom:var(--kit-space-2)!important;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md)}"
                      "[data-root]>div:nth-child(2)>div:first-child{font-size:var(--kit-text-sm)!important;font-weight:var(--kit-font-medium)}"
                      "[data-root]>div:nth-child(2)>div:last-child{font-size:var(--kit-text-xs)!important;color:var(--ui-text-3)!important;margin-top:2px}")

def empty_address(dark=False):
    def edit(r):
        k=r.find_all("div",recursive=False)
        k[0].clear();k[0].append(frag(ill("empty-address")))
        k[0]["style"]="width:100%;display:flex;justify-content:center;color:var(--ui-text-2);margin-bottom:var(--kit-space-2)"
        k[1].string="还没有收货地址"
        k[2].string="添加收货地址后，即可查看附近门店并选择同城配送或标准快递。"
        k[3].clear();k[3].append(frag(ic("plus","line",18)))
        k[3].append("新增收货地址")
        k[3]["role"]="button";k[3]["tabindex"]="0"
        r["aria-label"]="收货地址空状态"
    extra="[data-root]{height:auto!important;padding:var(--kit-space-4)!important;background:var(--ui-bg)}" \
          ".illustration{width:200px;height:auto;display:block}" \
          + ("[data-root]>div:last-child{color:var(--ui-bg)!important}" if dark else "")
    return comp("card_empty-state_modern_app_360x300",edit,dark,extra)

def address(dark=False, error=False, state=None):
    def edit(r):
        replace_svg(r,".iconbox","map-pin-house","line",20)
        for i in range(3):
            replace_svg(r,".select-wrap","chevron-down","fill",16,i)
        vals=r.select("input")
        if error:
            vals[1]["value"]="138 0013"
            vals[2]["value"]="文三路 259 号"
            for v in vals[1:]:
                v["aria-invalid"]="true"
                style_add(v,"border-color:var(--ui-danger)")
            settext(r,".badge","待完善")
            r.select_one(".badge")["class"]=["badge","danger"]
        else:
            settext(r,".badge","默认地址")
            for p in r.select(".pill"):
                p["class"]=["pill","active"] if p.get_text(strip=True)=="家" else ["pill"]
        settext(r,".head .muted","杭州同城 · 省 / 市 / 区三级选择")
    return comp("input_shipping-address",edit,dark,
                extra=(".dark .btn-primary{color:var(--ui-bg)}" if dark else ""),state=state)

def delivery(dark=False, choice=1, state=None):
    def edit(r):
        for i,o in enumerate(r.select(".option")):
            o["role"]="radio";o["tabindex"]="0"
            o["aria-checked"]="true" if i==choice else "false"
            o["class"]=["option","selected"] if i==choice else ["option"]
            o.select_one(".radio-dot")["class"]=["radio-dot","checked"] if i==choice else ["radio-dot"]
            title=o.select_one(".opt-title")
            name=[("truck","line"),("flame","fill"),("package","line")][i]
            title.insert(0,frag(ic(name[0],name[1],16)))
        opts=r.select(".option")
        settext(opts[0],".opt-price","免运费")
        badge=opts[0].select_one(".badge")
        if choice!=0 and badge:
            # 保留推荐标记，避免与选中状态混淆
            pass
        settext(r,".head .muted","西湖门店发货 · 距离 2.8 km")
    return comp("radio_delivery-method",edit,dark,
                extra=".opt-title{display:flex;align-items:center;gap:6px;flex-wrap:wrap}"
                      ".opt-title svg{flex:none;color:var(--ui-primary)}",state=state)

def slots(dark=False, flash=True):
    def edit(r):
        settext(r,".ts-title","选择送达时段")
        settext(r,".ts-date","12月30日 周三")
        times=["10:00–11:00","11:00–12:00","12:00–13:00","13:00–14:00","14:00–15:00","15:00–16:00"] if not flash else \
              ["10:30","11:00","11:30","12:00","12:30","13:00"]
        statuses=["可配送","已选","余 3","可配送","已约满","余 2"]
        for b,t,s in zip(r.select(".ts-slot"),times,statuses):
            settext(b,".ts-time",t);settext(b,".ts-sub",s)
        r.select_one(".ts-slots")["aria-label"]="送达时段"
    return comp("input_time-slot-grid",edit,dark,extra=CARD+(".dark .ts-slot.is-selected,.dark .ts-slot.is-selected .ts-sub{color:var(--ui-bg)}" if dark else ""))

def weather(dark=False):
    def edit(r):
        settext(r,"h2","杭州 · 配送天气")
        settext(r,".head .muted","12 月 30 日 周三 · 今日配送正常")
        settext(r,".head .badge","空气优 32")
        replace_svg(r,".weather-left .iconbox","cloud-sun","fill",20)
        settext(r,".weather-bar>.badge","配送正常")
        data=[
          ("10:00 · 备货中","西湖门店正在拣货","生鲜与鲜花分开包装","门店"),
          ("11:00 – 12:00","预计骑手送达","文三路 259 号 · 需提前联系收件人","配送"),
          ("12月31日 12:00 前","次日达可选时段","若更改地址，送达时间将重新计算","备选")]
        for li,(t,title,desc,b) in zip(r.select(".tl-item"),data):
            settext(li,".tl-time",t);settext(li,".tl-title",title)
            settext(li,".tl-main .muted",desc);settext(li,":scope > .badge",b)
    return comp("card_weather-schedule",edit,dark)

def coupon(dark=False,state=None):
    def edit(r):
        replace_svg(r,".mc-icon","ticket-check","fill",28)
        settext(r,"[data-mc-sub]","已放入「我的卡包」，本单可立即抵扣")
        settext(r,"[data-mc-use]","本单使用")
    return comp("modal_coupon-claimed",edit,dark,state=state)

def summary(dark=False, flash=True):
    def edit(r):
        settext(r,"h3","订单金额摘要")
        settext(r,".adm-sub","西湖门店 · 3 件商品")
        settext(r,".adm-head .adm-badge","同城闪送" if flash else "次日达")
        tiles=r.select(".cs-tile")
        a,b=tiles
        fee=12 if flash else 0
        total=268+fee-30
        for tile,label,val,meta,icon in [
          (a,"商品金额","¥268","水果礼盒 2 件 · 鲜花 1 束",("shopping-bag","line")),
          (b,"应付金额",f"¥{total}",f"配送 ¥{fee} · 优惠 −¥30",("badge-percent","fill"))]:
            settext(tile,".cs-label",label);settext(tile,".cs-val",val);settext(tile,".cs-meta",meta)
            replace_svg(tile,".cs-top",icon[0],icon[1],18)
            track=tile.select_one(".cs-track")
            if track: track.decompose()
        a["aria-pressed"]="false";b["aria-pressed"]="true"
        r.select_one(".cs-grid")["aria-label"]="订单金额指标"
        settext(r,"[data-cs-note]",f"268 + {fee} − 30 = ¥{total}")
        settext(r,"[data-cs-action]","费用明细")
    return comp("card_compact-summary",edit,dark,extra=".cs-top svg{width:18px;height:18px;color:var(--ui-primary)}")

def consent(dark=False):
    def edit(r):
        t=r.select_one(".ca-text")
        t.clear()
        t.append(frag('我已阅读并同意 <a class="ca-link" href="#">《购买与配送协议》</a>和<a class="ca-link" href="#">《隐私政策》</a>，授权平台使用收货信息完成本次配送。'))
        r.select_one('[role="checkbox"]')["aria-label"]="同意购买与配送协议及隐私政策"
    return comp("checkbox_consent-agreement",edit,dark,
                extra=(".dark .ca-box.is-checked{color:var(--ui-bg)}" if dark else ""))

def comment(dark=False):
    def edit(r):
        chips=["请放门口","到楼下打电话","请勿按门铃"]
        for c,t in zip(r.select("[data-cm-chip]"),chips):
            c.string=t;c["data-cm-chip"]=t
        inp=r.select_one("input")
        inp["value"]="请送到家门口，谢谢"
        inp["placeholder"]="给骑手留言…"
        inp["aria-label"]="配送备注"
        settext(r,"[data-cm-count]",f"{len(inp['value'])}/200")
        replace_svg(r,".cm-field","message-square-plus","line",18)
    return comp("input_comment-bar",edit,dark)

def alert(dark=False,retry=False,state=None):
    def edit(r):
        if retry:
            settext(r,"h2","订单提交失败")
            settext(r,".head .muted","网络连接中断，已保留收货地址和配送选择")
            errs=["网络：连接超时，请稍后重试","订单：尚未生成，未扣款"]
            links=["重试","查看"]
            lis=r.select(".err-item")
            for li in lis[2:]:li.decompose()
            for li,e,l in zip(lis,errs,links):
                li.select_one(".err-left span:last-child").string=e
                settext(li,".err-link",l)
        settext(r,".btn-danger","") 
    # 单独重建重试按钮内容，保留按钮结构
    def full(r):
        if retry:
            edit(r)
        btn=r.select_one(".btn-danger")
        btn.clear();btn.append(frag(ic("rotate-ccw","line",16)))
        btn.append("重新提交订单" if retry else "重新提交")
    return comp("alert_form-error-retry",full,dark,state=state)

def failed(dark=False):
    return f'<div class="result-card danger">{ill("form-submit-failed")}<h3>提交未成功，已填写内容仍在</h3><p>你可以重新提交，或返回修改收货地址与配送方式。</p></div>'

def success(dark=False):
    return f'<div class="result-card">{ill("order-preparing")}<span class="tag success">{ic("check-circle","fill",14)}订单提交成功</span><h3>西湖门店正在为你备货</h3><p>订单号 JSD20261230001 · 预计今天 11:00–12:00 送达</p></div>'

def carousel(dark=False):
    def edit(r):
        settext(r,"[data-cbv-tag]","极速达同城")
        settext(r,"[data-cbv-title]","同城社区 · 邻里好物")
        settext(r,"[data-cbv-desc]","分享附近门店与收货体验。")
        settext(r,"[data-cbv-cta]","查看社区")
        slot=r.select_one(".cbv-slot");slot.clear()
        slot.append(frag(ill("hero-social-community")))
    return comp("card_carousel-banner-visual",edit,dark,extra=".cbv-slot{border-color:var(--ui-border);color:var(--ui-text-2)}")

def recommend(dark=False):
    def edit(r):
        settext(r,"h3","顺手再带点")
        settext(r,".adm-sub","与本单合并配送 · 同城门店")
        tabs=r.select("[data-hr-tab]")
        tabs[0].string="同城生鲜";tabs[1].string="居家好物"
        data=[("1","热卖","阳光橙 · 2kg","¥39.90 · 今日现摘","2.1k 人购买","加购"),
              ("2","满减","纯牛奶组合","¥29.90 · 冷链配送","1.5k 人购买","加购")]
        for i,p,t,s,m,b in data:
            settext(r,f"[data-hr-p{i}]",p);settext(r,f"[data-hr-t{i}]",t)
            settext(r,f"[data-hr-s{i}]",s);settext(r,f"[data-hr-m{i}]",m)
            settext(r,f'[data-hr-save="{int(i)-1}"]',b)
        for i,thumb in enumerate(r.select(".hr-thumb")):
            old=thumb.find("svg")
            old.replace_with(frag(ic(["shopping-bag","droplet"][i],"fill" if i==0 else "line",48)))
    return comp("card_horizontal-recommend",edit,dark,
                extra=".hr-thumb{color:var(--ui-primary)}.hr-thumb>svg{width:48px!important;height:48px!important;align-self:center;margin:auto}")

def orders(dark=False):
    def edit(r):
        settext(r,"h2","配送进度")
        rows=[
          ("JSD20261230001","备货中","西湖门店","我的家","水果礼盒等 3 件 · 今天 11:00–12:00"),
          ("JSD20261228018","已签收","滨江门店","公司","生活用品 1 件 · 12 月 28 日签收")]
        for b,(oid,st,fr,to,desc) in zip(r.select(".order-button"),rows):
            b["aria-label"]="查看运单 "+oid
            b.select_one(".order-id span").string=oid
            settext(b,".badge",st)
            spans=b.select(".route>span")
            spans[0].string=fr;spans[-1].string=to
            settext(b,".order-bottom > span",desc)
    return comp("list_order-card",edit,dark)

def saved_address(dark=False):
    return item("林知远　138****8000","杭州市西湖区文三路 259 号 2 号楼 803","map-pin-house","fill",dark,"pencil")

def schedule(dark=False):
    return item("今天 11:00 同城闪送","预计 11:00–12:00 · 配送费 ¥12.00","calendar-clock","line",dark,"pencil")

def section(label, title, content, dark=False, anchor=""):
    return f'<section class="flow{" dark" if dark else ""}" {f"id=\"{anchor}\"" if anchor else ""}><div class="flow-label"><span>{label}</span><strong>{title}</strong><em>{"暗色" if dark else "亮色"}</em></div><div class="flow-body">{content}</div></section>'

def phone(num,title,content,dark=False,screen=None):
    return f'''<article class="phone{" dark" if dark else ""}">
<div class="phone-caption"><div><span class="num">{num}</span><h2>{title}</h2></div><span class="mode">{"暗色" if dark else "亮色"}</span></div>
{top(screen or title,dark)}
<div class="phone-body">{content}</div></article>'''

ICON_LIST=[
 ("map-pin-house","fill","收货地址"),("calendar-clock","line","配送时间"),
 ("ticket-check","fill","优惠核销"),("rotate-ccw","line","重试提交"),
 ("badge-percent","fill","优惠折扣"),("cloud-sun","fill","配送天气"),
 ("message-square-plus","line","骑手留言"),("history","fill","历史地址"),
 ("send","fill","发送备注"),("compass","line","附近门店")]

def icon_strip(dark=False,all_icons=False):
    items=ICON_LIST
    cells="".join(f'<div class="icon-cell"><div>{ic(n,"line",24)}{ic(n,"fill",24)}</div><span>{label}</span></div>' for n,_,label in items)
    return f'<div class="icon-strip">{cells}</div>'

CSS="""
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:var(--ui-font);font-size:var(--kit-text-sm);line-height:1.5;color:var(--ui-text);background:var(--ui-surface);-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
a{color:var(--ui-primary);text-decoration:none}
svg{flex-shrink:0}
.ic{display:inline-block;vertical-align:middle}
.illustration{display:block;width:100%;height:auto}
.embed{min-width:0}
.brand{display:flex;align-items:center;gap:var(--kit-space-3)}
.logo{display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:var(--ui-radius-md);background:var(--ui-primary);color:var(--ui-on-primary);flex:none}
.brand h1{font-size:var(--kit-text-lg);line-height:1.3}
.brand p{font-size:var(--kit-text-xs);color:var(--ui-text-3)}
.tag{display:inline-flex;align-items:center;gap:var(--kit-space-1);padding:2px var(--kit-space-2);border:1px solid var(--ui-border);border-radius:var(--ui-radius-full);font-size:var(--kit-text-xs);font-weight:var(--kit-font-medium);color:var(--ui-text-2);background:var(--ui-bg);white-space:nowrap}
.tag.primary{background:var(--ui-primary-soft);border-color:var(--ui-primary-soft);color:var(--kit-secondary-fg)}
.tag.success{color:var(--ui-text);background:var(--ui-surface)}
.tag.success svg{color:var(--ui-success)}
.result-card{display:flex;flex-direction:column;align-items:center;text-align:center;gap:var(--kit-space-2);padding:var(--kit-space-4);background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.result-card .illustration{width:200px;color:var(--ui-text-2)}
.result-card h3{font-size:var(--kit-text-md);font-weight:var(--kit-font-bold)}
.result-card p{font-size:var(--kit-text-xs);color:var(--ui-text-3)}
.subhead{display:flex;align-items:center;justify-content:space-between;gap:var(--kit-space-2);font-size:var(--kit-text-sm);font-weight:var(--kit-font-bold)}
.subhead>span:first-child{display:flex;align-items:center;gap:6px}
.subhead .ic{color:var(--ui-primary)}
.subhead small{font-size:var(--kit-text-xs);color:var(--ui-text-3);font-weight:400}
.icon-strip{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:var(--kit-space-2)}
.icon-cell{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:var(--kit-space-2);padding:var(--kit-space-3) var(--kit-space-1);background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);min-width:0}
.icon-cell>div{display:flex;gap:var(--kit-space-2);color:var(--ui-primary)}
.icon-cell span{font-size:var(--kit-text-xs);color:var(--ui-text-2);white-space:nowrap}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:var(--kit-space-2)}
.footnote{text-align:center;color:var(--ui-text-3);font-size:var(--kit-text-xs);padding:var(--kit-space-4)}
"""

SCRIPT="""
<script>
document.querySelectorAll('.embed').forEach(host=>{
 const root=host.shadowRoot;if(!root)return;
 const dark=host.closest('.dark');
 if(dark)root.querySelector('.embed-inner').classList.add('dark');
 root.querySelectorAll('[role="radio"].option').forEach(o=>{
   const choose=()=>{
    if(o.closest('[data-state="disabled"]'))return;
    root.querySelectorAll('[role="radio"].option').forEach(x=>{
      const on=x===o;x.classList.toggle('selected',on);x.setAttribute('aria-checked',String(on));
      x.querySelector('.radio-dot').classList.toggle('checked',on);
    });
   };
   o.addEventListener('click',choose);
   o.addEventListener('keydown',e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();choose();}});
 });
 root.querySelectorAll('.ts-slot:not(:disabled)').forEach(b=>b.addEventListener('click',()=>{
   root.querySelectorAll('.ts-slot:not(:disabled)').forEach(x=>{
    const on=x===b;
    if(!on&&x.classList.contains('is-selected'))x.querySelector('.ts-sub').textContent='可配送';
    x.classList.toggle('is-selected',on);x.setAttribute('aria-pressed',String(on));
    if(on)x.querySelector('.ts-sub').textContent='已选';
   });
 }));
 root.querySelectorAll('[role="checkbox"]').forEach(b=>b.addEventListener('click',()=>{
   const on=b.getAttribute('aria-checked')!=='true';b.setAttribute('aria-checked',String(on));b.classList.toggle('is-checked',on);
 }));
});
</script>
"""

def document(title,body,width,css):
    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width={width},initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../../00-tokens/tokens.css">
<style>{CSS}{css}</style></head>
<body>{body}{SCRIPT}</body></html>
"""

# App：按用户操作顺序纵向展示完整流程
page="app"
app=f"""<div class="app">
<header class="app-head">
<div class="brand"><span class="logo">{ic('truck','fill',24)}</span><div><h1>极速达 · 订单配送</h1><p>订单确认与收货地址表单流程</p></div></div>
<div class="head-tags"><span class="tag primary">{ic('map-pin-house','line',14)}杭州 · 西湖区</span><span class="tag">{ic('cloud-sun','line',14)}14°C 多云转晴</span></div>
<nav class="jump" aria-label="流程导航"><a href="#empty">开始</a><a href="#address">地址</a><a href="#delivery">配送</a><a href="#confirm">确认</a><a href="#failed">重试</a><a href="#success">完成</a></nav>
</header>
<main>
{section("开始","选择收货地址",empty_address()+f'<div class="subhead"><span>{ic("history","line",16)}历史收货记录</span><small>仅供参考</small></div>'+item("从历史订单恢复地址","读取上次订单的收件人和收货地址","history","fill",trailing="rotate-ccw"),anchor="empty")}
{section("步骤 1","填写收货地址",stepper(1)+address()+actions("取消","下一步：选择配送"),anchor="address")}
{section("步骤 2","选择配送方式",stepper(2)+saved_address()+delivery()+slots()+weather()+actions("上一步","下一步：确认订单"),anchor="delivery")}
{section("步骤 3","领取优惠并确认订单",stepper(3,True)+coupon(True)+summary(True)+schedule(True)+f'<div class="subhead"><span>{ic("message-square-plus","line",16)}配送备注</span><small>选填</small></div>'+comment(True)+consent(True)+actions("上一步","提交订单 ¥250",True),True,anchor="confirm")}
{section("异常分支","提交失败与重试",failed()+alert(retry=True)+item("已保存的收货信息","地址、配送方式与优惠券均已保留","shield-check","line"),anchor="failed")}
{section("步骤 4","提交成功与配送进度",stepper(4)+success()+orders()+carousel()+recommend(),anchor="success")}
<section class="flow"><div class="flow-label"><span>素材</span><strong>本轮新增图标 · 线性与面性</strong></div><div class="flow-body">{icon_strip()}</div></section>
</main>
<footer class="footnote">极速达 · UI 素材库组合展示页<br>页面内容均为示例数据</footer>
</div>"""

APPCSS="""
body{width:390px}
.app{width:390px;min-height:100vh}
.app-head{padding:20px 16px 16px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);display:flex;flex-direction:column;gap:var(--kit-space-3)}
.head-tags{display:flex;gap:var(--kit-space-2)}
.jump{display:grid;grid-template-columns:repeat(6,1fr);gap:var(--kit-space-1)}
.jump a{text-align:center;padding:6px 0;border-radius:var(--ui-radius-sm);background:var(--ui-surface);color:var(--ui-text-2);font-size:var(--kit-text-xs);font-weight:var(--kit-font-medium)}
.flow{padding:20px 15px;background:var(--ui-surface);color:var(--ui-text);border-bottom:1px solid var(--ui-border)}
.flow.dark{background:var(--ui-bg)}
.flow-label{display:flex;align-items:center;gap:var(--kit-space-2);margin-bottom:var(--kit-space-3)}
.flow-label>span{padding:2px var(--kit-space-2);border-radius:var(--ui-radius-sm);background:var(--ui-primary);color:var(--ui-on-primary);font-size:var(--kit-text-xs);font-weight:var(--kit-font-bold)}
.dark .flow-label>span{color:var(--ui-bg)}
.flow-label strong{font-size:var(--kit-text-md)}
.flow-label em{margin-left:auto;font-style:normal;font-size:var(--kit-text-xs);color:var(--ui-text-3)}
.flow-body{display:flex;flex-direction:column;gap:var(--kit-space-3)}
.flow .icon-strip{grid-template-columns:repeat(5,minmax(0,1fr));gap:var(--kit-space-1)}
.flow .icon-cell>div{gap:var(--kit-space-1)}.flow .icon-cell svg{width:22px;height:22px}
"""
(OUT/"form_app_390.html").write_text(document("极速达 · 订单配送与收货表单（390px）",app,390,APPCSS))

page="web"
p1=phone("01","添加收货地址",stepper(1)+f'<div class="mini-empty">{ill("empty-address")}<div><h3>首次下单，请添加收货地址</h3><p>保存后可设为默认地址。</p></div></div>'+address()+actions("取消","下一步：选择配送"))
p2=phone("02","选择配送方式",stepper(2,True)+saved_address(True)+delivery(True)+slots(True)+item("杭州 14°C · 多云转晴","降水概率 10%，今日同城配送正常","cloud-sun","fill",True,"info")+actions("上一步","下一步：确认订单",True),True)
p3=phone("03","确认订单",stepper(3,True)+coupon(True)+summary(True)+schedule(True)+consent(True)+actions("上一步","提交订单 ¥250",True),True)

p4=phone("A","异常 · 提交失败重试",failed()+alert(retry=True)+item("已保存的收货信息","地址、配送方式与优惠券均已保留","shield-check","line"),False,"提交结果")
p5=phone("B","异常 · 地址校验",alert(True)+address(True,error=True)+actions("返回","重新检查",True),True,"修改收货地址")
p6=phone("04","提交成功",stepper(4,True)+success(True)+saved_address(True)+schedule(True)+item("优惠券已使用","全品类通用立减券 · 已抵扣 ¥30","ticket-check","fill",True)+actions("返回首页","查看配送进度",True,("home","line"),("truck","line")),True,"提交结果")

web=f"""<header class="web-head"><div class="web-inner">
<div class="brand"><span class="logo">{ic('truck','fill',24)}</span><div><h1>极速达</h1><p>同城配送与电商订单</p></div></div>
<nav class="web-nav"><a class="active" href="#flow">订单配送流程</a><a href="#exceptions">异常与结果</a><a href="#desktop">桌面确认视图</a><a href="#icons">图标素材</a></nav>
<div class="web-user"><span class="tag">{ic('map-pin-house','line',14)}杭州 · 西湖区</span><span class="avatar">林</span></div>
</div></header>
<main class="web-inner web-main">
<section class="overview">
<div class="overview-copy"><span class="tag primary">App 表单流程 · 2026-12-30</span><h2>订单配送与收货表单</h2><p>从添加收货地址、选择同城配送，到使用优惠券确认订单。下方以亮色和暗色展示完整步骤，以及提交失败后的重试分支。</p></div>
<div class="overview-steps">{stepper(2)}<div class="overview-meta"><span>{ic('calendar-clock','line',16)}今天 11:00 预计送达</span><span>{ic('badge-percent','line',16)}满 199 减 30</span><span>{ic('shield-check','line',16)}收货信息加密保护</span></div></div>
</section>

<section id="flow"><div class="section-title"><div><h2>下单流程</h2><p>填写地址 → 选择配送 → 确认订单</p></div><span class="tag">亮色 / 暗色</span></div>
<div class="screens">{p1}{p2}{p3}</div></section>

<section id="exceptions"><div class="section-title"><div><h2>异常分支与提交结果</h2><p>保留已填写信息，修正错误或重试后完成订单</p></div></div>
<div class="screens">{p4}{p5}{p6}</div></section>

<section id="desktop" class="desktop"><div class="section-title"><div><h2>桌面确认视图</h2><p>宽屏下并排查看天气、配送备注与同城推荐</p></div></div>
<div class="desktop-grid">
<div>{weather()}</div>
<div class="desktop-stack">{carousel()}{comment()}</div>
<div>{recommend()}</div>
</div></section>

<section id="icons"><div class="section-title"><div><h2>本轮新增图标</h2><p>每个图标左侧为线性样式，右侧为面性样式</p></div><span class="tag">24 × 24</span></div>
{icon_strip()}
</section>
<footer class="footnote">极速达 · UI 素材库组合展示页 · 页面内容均为示例数据</footer>
</main>"""

WEBCSS="""
body{width:1440px}
.web-inner{width:1344px;margin:0 auto}
.web-head{background:var(--ui-bg);border-bottom:1px solid var(--ui-border)}
.web-head .web-inner{height:76px;display:flex;align-items:center;justify-content:space-between}
.web-nav{display:flex;gap:32px;color:var(--ui-text-2)}
.web-nav a{color:var(--ui-text-2);font-weight:var(--kit-font-medium)}
.web-nav a.active{color:var(--ui-primary)}
.web-user{display:flex;align-items:center;gap:var(--kit-space-3)}
.avatar{width:36px;height:36px;border-radius:var(--ui-radius-full);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);display:flex;align-items:center;justify-content:center;font-weight:var(--kit-font-bold)}
.web-main{padding-top:32px;display:flex;flex-direction:column;gap:40px}
.overview{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center;padding:28px 32px;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.overview-copy{display:flex;flex-direction:column;align-items:flex-start;gap:var(--kit-space-3)}
.overview-copy h2{font-size:28px;line-height:1.3}
.overview-copy p{color:var(--ui-text-2)}
.overview-steps{display:flex;flex-direction:column;gap:var(--kit-space-4)}
.overview-meta{display:flex;justify-content:space-between;gap:var(--kit-space-3);color:var(--ui-text-2);font-size:var(--kit-text-xs)}
.overview-meta span{display:flex;align-items:center;gap:6px}
.overview-meta svg{color:var(--ui-primary)}
.section-title{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:var(--kit-space-4)}
.section-title h2{font-size:20px;line-height:1.4}
.section-title p{color:var(--ui-text-3);margin-top:2px}
.screens{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;align-items:stretch}
.phone{min-width:0;background:var(--ui-surface);color:var(--ui-text);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);overflow:hidden}
.phone.dark{background:var(--ui-bg)}
.phone-caption{display:flex;align-items:center;justify-content:space-between;padding:var(--kit-space-3) var(--kit-space-4);background:var(--ui-bg);border-bottom:1px solid var(--ui-border)}
.phone-caption>div{display:flex;align-items:center;gap:var(--kit-space-2)}
.phone-caption h2{font-size:var(--kit-text-md)}
.num{display:inline-flex;align-items:center;justify-content:center;min-width:28px;height:24px;padding:0 6px;border-radius:var(--ui-radius-sm);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);font-size:var(--kit-text-xs);font-weight:var(--kit-font-bold)}
.mode{display:flex;align-items:center;gap:var(--kit-space-1);font-size:var(--kit-text-xs);color:var(--ui-text-3)}
.phone-body{padding:16px 18px;display:flex;flex-direction:column;gap:var(--kit-space-3)}
.mini-empty{display:flex;align-items:center;gap:var(--kit-space-3);padding:var(--kit-space-2) var(--kit-space-3);background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.mini-empty .illustration{width:128px;flex:none;color:var(--ui-text-2)}
.mini-empty h3{font-size:var(--kit-text-sm);font-weight:var(--kit-font-bold);margin-bottom:var(--kit-space-1)}
.mini-empty p{font-size:var(--kit-text-xs);color:var(--ui-text-3)}
.desktop{padding:24px;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.desktop .section-title{margin-bottom:20px}
.desktop-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;align-items:start}
.desktop-stack{display:flex;flex-direction:column;gap:var(--kit-space-4)}
#icons .icon-strip{grid-template-columns:repeat(10,minmax(0,1fr))}
.footnote{padding:0 0 32px}
.web-main{gap:36px}
"""
(OUT/"form_web_1440.html").write_text(document("极速达 · 订单配送与收货表单总览（1440px）",web,1440,WEBCSS))
print(json.dumps(used,ensure_ascii=False))
print({k:len(v) for k,v in used.items()})
