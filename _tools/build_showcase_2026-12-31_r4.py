#!/usr/bin/env python3
"""2026-12-31_r4 App 表单流程（第十四期）：安行预约 · 实名认证与服务预约。"""
import json, re, copy
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

L = Path("/workspace/ui-library")
OUT = L / "05-showcase/2026-12-31_r4"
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



def F(prefix, dark=False, state=0):
    n=use(prefix+"_modern_app_360xauto")
    soup=BeautifulSoup((L/A[n]["file"]).read_text(encoding="utf-8"),"html.parser")
    css="\n".join(t.get_text() for t in soup.select("style"))
    theme=soup.select_one(".theme.dark" if dark else ".theme:not(.dark)")
    assert theme is not None,n
    block=theme.select(".block")[state]
    root=[c for c in block.find_all(recursive=False) if "cap" not in (c.get("class") or [])][0]
    root["data-root"]=""
    if prefix=="alert_form-validation-summary":
        targets={"#field-name":"step-2","#field-phone":"step-2","#field-signature":"step-3"}
        for a in root.select("a[href]"):
            if a["href"] in targets:
                a["href"]=targets[a["href"]]
    cls=" dark" if dark else ""
    # 默认暗色示例取自组件自身的暗色版本。
    return (f'<div class="embed" data-asset="{n}"><template shadowrootmode="open">'
            f'<style>{restore(css)}\n*,*::before,*::after{{box-sizing:border-box}}'
            ':host{display:block;min-width:0;font-family:var(--ui-font);color:var(--ui-text);font-size:var(--kit-text-sm);line-height:1.45}'
            '.embed-inner{min-width:0;color:var(--ui-text)}'
            '[data-root]{width:100%;max-width:100%;margin:0}'
            '*,*::before,*::after{transition:none!important;animation:none!important}'
            f'</style><div class="embed-inner{cls}">{restore(str(root))}</div></template></div>')

LABELS=["实名认证","预约资料","签署核对","提交结果"]
def stepper(step=1,dark=False):
    def edit(r):
        ck=frag(ic("check","line",14)).find("svg")
        for i,st in enumerate(r.select(".st-step"),1):
            dot=st.select_one(".st-dot")
            dot.clear()
            if st.has_attr("aria-current"):del st["aria-current"]
            if i<step:
                st["class"]=["st-step","is-done"];dot.append(copy.copy(ck))
            elif i==step:
                st["class"]=["st-step","is-active"];st["aria-current"]="step";dot.append(str(i))
            else:
                st["class"]=["st-step"];dot.append(str(i))
            settext(st,".st-lbl",LABELS[i-1])
    return comp("nav_stepper-horizontal_modern_app_360x64",edit,dark,extra=".st-step{isolation:isolate;z-index:1}")

def status(dark=False):
    return f'<div class="statusbar"><span>{"20:30" if dark else "17:28"}</span><span class="statusicons">{ic("wifi","line",14)}{ic("battery","fill",16)}</span></div>'

def steps(dark=False,step=1):
    return '<div class="stepwrap">'+stepper(step,dark)+'</div>'

def heading(title,sub):
    return f'<div class="heading"><h2>{title}</h2><p>{sub}</p></div>'

def result(kind,dark=False):
    data={
      "identity-verification-pending":("实名认证资料已提交","预计在 1 个工作日内完成审核，审核结果将通过站内消息通知你。","查看审核进度","file-signature","返回首页"),
      "form-draft-saved":("草稿已保存","你填写的预约资料已安全保存，可随时从服务列表继续填写。","继续填写","file-signature","返回首页"),
      "form-session-expired":("当前会话已过期","由于长时间未操作，请重新登录。登录后可恢复上次保存的表单内容。","重新登录并恢复","refresh","返回首页"),
    }
    title,desc,primary,icon,secondary=data[kind]
    return f'''<div class="result">{ill(kind)}<h2>{title}</h2><p>{desc}</p>
<div class="result-actions">{button(primary,icon,filled=True,dark=dark)}{button(secondary,filled=False,dark=dark)}</div></div>'''

def branchlinks():
    return f'''<a class="branch" href="#draft">{ic("save","line",18)}<span>草稿已保存，稍后继续填写</span>{ic("chevron-right","line",16)}</a>
<a class="branch" href="#expired">{ic("clock","line",18)}<span>会话过期后恢复表单</span>{ic("chevron-right","line",16)}</a>'''

