#!/usr/bin/env python3
import json, re, subprocess, shutil, datetime
from pathlib import Path
LIB = Path("/workspace/ui-library"); TODAY = "2026-12-08"
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
LINE = HEAD + 'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">\n  %s\n</svg>\n'
FILL = HEAD + 'fill="currentColor" aria-hidden="true">\n  %s\n</svg>\n'
import math
def gear():
    pts=[]; n=8
    for i in range(n*4):
        a=2*math.pi*i/(n*4)-math.pi/2
        r=9.5 if (i%4) in (1,2) else 7.4
        pts.append((12+r*math.cos(a),12+r*math.sin(a)))
    d="M"+" L".join(f"{x:.2f} {y:.2f}" for x,y in pts)+"Z"
    d+=" M12 9a3 3 0 1 0 0 6a3 3 0 1 0 0-6Z"
    return f'<path fill-rule="evenodd" d="{d}"/>'
FILLS = {
 "search": ('<circle cx="10.5" cy="10.5" r="7.5"/>\n  <rect x="14.75" y="17.25" width="7.5" height="2.5" rx="1.25" transform="rotate(45 18.5 18.5)"/>', ["通用","工具"], ["搜索","查找","search","solid"]),
 "settings": (gear(), ["通用","工具"], ["设置","齿轮","settings","gear","solid"]),
 "cart": ('<path d="M2.25 3h1.6a1 1 0 0 1 .97.76L5.2 5.5h15.4a.9.9 0 0 1 .87 1.12l-1.6 6.5a1.5 1.5 0 0 1-1.46 1.13H8.1l.3 1.5h10.1a.75.75 0 0 1 0 1.5H7.8a.75.75 0 0 1-.73-.6L4.3 4.5H2.25a.75.75 0 0 1 0-1.5Z"/>\n  <circle cx="9" cy="19.5" r="1.5"/>\n  <circle cx="17" cy="19.5" r="1.5"/>', ["电商"], ["购物车","cart","shopping","solid"]),
 "chat": ('<path fill-rule="evenodd" d="M7 4h10a4 4 0 0 1 4 4v5a4 4 0 0 1-4 4h-5.2l-4.3 3.3A.9.9 0 0 1 6 19.6V17a4 4 0 0 1-3-3.87V8a4 4 0 0 1 4-4Z M8 9.5a1 1 0 1 0 0 2a1 1 0 1 0 0-2Z M12 9.5a1 1 0 1 0 0 2a1 1 0 1 0 0-2Z M16 9.5a1 1 0 1 0 0 2a1 1 0 1 0 0-2Z"/>', ["社交"], ["聊天","消息","chat","message","solid"]),
 "mail": ('<path d="M2.5 7.5A2.5 2.5 0 0 1 5 5h14a2.5 2.5 0 0 1 2.5 2.5v.4l-8.7 5.3a1.6 1.6 0 0 1-1.6 0L2.5 7.9Z"/>\n  <path d="M2.5 10.3l8 4.9a2.9 2.9 0 0 0 3 0l8-4.9v6.2A2.5 2.5 0 0 1 19 19H5a2.5 2.5 0 0 1-2.5-2.5Z"/>', ["通用","社交"], ["邮件","信封","mail","email","solid"]),
 "bookmark": ('<path d="M6.5 3h11A1.5 1.5 0 0 1 19 4.5v15.6a.9.9 0 0 1-1.4.75L12 17.1l-5.6 3.75A.9.9 0 0 1 5 20.1V4.5A1.5 1.5 0 0 1 6.5 3Z"/>', ["内容","通用"], ["收藏","书签","bookmark","solid"]),
}
LINES = {
 "map-pin": ('<path d="M12 21s-7-5.6-7-11.5a7 7 0 0 1 14 0C19 15.4 12 21 12 21Z"/>\n  <circle cx="12" cy="9.5" r="2.5"/>', ["导航","出行"], ["定位","地点","map","pin","location"]),
 "navigation": ('<path d="M20 4 3.5 10.9l7 2.6 2.6 7L20 4Z"/>', ["导航","出行"], ["导航","方向","navigation","direction"]),
 "bus": ('<rect x="4.5" y="3" width="15" height="15" rx="3"/>\n  <path d="M4.5 11h15M8.5 6.5h7M7.5 18v2.5M16.5 18v2.5"/>\n  <circle cx="8" cy="14.5" r=".6"/>\n  <circle cx="16" cy="14.5" r=".6"/>', ["出行"], ["公交","巴士","交通","bus","transit"]),
 "ticket": ('<path d="M3 8a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v2a2 2 0 0 0 0 4v2a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-2a2 2 0 0 0 0-4V8Z"/>\n  <path d="M14.5 7v2M14.5 11v2M14.5 15v2"/>', ["出行","营销"], ["票券","优惠券","ticket","coupon"]),
 "utensils": ('<path d="M7 3v18M4.5 3v5a2.5 2.5 0 0 0 5 0V3"/>\n  <path d="M17.5 21V3c-2 0-3.5 2.5-3.5 6v4h3.5"/>', ["餐饮"], ["餐厅","刀叉","美食","utensils","restaurant","food"]),
 "coffee": ('<path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V9Z"/>\n  <path d="M16 10.5h1.5a2.5 2.5 0 0 1 0 5H16M8 3v2.5M12 3v2.5M3.5 21h13"/>', ["餐饮"], ["咖啡","饮品","coffee","drink","cafe"]),
 "medical-cross": ('<rect x="3" y="3" width="18" height="18" rx="4"/>\n  <path d="M12 8v8M8 12h8"/>', ["医疗"], ["医疗","急救","健康","medical","first-aid","health"]),
 "pill": ('<rect x="2.9" y="8.5" width="18.2" height="7" rx="3.5" transform="rotate(-45 12 12)"/>\n  <path d="m9.6 9.6 4.8 4.8"/>', ["医疗"], ["药品","胶囊","pill","medicine","pharmacy"]),
 "book-open": ('<path d="M12 6.5C10.5 5 8.2 4.5 3 4.5v13c5.2 0 7.5.5 9 2 1.5-1.5 3.8-2 9-2v-13c-5.2 0-7.5.5-9 2Z"/>\n  <path d="M12 6.5v13"/>', ["教育","内容"], ["书本","阅读","课程","book","read","education"]),
 "graduation-cap": ('<path d="M12 4.5 2.5 9l9.5 4.5L21.5 9 12 4.5Z"/>\n  <path d="M6.5 11v4.5c0 1.4 2.5 3 5.5 3s5.5-1.6 5.5-3V11M21.5 9v5"/>', ["教育"], ["学位帽","毕业","学习","graduation","education"]),
 "file-text": ('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/>\n  <path d="M14 3v5h5M9 13h6M9 17h4"/>', ["内容","工具"], ["文档","文章","file","document","article"]),
 "image": ('<rect x="3" y="4" width="18" height="16" rx="3"/>\n  <circle cx="9" cy="9.5" r="1.5"/>\n  <path d="m3.5 17.5 4.8-4.8a1.5 1.5 0 0 1 2.1 0L15 17.3M13.5 15.8l1.8-1.8a1.5 1.5 0 0 1 2.1 0l3.1 3.1"/>', ["内容","社交"], ["图片","相册","image","photo","gallery"]),
 "megaphone": ('<path d="M4 10v4a1 1 0 0 0 1 1h2.5L15 19V5L7.5 9H5a1 1 0 0 0-1 1Z"/>\n  <path d="m8 15 1 4.5M18.5 9.5a3.5 3.5 0 0 1 0 5"/>', ["营销"], ["公告","推广","喇叭","megaphone","announcement","marketing"]),
 "gift": ('<rect x="3.5" y="8" width="17" height="4" rx="1"/>\n  <path d="M5 12v7a1.5 1.5 0 0 0 1.5 1.5h11A1.5 1.5 0 0 0 19 19v-7M12 8v12.5M12 8C10.5 4 7 3.5 7 6s3 2 5 2Zm0 0c1.5-4 5-4.5 5-2s-3 2-5 2Z"/>', ["营销","电商"], ["礼物","奖励","gift","reward","promotion"]),
}
idx = json.load(open(LIB/"index.json"))
existing = {a["name"] for a in idx["assets"]}
made = []
for style, table, tpl in (("fill", FILLS, FILL), ("line", LINES, LINE)):
    for key,(body,scene,tags) in table.items():
        name = f"icon_{key}_{style}_both_24"; rel = f"01-icons/{style}/{name}.svg"
        svg = tpl % body
        # 自查：无底板、无颜色字面量、无半透明
        assert not re.search(r'#[0-9a-fA-F]{3,8}|rgb|opacity|<image|<rect[^>]*width="24"', svg), name
        (LIB/rel).parent.mkdir(parents=True, exist_ok=True); (LIB/rel).write_text(svg)
        meta = {"name":name,"type":"icon","style":style,"platform":"both","scene":scene,"color":"currentColor",
          "source":"self-made","source_url":"","license":"Private (self-made)","tags":tags,"file":rel,"size":"24","format":"svg",
          "license_url":"","source_site":"","collected_at":TODAY,"grid":"24x24","padding":"2px",
          "checks":{"transparent_background":True,"no_opaque_bg_rect":True,"currentColor":True},
          "notes":"自创；24 网格、内边距 2px；" + ("线性描边 1.5px（icon-default 令牌），round 端点/拐角" if style=="line" else "实心 fill=currentColor，与同名 line 图标配对")}
        if style=="line": meta["stroke_width"]=1.5
        (LIB/"_meta"/f"{name}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2))
        idx["assets"] = [a for a in idx["assets"] if a["name"]!=name] + [meta]
        made.append(name)
A = idx["assets"]
idx["count"]=len(A); idx["generated"]=TODAY
from collections import Counter
idx["counts_by_type"]=dict(sorted(Counter(a["type"] for a in A).items()))
idx["counts_by_source"]=dict(sorted(Counter(a["source"] for a in A).items()))
json.dump(idx, open(LIB/"index.json","w"), ensure_ascii=False, indent=2)
print(len(made), idx["count"], idx["counts_by_type"]["icon"])
