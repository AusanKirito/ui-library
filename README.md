# 私有 UI 素材库（第一阶段：只收集）

- 总索引：`index.json`；每个素材一份元数据在 `_meta/<文件名不含扩展名>.json`；各来源 LICENSE 原文在 `_meta/licenses/`。
- 命名：`类型_名称_风格_平台_尺寸.扩展名`，如 `icon_search_line_both_24.svg`。
- 文件夹只管类型；风格、场景、平台、中英标签都在元数据里筛选。
- 设计基准：`00-tokens/tokens.json` / `tokens.css`。`00-tokens/vendor/` 放的是上游依赖（HyperUI 编译好的 Tailwind CSS、Wallet 令牌），不是自有令牌。
- `05-showcase/` 暂空，留给后续组合展示页。
- 所有素材均未生成，全部来自公开仓库，URL 固定到提交号（commit permalink）。

## 浏览页（Page）与刷新方式

- 页面：“UI 素材库 · 浏览”，canvas_id 记在 `_meta/browser-page.json`。
- 预览图：`_previews/`（可重建的截图，浅灰底仅用于预览；素材本身仍是透明背景）。
- 脚本都在 `_tools/`：
  1. `python3 _tools/make_previews.py [--force]` — 用 headless Chrome 给每个素材截图（图标/插画渲染 SVG，模板按 1440 或 390 宽截首屏，组件截图后自动裁边；弹窗会用临时副本打开）。
  2. `python3 _tools/make_sheets.py` — 把组件预览按类别拼成 `_previews/sheet-*.png`（Page 每页最多 20 张图，所以组件走拼图）。
  3. `python3 _tools/build_page_data.py` — 读 `index.json` + tokens，输出 `_previews/page-data.txt`（含外链核对、图标内嵌 SVG、令牌色板）。
- 更新页面：把 `page-data.txt` 的内容替换进 Page 源码里“数据块”那一段（`EditCanvas`），用 `WriteCanvasAsset` 上传新增的插画/模板/拼图 PNG，并在源码的 `IMG` 表里补一行（`asset:` 必须是字面量）。图标不用上传。
- 限制：一个 Page 最多 20 张图，现已用满（9 插画 + 8 模板 + 3 拼图）。再新增插画/模板前，先把它们也改成拼图，或另开一个 Page。
- 每周三 / 周五的例行任务新增素材后，请顺手跑上面三步并更新 Page。

### 浏览页改版（Lucide 式布局）

- 顶部搜索 + 左侧分类 + 方块网格 + 右侧定制器/详情；概览、设计令牌、质量与缺口在顶部标签里。
- 图标不再用图片：`build_page_data.py` 把每个图标拆成 path/circle/rect 写进数据块（`ICONS`），页面用内联 SVG 绘制，所以颜色、描边、尺寸可以实时调，复制 SVG 也带上定制器设置。
- 自创素材（元数据 `source: self-made`）在页面里显示为“自创”，没有来源链接。
- 刷新时数据块整段替换（`PRE` / `ASSETS` / `ICONS` / `SWATCHES` / `UPDATED`）；组件拼图和插画/模板图的 `IMG`、`SHEET_IMG` 表只在新增图片时才改。