def screen(id,label,title,step,content,dark=False,acts=None):
    d=" dark" if dark else ""
    mode=(ic("moon","line",13)+"暗色") if dark else (ic("sun","line",13)+"亮色")
    return f'''<section class="phone{d}" id="{id}">
<div class="phone-label"><span>{label}</span><span class="mode">{mode}</span></div>
{status(dark)}{top(title,dark)}
<div class="phone-body">{steps(dark,step) if step else ""}{content}</div>
{('<div class="phone-foot">'+acts+'</div>') if acts else ""}
</section>'''

ICONS=[("signature","签名"),("save","保存"),("scan-text","文字扫描"),("contact","联系人"),("undo-2","撤销"),
("list-checks","检查清单"),("wifi","无线网络"),("battery","电池"),("stamp","盖章"),("file-signature","文件签署"),
("clipboard-check","核验完成"),("eraser","擦除"),("calendar-range","日期范围")]

def iconboard(dark=False):
    return '<div class="iconboard'+(' dark' if dark else '')+'">'+''.join(
      f'<div class="icontile"><div class="pair">{ic(n,"line",24)}{ic(n,"fill",24)}</div><b>{label}</b><small>{n}</small></div>'
      for n,label in ICONS)+'</div>'

CSS="""
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:var(--ui-surface);color:var(--ui-text);font-family:var(--ui-font);font-size:var(--kit-text-sm);line-height:1.5;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
a{color:inherit;text-decoration:none}
svg{display:block;flex-shrink:0}
.illustration{width:100%;height:auto;color:var(--ui-text-2)}
.embed{min-width:0}
.phone{min-width:0;display:flex;flex-direction:column;background:var(--ui-surface);color:var(--ui-text)}
.phone.dark{background:var(--ui-bg)}
.phone-label{display:flex;justify-content:space-between;align-items:center;padding:var(--kit-space-3) var(--kit-space-4);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);font-weight:var(--kit-font-bold);font-size:var(--kit-text-sm)}
.mode{display:flex;gap:var(--kit-space-1);align-items:center;font-size:var(--kit-text-xs);font-weight:400}
.statusbar{display:flex;justify-content:space-between;align-items:center;background:var(--ui-bg);padding:var(--kit-space-2) var(--kit-space-4);font-size:var(--kit-text-xs);font-weight:var(--kit-font-medium)}
.statusicons{display:flex;gap:var(--kit-space-2);align-items:center}
.phone-body{padding:var(--kit-space-4) 15px;display:flex;flex-direction:column;gap:var(--kit-space-4);flex:1}
.phone-foot{padding:0 15px var(--kit-space-4)}
.stepwrap{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:var(--kit-space-1) var(--kit-space-2)}
.heading{display:flex;flex-direction:column;gap:var(--kit-space-1)}
.heading h2{font-size:20px;line-height:1.4}
.heading p{color:var(--ui-text-3);font-size:var(--kit-text-sm)}
.info{display:flex;align-items:flex-start;gap:var(--kit-space-2);color:var(--ui-text-2);font-size:var(--kit-text-xs);padding:var(--kit-space-3);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);background:var(--ui-bg)}
.info svg{color:var(--ui-primary);margin-top:1px}
.result{display:flex;flex-direction:column;align-items:center;text-align:center;gap:var(--kit-space-3);background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);padding:var(--kit-space-4)}
.result .illustration{width:100%;max-width:320px}
.result h2{font-size:20px}
.result p{color:var(--ui-text-2)}
.result-actions{display:grid;grid-template-columns:1.35fr 1fr;gap:var(--kit-space-2);width:100%;margin-top:var(--kit-space-1)}
.branch{display:flex;align-items:center;gap:var(--kit-space-2);background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:var(--kit-space-3)}
.branch span{flex:1}
.branch>svg:first-child{color:var(--ui-primary)}
.consent{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);padding:var(--kit-space-2) var(--kit-space-3)}
.iconboard{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:var(--kit-space-3);color:var(--ui-text)}
.icontile{display:flex;flex-direction:column;align-items:center;gap:var(--kit-space-1);padding:var(--kit-space-3) var(--kit-space-1);border:1px solid var(--ui-border);border-radius:var(--ui-radius-md);background:var(--ui-bg);min-width:0;text-align:center}
.pair{display:flex;gap:var(--kit-space-3);align-items:center;height:36px;color:var(--ui-primary)}
.icontile b{font-weight:var(--kit-font-medium);font-size:var(--kit-text-sm)}
.icontile small{font-size:var(--kit-text-xs);color:var(--ui-text-3);overflow-wrap:anywhere}
.darkicon{padding:var(--kit-space-4);background:var(--ui-bg);border-radius:var(--ui-radius-md)}
"""

