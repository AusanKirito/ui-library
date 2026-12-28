
import json, re, subprocess, shutil
from pathlib import Path
from collections import Counter
LIB = Path("/workspace/ui-library"); TODAY = "2026-12-15"
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
LINE = HEAD + 'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">\n  %s\n</svg>\n'
FILL = HEAD + 'fill="currentColor" aria-hidden="true">\n  %s\n</svg>\n'
SK = 'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"'
PLAY = "M6.5 4.9v14.2a1 1 0 0 0 1.52.85l11.6-7.1a1 1 0 0 0 0-1.7L8.02 4.05A1 1 0 0 0 6.5 4.9Z"
SPK = "M3.5 9.5v5a1 1 0 0 0 1 1h3l5 4V4.5l-5 4h-3a1 1 0 0 0-1 1Z"
WAVES = "M16 9a4 4 0 0 1 0 6M18.5 6.5a7.5 7.5 0 0 1 0 11"
LINES = {
 "play": ('<path d="%s"/>' % PLAY, ["媒体"], ["播放","视频","音乐","play","media"]),
 "pause": ('<rect x="6" y="4" width="4" height="16" rx="1.5"/>\n  <rect x="14" y="4" width="4" height="16" rx="1.5"/>', ["媒体"], ["暂停","pause","media"]),
 "volume": ('<path d="%s"/>\n  <path d="%s"/>' % (SPK, WAVES), ["媒体"], ["音量","声音","喇叭","volume","sound","audio"]),
 "stethoscope": ('<path d="M5 3.5H4v5a5 5 0 0 0 10 0v-5h-1M9 13.5V15a5 5 0 0 0 10 0v-2"/>\n  <circle cx="19" cy="11" r="2"/>', ["医疗"], ["听诊器","问诊","医生","stethoscope","doctor","medical"]),
 "heart-pulse": ('<path d="M12 20s-8-4.6-8-10.5a4.5 4.5 0 0 1 8-2.83 4.5 4.5 0 0 1 8 2.83C20 15.4 12 20 12 20Z"/>\n  <path d="M7 12h2.5l1.5-2.5 2 5 1.5-2.5H17"/>', ["医疗"], ["心率","健康","心电","heart-pulse","health","vitals"]),
 "thermometer": ('<path d="M10 4.5a2 2 0 0 1 4 0v9.3a4 4 0 1 1-4 0Z"/>\n  <path d="M12 9.5v7.5"/>', ["医疗"], ["体温计","温度","发烧","thermometer","temperature"]),
 "bowl": ('<path d="M4.5 11h15a7.5 7.5 0 0 1-15 0Z"/>\n  <path d="M9.5 20.5h5M14 9l5.5-5.5M11 9l6.5-5"/>', ["餐饮"], ["碗","面食","外卖","筷子","bowl","noodles","food"]),
 "chef-hat": ('<path d="M7 15a3.5 3.5 0 0 1-.9-6.88A7 7 0 0 1 17.9 8.12 3.5 3.5 0 0 1 17 15"/>\n  <path d="M7 15v4a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1v-4M7 17h10"/>', ["餐饮"], ["厨师帽","厨房","菜谱","chef","cooking","recipe"]),
 "cake": ('<path d="M4 20.5h16M5 20.5v-7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v7M5 15.5c1.2 1 2.3 1 3.5 0s2.3-1 3.5 0 2.3 1 3.5 0 2.3-1 3.5 0M12 11.5v-3"/>\n  <path d="M12 3.5c.9 1 1.2 1.8.6 2.6a.75.75 0 0 1-1.2 0c-.6-.8-.3-1.6.6-2.6Z"/>', ["餐饮","营销"], ["蛋糕","甜点","生日","cake","dessert","birthday"]),
}
FILLS = {
 "play": ('<path d="%s"/>' % PLAY, ["媒体"], ["播放","play","media","solid"]),
 "pause": ('<rect x="6" y="4" width="4" height="16" rx="1.5"/>\n  <rect x="14" y="4" width="4" height="16" rx="1.5"/>', ["媒体"], ["暂停","pause","media","solid"]),
 "volume": ('<path d="%s"/>\n  <path %s stroke-width="2" d="%s"/>' % (SPK, SK.replace(' stroke-width="1.5"',''), WAVES), ["媒体"], ["音量","声音","volume","audio","solid"]),
 "calendar": ('<path d="M7 2.75a.75.75 0 0 1 1.5 0V4h7V2.75a.75.75 0 0 1 1.5 0V4h1.5A2.5 2.5 0 0 1 21 6.5V9H3V6.5A2.5 2.5 0 0 1 5.5 4H7Z"/>\n  <path fill-rule="evenodd" d="M3 10.5h18v8a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 18.5Z M7 13h2v2H7Z M11 13h2v2h-2Z M15 13h2v2h-2Z M7 16.5h2v2H7Z M11 16.5h2v2h-2Z"/>', ["通用","工具"], ["日历","日程","calendar","schedule","solid"]),
 "camera": ('<path fill-rule="evenodd" d="M9.2 4h5.6a1.5 1.5 0 0 1 1.3.75L17 6.5h2a2.5 2.5 0 0 1 2.5 2.5v8.5A2.5 2.5 0 0 1 19 20H5a2.5 2.5 0 0 1-2.5-2.5V9A2.5 2.5 0 0 1 5 6.5h2l.9-1.75A1.5 1.5 0 0 1 9.2 4Z M12 9.5a3.75 3.75 0 1 0 0 7.5 3.75 3.75 0 1 0 0-7.5Z"/>', ["社交","内容"], ["相机","拍照","camera","photo","solid"]),
 "map-pin": ('<path fill-rule="evenodd" d="M12 21s-7-5.6-7-11.5a7 7 0 0 1 14 0C19 15.4 12 21 12 21Z M12 7a2.5 2.5 0 1 0 0 5 2.5 2.5 0 1 0 0-5Z"/>', ["导航","出行"], ["定位","地点","map","pin","location","solid"]),
 "wallet": ('<path fill-rule="evenodd" d="M3 7.5A2.5 2.5 0 0 1 5.5 5h11A1.5 1.5 0 0 1 18 6.5V8h.5a2.5 2.5 0 0 1 2.5 2.5v8a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 18.5Z M16.5 13.25a1.25 1.25 0 1 0 0 2.5 1.25 1.25 0 1 0 0-2.5Z"/>', ["金融","电商"], ["钱包","支付","余额","wallet","payment","solid"]),
 "image": ('<path fill-rule="evenodd" d="M6 4h12a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3Z M9 8a1.5 1.5 0 1 0 0 3 1.5 1.5 0 1 0 0-3Z M5 17.5l4.3-4.3a1 1 0 0 1 1.4 0l2.8 2.8 1.8-1.8a1 1 0 0 1 1.4 0l2.3 2.3v1Z"/>', ["内容","社交"], ["图片","相册","image","photo","solid"]),
 "gift": ('<path d="M4 7.5h7.25V12H4a1 1 0 0 1-1-1V8.5a1 1 0 0 1 1-1Z M12.75 7.5H20a1 1 0 0 1 1 1V11a1 1 0 0 1-1 1h-7.25Z M4.5 13.5h6.75V21H6a1.5 1.5 0 0 1-1.5-1.5Z M12.75 13.5h6.75v6a1.5 1.5 0 0 1-1.5 1.5h-5.25Z"/>\n  <path %s d="M12 7.5C10.5 3.5 7 3 7 5.5s3 2 5 2Zm0 0c1.5-4 5-4.5 5-2s-3 2-5 2Z"/>' % SK, ["营销","电商"], ["礼物","奖励","gift","reward","solid"]),
 "ticket": ('<path fill-rule="evenodd" d="M3 8a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v2a2 2 0 0 0 0 4v2a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-2a2 2 0 0 0 0-4V8Z M13.75 8.75h1.5v2h-1.5Z M13.75 13.25h1.5v2h-1.5Z"/>', ["出行","营销"], ["票券","优惠券","ticket","coupon","solid"]),
 "shopping-bag": ('<path fill-rule="evenodd" d="M5.2 8h13.6l1 11.4a1.5 1.5 0 0 1-1.5 1.6H5.7a1.5 1.5 0 0 1-1.5-1.6Z M8.5 10.1a.9.9 0 1 0 0 1.8.9.9 0 1 0 0-1.8Z M15.5 10.1a.9.9 0 1 0 0 1.8.9.9 0 1 0 0-1.8Z"/>\n  <path %s d="M8.5 8V7a3.5 3.5 0 0 1 7 0v1"/>' % SK, ["电商"], ["购物袋","购物","shopping","bag","solid"]),
}
idx = json.load(open(LIB/"index.json"))
made = []
for style, table, tpl in (("line", LINES, LINE), ("fill", FILLS, FILL)):
    for key,(body,scene,tags) in table.items():
        name = f"icon_{key}_{style}_both_24"; rel = f"01-icons/{style}/{name}.svg"
        svg = tpl % body
        assert not re.search(r'#[0-9a-fA-F]{3,8}|rgb|opacity|<image|<rect[^>]*width="24"', svg), name
        (LIB/rel).write_text(svg)
        meta = {"name":name,"type":"icon","style":style,"platform":"both","scene":scene,"color":"currentColor",
          "source":"self-made","source_url":"","license":"Private (self-made)","tags":tags,"file":rel,"size":"24","format":"svg",
          "license_url":"","source_site":"","collected_at":TODAY,"grid":"24x24","padding":"2px",
          "checks":{"transparent_background":True,"no_opaque_bg_rect":True,"currentColor":True,"no_semi_transparent":True,"tokens_only":True},
          "notes":"自创（2026-12-15 周二）；24 网格、内边距 2px；" + ("线性描边 1.5px（icon-default 令牌），round 端点/拐角" if style=="line" else "实心 fill=currentColor（局部细节用 1.5–2px currentColor 描边），与同名 line 图标配对")}
        if style=="line": meta["stroke_width"]=1.5
        (LIB/"_meta"/f"{name}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2))
        idx["assets"] = [a for a in idx["assets"] if a["name"]!=name] + [meta]
        made.append(name)
A = idx["assets"]
idx["count"]=len(A); idx["generated"]=TODAY
idx["counts_by_type"]=dict(sorted(Counter(a["type"] for a in A).items()))
idx["counts_by_source"]=dict(sorted(Counter(a["source"] for a in A).items()))
json.dump(idx, open(LIB/"index.json","w"), ensure_ascii=False, indent=2)
json.dump(made, open(LIB/"_tools/_tmp/made_2026-12-15.json","w"))
print(len(made), idx["count"], idx["counts_by_type"]["icon"], idx["counts_by_source"]["self-made"])

