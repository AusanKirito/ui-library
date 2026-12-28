
import json, re, subprocess
from pathlib import Path
from collections import Counter
LIB=Path("/workspace/ui-library"); TODAY="2026-12-10"
HEAD='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360" width="480" height="360" role="img" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n  <title>%s</title>\n  <desc>%s</desc>\n'
SPARK='  <path d="M%d %dv12M%d %dh12"/>\n'
def spark(x,y): return SPARK%(x,y-6,x-6,y)
ART={
"access-denied":("error-state","Access denied","A browser window with a padlock inside and a no-entry badge beside it.",
 '  <path d="M80 292H400M110 304h40M330 304h40"/>\n'
 '  <rect x="110" y="70" width="210" height="190" rx="16"/>\n'
 '  <path d="M110 104H320"/>\n'
 '  <circle cx="132" cy="87" r="4" fill="currentColor" stroke="none"/>\n  <circle cx="148" cy="87" r="4" fill="currentColor" stroke="none"/>\n  <circle cx="164" cy="87" r="4" fill="currentColor" stroke="none"/>\n'
 '  <path d="M191 168v-16a24 24 0 0 1 48 0v16"/>\n'
 '  <rect x="175" y="168" width="80" height="60" rx="12"/>\n'
 '  <circle cx="215" cy="192" r="6"/>\n  <path d="M215 198v12"/>\n'
 '  <circle cx="362" cy="226" r="28"/>\n  <path d="M342 246 382 206"/>\n'
 + spark(372,120)+spark(84,150)+'  <circle cx="394" cy="164" r="3" fill="currentColor" stroke="none"/>\n',
 ["通用","后台管理"],["无权限","禁止访问","403","锁定","access denied","forbidden","permission"]),
"empty-list":("empty-state","Empty list","A clipboard with empty dashed rows and an add button beside it.",
 '  <path d="M80 292H400M110 304h40M330 304h40"/>\n'
 '  <path d="M210 70H186a16 16 0 0 0-16 16V244a16 16 0 0 0 16 16H294a16 16 0 0 0 16-16V86a16 16 0 0 0-16-16H270"/>\n'
 '  <rect x="210" y="56" width="60" height="28" rx="8"/>\n'
 '  <circle cx="198" cy="122" r="8"/>\n  <path d="M220 122H286" stroke-dasharray="6 8"/>\n'
 '  <circle cx="198" cy="162" r="8"/>\n  <path d="M220 162H276" stroke-dasharray="6 8"/>\n'
 '  <circle cx="198" cy="202" r="8"/>\n  <path d="M220 202H264" stroke-dasharray="6 8"/>\n'
 '  <circle cx="344" cy="232" r="22"/>\n  <path d="M344 222v20M334 232h20"/>\n'
 + spark(130,110)+spark(358,96)+'  <circle cx="122" cy="200" r="3" fill="currentColor" stroke="none"/>\n',
 ["通用","内容","工具"],["空列表","暂无数据","待办为空","empty list","no items","empty state"]),
"loading-data":("loading-state","Loading data","A monitor with a spinner and skeleton lines while content loads.",
 '  <path d="M80 292H400M110 304h40M330 304h40"/>\n'
 '  <rect x="140" y="80" width="200" height="150" rx="16"/>\n'
 '  <path d="M240 230v30M200 260h80"/>\n'
 '  <path d="M240 112a26 26 0 1 1-26 26"/>\n  <circle cx="221.6" cy="119.6" r="3" fill="currentColor" stroke="none"/>\n'
 '  <path d="M180 188H300M180 206H264"/>\n'
 '  <circle cx="370" cy="155" r="4" fill="currentColor" stroke="none"/>\n  <circle cx="386" cy="155" r="4" fill="currentColor" stroke="none"/>\n  <circle cx="402" cy="155" r="4" fill="currentColor" stroke="none"/>\n'
 + spark(104,128)+spark(376,104),
 ["通用","工具","后台管理"],["加载中","请稍候","骨架屏","loading","spinner","skeleton"]),
}
idx=json.load(open(LIB/"index.json")); made=[]
for key,(folder,title,desc,body,scene,tags) in ART.items():
    name=f"illustration_{key}_line_both_480x360"; rel=f"03-illustrations/{folder}/{name}.svg"
    svg=HEAD%(title,desc)+body+'</svg>\n'
    assert not re.search(r'#[0-9a-fA-F]{3,8}|rgb|opacity|<image|<rect[^>]*width="480"|filter|gradient', svg), name
    (LIB/rel).parent.mkdir(parents=True,exist_ok=True); (LIB/rel).write_text(svg)
    meta={"name":name,"type":"illustration","style":"line","platform":"both","scene":scene,"color":"currentColor",
      "source":"self-made","source_url":"","license":"Private (self-made)","tags":tags,"file":rel,"size":"480x360","format":"svg",
      "license_url":"","source_site":"","collected_at":TODAY,
      "checks":{"transparent_background":True,"no_opaque_bg_rect":True,"currentColor":True,"no_semi_transparency":True},
      "notes":"自创手写 SVG；描边 2px（icon-strong 令牌）currentColor，round 端点/拐角，圆角 8/12/16 取自 radius 令牌；无底板、无半透明、无颜色字面量，亮暗主题靠父元素 color 切换。",
      "stroke_width":2}
    (LIB/"_meta"/f"{name}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2))
    idx["assets"]=[a for a in idx["assets"] if a["name"]!=name]+[meta]; made.append(name)
A=idx["assets"]; idx["count"]=len(A); idx["generated"]=TODAY
idx["counts_by_type"]=dict(sorted(Counter(a["type"] for a in A).items()))
idx["counts_by_source"]=dict(sorted(Counter(a["source"] for a in A).items()))
json.dump(idx,open(LIB/"index.json","w"),ensure_ascii=False,indent=2)
print(made, idx["count"], idx["counts_by_type"]["illustration"])