def document(title,content,width,extra):
    return f"""<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><meta name="viewport" content="width={width}, initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="../../00-tokens/tokens.css">
<style>{CSS}
body{{width:{width}px}}
{extra}
</style></head>
<body>
{content}
<script>
// 校验摘要中的错误项跳转到本页对应步骤。
document.querySelectorAll('.embed').forEach(host => {{
 if (!host.shadowRoot) return;
 host.shadowRoot.querySelectorAll('a[href^="step-"]').forEach(a => {{
  a.addEventListener('click', e => {{
   e.preventDefault();
   const target=document.getElementById(a.getAttribute('href'));
   if(target) target.scrollIntoView();
  }});
 }});
}});
</script>
</body></html>
"""

def act(secondary,primary,dark=False,si=("save","line"),pi=("chevron-right","line")):
    return actions(secondary,primary,dark,si,pi)

def consent(dark=False):
    return '<div class="consent">'+comp("checkbox_consent-agreement_modern_app_360x48",dark=dark)+'</div>'

page="app"
app=f"""
<header class="mobile-brand"><div class="logo">{ic("file-signature","line",20)}</div><div><b>安行预约</b><p>App 表单流程 · 实名认证与服务预约</p></div></header>
<main class="mobile">
{screen("step-1","01 · 实名认证","上传身份证件",1,
 heading("验证本人身份","请使用本人有效证件，上传后核对识别信息。")+F("input_identity-document")+
 f'<div class="info">{ic("scan-text")}请确保证件四角完整、文字清晰，证件信息仅用于身份核验。</div>',
 acts=act("保存草稿","继续填写",si=("save","line")))}
{screen("step-2","02 · 预约资料","填写预约资料",2,
 heading("安排预约时间与联系人","选择服务日期，并补充联系人及本次服务偏好。")+
 F("input_date-range")+F("input_repeatable-fields")+F("input_tag-entry"),
 acts=act("保存草稿","下一步",si=("save","line")))}
{screen("step-3","03 · 签署与核对","确认并签署",3,
 heading("核对信息并完成签名","提交前请检查以下信息，确认后将进入实名审核。")+
 F("input_signature-pad")+F("card_form-review")+consent(),
 acts=act("上一步","提交认证",si=("undo-2","line"),pi=("stamp","line")))}
{screen("step-4","04 · 提交结果","实名认证",4,
 result("identity-verification-pending")+branchlinks())}
{screen("validation","补充状态 · 校验反馈","修正表单信息",3,
 F("alert_form-validation-summary")+
 f'<div class="info">{ic("list-checks")}点击校验摘要中的条目，可返回对应步骤修正内容。</div>')}
{screen("draft","补充状态 · 保存草稿","退出当前表单",2,
 F("modal_form-draft-exit")+result("form-draft-saved"))}
{screen("expired","补充状态 · 会话恢复","恢复预约表单",0,
 result("form-session-expired",True),True)}
</main>
<footer class="mobile-end">安行预约 · UI 素材库 2026-12-31_r4<br>页面内容均为示例数据</footer>
"""
APPCSS=""".mobile-brand{display:flex;align-items:center;gap:var(--kit-space-3);padding:var(--kit-space-4) 15px;background:var(--ui-bg)}
.logo{width:40px;height:40px;display:flex;align-items:center;justify-content:center;background:var(--ui-primary);color:var(--ui-on-primary);border-radius:var(--ui-radius-md)}
.mobile-brand b{font-size:var(--kit-text-lg)}
.mobile-brand p{color:var(--ui-text-3);font-size:var(--kit-text-xs)}
.mobile{display:flex;flex-direction:column;gap:var(--kit-space-2);border-top:1px solid var(--ui-border)}
.mobile-end{text-align:center;color:var(--ui-text-3);font-size:var(--kit-text-xs);padding:var(--kit-space-4)}
"""
(OUT/"form_app_390.html").write_text(document("安行预约 · 完整 App 表单流程（390px）",app,390,APPCSS),encoding="utf-8")

page="web"
def labeled(label,content):
    return f'<div class="labeled"><div class="state-label">{label}</div>{content}</div>'

