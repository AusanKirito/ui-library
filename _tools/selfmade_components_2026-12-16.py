
import json
from pathlib import Path
from collections import Counter
LIB=Path("/workspace/ui-library"); TODAY="2026-12-16"
C={"transparent_background":True,"no_opaque_bg_rect":True,"currentColor":True,"no_semi_transparency":True,"tokens_only":True,"states":["default","hover","pressed","disabled"],"themes":["light","dark"]}
items=[
 ("button_primary-secondary_modern_web_auto","button","button",["通用","后台管理","营销"],["按钮","主按钮","次按钮","令牌按钮","button","primary","secondary"],"补缺口 P0-3：令牌合规的 Web 主/次按钮（替代 HyperUI Tailwind 版）。高 40px、圆角 8px、14px/500；按下色 #312C85（亮）/#432DD7（暗），禁用为实色 disabled-bg/fg，不用透明度。"),
 ("nav_top-bar_modern_web_auto","nav","navigation",["通用","营销","后台管理","导航"],["顶栏","导航栏","Web 顶部导航","header","navbar","top bar"],"补缺口 P0-1：Web 导航顶栏（Logo + 链接 + 搜索/通知图标按钮 + 主按钮），示例宽 960，可改 width:100%；链接 aria-current 表示当前页；含链接/图标按钮/CTA 四态。"),
 ("checkbox_states_modern_both_auto","checkbox","form",["通用","表单","后台管理"],["复选框","多选","半选","checkbox","indeterminate","form"],"补缺口 P0-5：复选框 未选/选中/半选 × 四态；方框 20px，圆角暂用 8px（radius-sm，未新增 4px 令牌）；行高 40px 兼顾 App 触控；半选用 input.indeterminate。"),
 ("radio_group-base_modern_web_auto","radio","form",["通用","表单","金融"],["单选","单选组","radio","radio group","form"],"补缺口 P0-5：Web 单选组，fieldset+legend 语义，含说明文字与禁用项；圆点 20px（radius-full），内点 10px。"),
 ("select_dropdown-base_modern_web_auto","select","form",["通用","表单","后台管理"],["下拉选择","选择器","下拉菜单","select","dropdown","listbox"],"补缺口 P0-5：Web 下拉选择。触发器四态 + 菜单（弹层圆角 16px、1px 边框，不用阴影）选项默认/悬停/按下/选中/禁用；按下/展开用实色 3px primary-soft 外圈；附可点击交互示例（小段 JS）。"),
]
idx=json.load(open(LIB/"index.json")); made=[]
for name,t,folder,scene,tags,notes in items:
    plat=name.split("_")[3]
    m={"name":name,"type":t,"style":"modern","platform":plat,"scene":scene,"color":"design-tokens (var(--ui-*))","source":"self-made","source_url":"","license":"Private (self-made)","license_url":"","source_site":"","tags":tags,
       "file":f"02-components/{folder}/{name}.html","size":"auto","format":"html","collected_at":TODAY,"tokens":"00-tokens/tokens.css v0.1.1（含交互状态别名）","preview":f"_previews/{name}.png","checks":C,
       "notes":"自创（2026-12-16 周三）；"+notes+" 亮/暗两版（.dark 类切换），body 无背景；图标 currentColor、描边 1.5px round。"}
    (LIB/"_meta"/f"{name}.json").write_text(json.dumps(m,ensure_ascii=False,indent=2))
    idx["assets"]=[a for a in idx["assets"] if a["name"]!=name]+[m]; made.append(name)
A=idx["assets"]; idx["count"]=len(A); idx["generated"]=TODAY
idx["counts_by_type"]=dict(sorted(Counter(a["type"] for a in A).items()))
idx["counts_by_source"]=dict(sorted(Counter(a["source"] for a in A).items()))
json.dump(idx,open(LIB/"index.json","w"),ensure_ascii=False,indent=2)
tj=json.load(open(LIB/"00-tokens/tokens.json"))
tj["version"]="0.1.1"
tj["state"]={"$description":"v0.1.1（2026-12-16）交互状态别名，全部复用已有色值；无阴影、无半透明","light":{"hover-bg":"#F8FAFC","press-bg":"#F1F5F9","primary-press":"#312C85","disabled-bg":"#F1F5F9","disabled-fg":"#90A1B9","disabled-border":"#CAD5E2","focus":"#4F39F6"},"dark":{"hover-bg":"#1D293D","press-bg":"#314158","primary-hover":"#4F39F6","primary-press":"#432DD7","disabled-bg":"#1D293D","disabled-fg":"#62748E","disabled-border":"#314158","focus":"#7C86FF"}}
json.dump(tj,open(LIB/"00-tokens/tokens.json","w"),ensure_ascii=False,indent=2)
with open(LIB/"_meta/gaps-2026-12-14.md","a") as f:
    f.write("\n\n## 5. 进度（2026-12-16 周三自创）\n- 已完成 5 组组件（四态 × 亮暗）：button_primary-secondary（P0-3）、nav_top-bar（P0-1）、checkbox_states / radio_group-base / select_dropdown-base（P0-5 部分）。\n- 令牌 v0.1.1 新增交互状态别名（hover/press/disabled/focus，复用已有色值）；暗色主题首次有了组件级版本。\n- 仍缺：P0-2 页脚、P0-4 警告/错误提示、P0-5 textarea、P0-6 后台三件套。\n")
print(len(made), idx["count"], idx["counts_by_source"]["self-made"])