first=f"""<section class="web"><div class="section-title"><div><h2>预约流程总览</h2><p>从实名认证到填写预约资料、联系人与服务偏好</p></div><span>主流程 01–02</span></div>
<div class="grid3">
{screen("step-1","01 · 实名认证","上传身份证件",1,
 heading("验证本人身份","请使用本人有效证件并核对识别信息。")+F("input_identity-document")+
 f'<div class="info">{ic("scan-text")}请确保证件四角完整、文字清晰，证件信息仅用于身份核验。</div>',
 acts=act("保存草稿","继续填写"))}
<section class="phone" id="step-2"><div class="phone-label"><span>02 · 预约资料</span><span class="mode">{ic("sun","line",13)}亮色</span></div>
{status()}{top("填写预约资料")}
<div class="phone-body">{steps(False,2)}{F("input_date-range")}</div>
<div class="phone-foot">{act("保存草稿","下一步")}</div></section>
<section class="phone"><div class="phone-label"><span>02 · 联系人与服务偏好</span><span class="mode">{ic("sun","line",13)}亮色</span></div>
{status()}{top("补充预约资料")}
<div class="phone-body">{steps(False,2)}{F("input_repeatable-fields")}{F("input_tag-entry")}</div>
<div class="phone-foot">{act("保存草稿","下一步")}</div></section>
</div></section>"""

second=f"""<section class="web"><div class="section-title"><div><h2>签署核对与提交结果</h2><p>核对预约信息、完成手写签名，并查看实名认证审核状态</p></div><span>主流程 03–04</span></div>
<div class="grid3">
{screen("step-3","03 · 签署协议","签署预约协议",3,
 heading("签署预约服务协议","可撤销或清除签名后重新签署。")+F("input_signature-pad")+consent()+
 f'<div class="info">{ic("file-signature")}签署内容仅用于本次服务预约，提交后将生成签署记录。</div>',
 acts=act("上一步","核对信息",si=("undo-2","line")))}
{screen("review","03 · 提交前核对","确认预约信息",3,
 heading("确认本次预约","如需调整，可点击对应分组的「修改」。")+F("card_form-review")+consent(),
 acts=act("保存草稿","提交认证",pi=("stamp","line")))}
{screen("step-4","04 · 提交结果","实名认证",4,
 result("identity-verification-pending")+
 f'<div class="info">{ic("clipboard-check")}提交编号：AX202612310028 · 当前状态：等待审核</div>')}
</div></section>"""

third=f"""<section class="web"><div class="section-title"><div><h2>校验反馈、草稿与会话恢复</h2><p>覆盖填写过程中的常见分支，并展示暗色主题效果</p></div><span>亮暗对照</span></div>
<div class="grid3">
{screen("validation","分支 · 校验反馈","修正表单信息",2,
 heading("请先修正以下内容","错误摘要集中提示需要补充或修改的字段。")+F("alert_form-validation-summary")+
 f'<div class="info">{ic("list-checks")}修正前可先保存草稿，避免丢失已经填写的信息。</div>')}
{screen("draft","分支 · 退出与草稿","保存预约草稿",2,
 F("modal_form-draft-exit")+result("form-draft-saved"))}
{screen("expired","分支 · 会话恢复","恢复预约表单",0,
 result("form-session-expired",True)+labeled("暗色 · 校验反馈",F("alert_form-validation-summary",True)),True)}
</div></section>"""

fourth=f"""<section class="web desktop dark"><div class="section-title"><div><h2>暗色表单组件</h2><p>使用同一套设计令牌，在暗色背景下保持清晰的层级与可读性</p></div><span class="mode">{ic("moon","line",14)}暗色</span></div>
<div class="grid3">
<div class="stack">{F("input_identity-document",True)}{F("input_tag-entry",True)}</div>
<div class="stack">{F("input_date-range",True)}</div>
<div class="stack">{F("input_signature-pad",True)}{F("card_form-review",True)}</div>
</div></section>"""

fifth=f"""<section class="web desktop"><div class="section-title"><div><h2>交互状态对照</h2><p>默认、悬停、按下与禁用状态均为静态展示</p></div><span>标签输入</span></div>
<div class="grid4">
{''.join(labeled(t,F("input_tag-entry",False,i)) for i,t in enumerate(["默认 Default","悬停 Hover","按下 Pressed","禁用 Disabled"]))}
</div></section>"""

icons=f"""<section class="web desktop"><div class="section-title"><div><h2>本轮新增图标</h2><p>13 组共 26 个图标，每组左侧为线性样式，右侧为面性样式</p></div><span>24 × 24 · currentColor</span></div>
{iconboard()}
<h3>暗色图标对照</h3><div class="darkicon dark">{iconboard(True)}</div>
</section>"""

web=f"""<header class="webnav"><div class="webbrand"><div class="logo">{ic("file-signature","line",22)}</div><b>安行预约</b><span>实名认证与服务预约</span></div>
<nav><a href="#step-1">实名认证</a><a href="#step-2">预约资料</a><a href="#step-3">签署核对</a><a href="#draft">草稿与恢复</a></nav><span class="muted">2026-12-31 · 第十四期</span></header>
<main class="webmain">
<section class="overview"><div><span class="eyebrow">App 表单流程</span><h1>一次完整的实名认证与服务预约</h1><p>通过四个步骤完成证件核验、预约资料填写、协议签署与提交。支持随时保存草稿，并在会话过期后恢复已填写内容。</p></div>
<div class="overview-steps">{stepper(1)}<div class="overview-meta"><span>{ic("save","line",16)}自动与手动保存入口</span><span>{ic("shield-check","line",16)}实名信息核验</span><span>{ic("signature","line",16)}手写签名确认</span></div></div></section>
{first}{second}{third}{fourth}{fifth}{icons}
<footer class="webfoot"><span>安行预约 · UI 素材库组合展示页 · 2026-12-31_r4</span><span>页面内容均为示例数据</span></footer>
</main>"""
WEBCSS=""".webnav{height:80px;padding:0 64px;background:var(--ui-bg);border-bottom:1px solid var(--ui-border);display:flex;align-items:center;justify-content:space-between}
.webbrand{display:flex;align-items:center;gap:var(--kit-space-3)}
.webbrand b{font-size:var(--kit-text-lg)}
.webbrand span{color:var(--ui-text-3)}
.logo{width:40px;height:40px;display:flex;align-items:center;justify-content:center;background:var(--ui-primary);color:var(--ui-on-primary);border-radius:var(--ui-radius-md)}
.webnav nav{display:flex;gap:32px;color:var(--ui-text-2)}
.muted{color:var(--ui-text-3);font-size:var(--kit-text-xs)}
.webmain{padding:32px 64px;display:flex;flex-direction:column;gap:36px}
.overview{display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:center;padding:32px;background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.eyebrow{display:inline-block;padding:var(--kit-space-1) var(--kit-space-2);background:var(--ui-primary-soft);color:var(--kit-secondary-fg);border-radius:var(--ui-radius-sm);font-size:var(--kit-text-xs);margin-bottom:var(--kit-space-3)}
.overview h1{font-size:28px;line-height:1.35;margin-bottom:var(--kit-space-3)}
.overview p{color:var(--ui-text-2)}
.overview-steps{display:flex;flex-direction:column;gap:var(--kit-space-4)}
.overview-meta{display:flex;justify-content:space-between;gap:var(--kit-space-3);font-size:var(--kit-text-xs);color:var(--ui-text-2)}
.overview-meta span{display:flex;align-items:center;gap:var(--kit-space-1)}
.overview-meta svg{color:var(--ui-primary)}
.section-title{display:flex;justify-content:space-between;align-items:flex-end;gap:var(--kit-space-4);margin-bottom:var(--kit-space-4)}
.section-title h2{font-size:20px;line-height:1.4}
.section-title p{color:var(--ui-text-3);margin-top:2px}
.section-title>span{color:var(--ui-text-3);font-size:var(--kit-text-xs)}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;align-items:stretch}
.grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--kit-space-4);align-items:start}
.phone{border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);overflow:hidden}
.desktop{padding:24px;background:var(--ui-bg);color:var(--ui-text);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg)}
.stack{display:flex;flex-direction:column;gap:var(--kit-space-4);min-width:0}
.state-label{font-size:var(--kit-text-xs);color:var(--ui-text-3);margin-bottom:var(--kit-space-2)}
.desktop>.iconboard,.desktop>h3{margin-bottom:var(--kit-space-4)}
.webfoot{display:flex;justify-content:space-between;color:var(--ui-text-3);font-size:var(--kit-text-xs);padding-top:var(--kit-space-4);border-top:1px solid var(--ui-border)}
"""
web=web.replace("自动与手动保存入口","支持保存草稿")
(OUT/"form_web_1440.html").write_text(document("安行预约 · 实名认证与服务预约总览（1440px）",web,1440,WEBCSS),encoding="utf-8")
Path("/tmp/showcase_r4_used.json").write_text(json.dumps(used,ensure_ascii=False,indent=2),encoding="utf-8")
print({k:len(v) for k,v in used.items()})
