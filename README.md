# UI 素材库（UI Asset Library）

> 面向 Web 与 App 前端开发的统一 UI 素材库：把精选的开源素材与原创自创素材，统一到同一套设计规范下（统一设计令牌、纯透明背景、SVG 优先、支持亮色 / 暗色），按周持续更新。
>
> 公开仓库：<https://github.com/AusanKirito/ui-library> · 当前规模：**168 个素材**（截至 2026-12-28）

## 目录

- [项目简介](#项目简介)
- [素材规模](#素材规模)
- [目录结构](#目录结构)
- [设计规范与设计令牌](#设计规范与设计令牌)
- [命名规范](#命名规范)
- [开发者使用方式](#开发者使用方式)
- [AI Agent 调用指南](#ai-agent-调用指南)
- [组合展示页](#组合展示页)
- [素材来源与开源协议](#素材来源与开源协议)
- [本地工具与维护](#本地工具与维护)

## 项目简介

本项目是一个**统一风格的 UI 素材库**，服务于 Web 与 App 的前端开发。它解决的问题是：网上的开源图标、组件、插画风格各异（描边粗细、圆角、配色、背景都不一样），直接混用会让界面显得拼凑。本库把这些素材收集进来，按统一规范整理、改造，并持续补充原创素材，让开发者和 AI Agent 都能直接取用风格一致的素材。

**素材类型**

| 类别 | 内容 | 格式 |
|---|---|---|
| 图标 Icons | 线性（line）与面性（fill）图标，Web / App 通用 | SVG |
| 组件 Components | 按钮、卡片、表单、导航、反馈、数据展示等 HTML 组件 | HTML + CSS |
| 插画 Illustrations | 空状态、错误状态、加载状态、成功状态、引导页、主视觉 | SVG + PNG（1x / 2x / 3x） |
| 模板 Templates | 整页模板（Web 1440 宽、App 390×844） | HTML |

**统一规范**

- **统一设计令牌**：颜色、圆角、描边、间距、字体集中在 [`00-tokens/`](00-tokens/)，主色 `#4F39F6`。
- **纯透明背景**：素材不带底色底板，背景完全透明。
- **SVG 优先**：图标和插画以 SVG 为主，颜色使用 `currentColor`，可随文字颜色切换亮色 / 暗色。
- **亮色 / 暗色**：`tokens.css` 提供亮色（`:root`）与暗色（`.dark`）两套变量。

**每周更新节奏**

| 时间 | 工作 |
|---|---|
| 周一 | 收集开源素材，盘点素材库并更新缺口清单（`_meta/gaps-YYYY-MM-DD.md`） |
| 周二至周四 | 按缺口清单原创自创素材（图标、组件、插画） |
| 周五 | 质量检查（透明度、命名、元数据、令牌一致性），并用库内素材拼装一期组合展示页（`05-showcase/`） |

## 素材规模

数据来自 [`index.json`](index.json)，截至 2026-12-28，共 **168** 个素材。

**按类别与平台**

| 类别 | 数量 | Web | App | Web / App 通用（both） | 风格 |
|---|---:|---:|---:|---:|---|
| 图标 | 88 | 0 | 0 | 88 | line 55 · fill 33 |
| 组件 | 54 | 30 | 23 | 1 | modern 54 |
| 插画 | 18 | 1 | 3 | 14 | line 18 |
| 模板 | 8 | 4 | 4 | 0 | modern 8 |
| **合计** | **168** | **35** | **30** | **103** | line 73 · fill 33 · modern 62 |

**按来源**

| 来源 | 数量 | 协议 |
|---|---:|---|
| 自创（self-made） | 79 | MIT（根目录 [LICENSE](LICENSE)） |
| Pixeliro DesignKit | 29 | MIT |
| HyperUI | 19 | MIT |
| Lucide | 17 | ISC |
| Stack Vectors (hugocxl) | 9 | MIT |
| Heroicons | 8 | MIT |
| Codex Design UI Templates (Wallet) | 4 | MIT |
| Tabler Icons | 2 | MIT |
| IconPark (Iconify) | 1 | Apache-2.0 |

**组件明细（54 个）**

| 目录 | 包含的 `type` |
|---|---|
| [`02-components/button/`](02-components/button/) | button 5 |
| [`02-components/card/`](02-components/card/) | card 7 |
| [`02-components/form/`](02-components/form/) | input 6 · checkbox 2 · radio 2 · select 2 · textarea 2 · toggle 2 · slider 1 |
| [`02-components/navigation/`](02-components/navigation/) | nav 8 · pagination 3 · footer 1 |
| [`02-components/feedback/`](02-components/feedback/) | alert 4 · badge 2 · modal 2 · progress 1 |
| [`02-components/data-display/`](02-components/data-display/) | avatar 2 · list 1 · table 1 |

**插画明细（18 个）**：empty-state 5 · error-state 4 · onboarding 3 · success-state 2 · loading-state 2 · hero 2。

## 目录结构

```text
.
├── README.md                  本说明
├── LICENSE                    MIT 协议（适用于本项目原创内容）
├── index.json                 总索引：全部素材的元数据（机器可读，调用入口）
├── 00-tokens/
│   ├── tokens.json            设计令牌（v0.1.1）
│   ├── tokens.css             设计令牌 CSS 变量（--ui-* 与 --kit-*）
│   └── vendor/                上游依赖样式（HyperUI 的 Tailwind CSS、Wallet 模板令牌），不是本库令牌
├── 01-icons/
│   ├── line/                  线性图标 SVG（55）
│   └── fill/                  面性图标 SVG（33）
├── 02-components/
│   ├── button/  card/  form/  navigation/  feedback/  data-display/
├── 03-illustrations/
│   ├── empty-state/  error-state/  loading-state/  success-state/  onboarding/  hero/
│   │   ├── *.svg
│   │   └── png/               同名 PNG：1x、@2x、@3x
├── 04-templates/              整页模板 HTML（8）
├── 05-showcase/
│   ├── rotation.json          展示页主题轮换顺序与历史
│   └── YYYY-MM-DD/            每期展示页：HTML、整页 PNG、README
├── _meta/
│   ├── <素材名>.json          每个素材一份元数据（与 index.json 中对应条目一致）
│   ├── gaps-YYYY-MM-DD.md     每周缺口清单
│   └── licenses/              各开源来源的 LICENSE 原文
├── _previews/                 预览 PNG 与拼图（浅灰底仅用于预览，素材本身透明）
└── _tools/                    预览、拼图、截图、展示页生成脚本
```

文件夹只区分类型和子类；风格、场景、平台、标签都写在元数据里，用 `index.json` 筛选。

## 设计规范与设计令牌

设计基准：[`00-tokens/tokens.json`](00-tokens/tokens.json)（v0.1.1）与 [`00-tokens/tokens.css`](00-tokens/tokens.css)。

### 颜色

| 令牌 | 值 | CSS 变量 | 说明 |
|---|---|---|---|
| primary | `#4F39F6` | `--ui-primary` | 主色 |
| primary-hover | `#432DD7` | `--ui-primary-hover` | 主色悬停 |
| primary-soft | `#E0E7FF` | `--ui-primary-soft` | 主色浅底 |
| on-primary | `#FFFFFF` | `--ui-on-primary` | 主色上的文字 |
| neutral-900 | `#0F172B` | `--ui-text` | 主文字 |
| neutral-700 | `#314158` | `--ui-text-2` | 次文字 |
| neutral-500 | `#62748E` | `--ui-text-3` | 辅助文字 |
| neutral-300 | `#CAD5E2` | `--ui-border` | 边框 |
| neutral-100 | `#F1F5F9` | — | 浅灰底 |
| neutral-50 | `#F8FAFC` | `--ui-surface` | 表面 |
| background | `#FFFFFF` | `--ui-bg` | 页面背景 |
| success | `#00A63E` | `--ui-success` | 成功 |
| warning | `#E17100` | `--ui-warning` | 警告 |
| danger | `#E7000B` | `--ui-danger` | 危险 / 错误 |

### 暗色主题

在祖先元素（如 `<html>` 或容器）上加 `class="dark"`，`tokens.css` 会切换以下变量：

| CSS 变量 | 亮色 | 暗色 |
|---|---|---|
| `--ui-primary` | `#4F39F6` | `#7C86FF` |
| `--ui-bg` | `#FFFFFF` | `#0F172B` |
| `--ui-surface` | `#F8FAFC` | `#1D293D` |
| `--ui-text` | `#0F172B` | `#F1F5F9` |
| `--ui-text-2` | `#314158` | `#CAD5E2` |
| `--ui-border` | `#CAD5E2` | `#314158` |
| `--ui-primary-soft` | `#E0E7FF` | `#312C85` |

### 交互状态（v0.1.1）

状态色全部复用已有色值，不使用透明度：

| CSS 变量 | 亮色 | 暗色 |
|---|---|---|
| `--ui-hover-bg` | `#F8FAFC` | `#1D293D` |
| `--ui-press-bg` | `#F1F5F9` | `#314158` |
| `--ui-primary-press` | `#312C85` | `#432DD7` |
| `--ui-disabled-bg` | `#F1F5F9` | `#1D293D` |
| `--ui-disabled-fg` | `#90A1B9` | `#62748E` |
| `--ui-disabled-border` | `#CAD5E2` | `#314158` |
| `--ui-focus` | `#4F39F6` | `#7C86FF` |

### 圆角、描边、间距、字体

| 类别 | 令牌 |
|---|---|
| 圆角 | `sm` 8px · `md` 12px · `lg` 16px · `full` 9999px（仅头像、徽标、开关） |
| 描边 | 图标默认 1.5px · 强调 2px · 边框 1px · 端点与拐角 round |
| 间距 | 4 · 8 · 12 · 16 · 24 · 32px |
| 字体 | `Inter, 'PingFang SC', 'Noto Sans SC', system-ui, -apple-system, sans-serif`；字号 12 / 14 / 16 / 18 / 20 / 24px；字重 400 / 500 / 700 |
| 阴影 | `sm` `0 1px 2px rgba(15,23,43,.06)` · `md` `0 4px 12px rgba(15,23,43,.08)`（令牌中保留，素材本身不使用半透明效果） |

`tokens.css` 同时提供 `--kit-*` 变量（Pixeliro 组件使用的变量名），它们指向同一套 `--ui-*` 值。

### 素材规格

| 项目 | 规格 |
|---|---|
| 透明背景 | 素材背景必须完全透明，不带底色底板，不用半透明背景 |
| 图标 | 24×24 网格，内边距 2px，描边 1.5px，round 端点 / 拐角，颜色 `currentColor`；SVG |
| 插画 | 线性风格，颜色 `currentColor`；同时提供 SVG 与 PNG 1x / 2x / 3x（PNG 在同目录 `png/`，`currentColor` 固定为 `#314158`） |
| 组件 | HTML 文件，通过 CSS 变量引用令牌 |
| 平台 | `web`、`app`、`both`（两端通用） |

> 已知差异：来自 Stack Vectors 的 9 张插画保留了上游的 1.05px 细描边，并用 `stroke-opacity`（0.32 / 0.55 / 0.9）做层次，和自创插画（2px 描边、平面风格）放在一起时会偏细、偏淡。需要严格统一时优先选用自创插画（`source: "self-made"`）。

## 命名规范

```text
类型_名称_风格_平台_尺寸.扩展名
```

| 段 | 取值示例 |
|---|---|
| 类型 | `icon`、`illustration`、`template`、`button`、`card`、`input`、`nav`、`alert` 等 |
| 名称 | 小写英文，多词用连字符，如 `search`、`empty-cart`、`primary-secondary` |
| 风格 | `line`（线性）、`fill`（面性）、`modern`（现代组件 / 模板） |
| 平台 | `web`、`app`、`both` |
| 尺寸 | `24`、`480x360`、`1440`，自适应组件写 `auto` |

示例：

- `icon_search_line_both_24.svg`
- `button_filled_modern_app_160x40.html`
- `illustration_empty-cart_line_both_480x360.svg`，对应 PNG `png/illustration_empty-cart_line_both_480x360.png`、`…@2x.png`、`…@3x.png`
- `template_analytics-dashboard_modern_web_1440.html`

每个素材的元数据文件名为 `_meta/<素材名>.json`（素材名即文件名去掉扩展名）。

## 开发者使用方式

### 获取素材库

```bash
git clone https://github.com/AusanKirito/ui-library.git
```

不克隆也可以直接通过 Raw 链接取单个文件：

```text
https://raw.githubusercontent.com/AusanKirito/ui-library/main/<文件路径>
```

例如：<https://raw.githubusercontent.com/AusanKirito/ui-library/main/01-icons/line/icon_search_line_both_24.svg>

### 加载设计令牌

```html
<link rel="stylesheet" href="ui-library/00-tokens/tokens.css">
```

```css
.card {
  background: var(--ui-bg);
  color: var(--ui-text);
  border: 1px solid var(--ui-border);
  border-radius: var(--ui-radius-md);
  font-family: var(--ui-font);
}
```

暗色模式：给 `<html>` 或容器加 `class="dark"`。

### 使用图标

图标是 24×24 的 SVG，描边或填充为 `currentColor`，颜色跟随父元素的 `color`：

```html
<!-- 直接引用文件 -->
<img src="ui-library/01-icons/line/icon_search_line_both_24.svg" width="24" height="24" alt="搜索">

<!-- 内联 SVG（推荐）：可直接用 CSS 改颜色和尺寸 -->
<span class="icon" style="color: var(--ui-primary)">
  <!-- 粘贴 icon_search_line_both_24.svg 的内容 -->
</span>
```

注意：用 `<img>` 引用时 SVG 内的 `currentColor` 取 SVG 自身的颜色（默认黑色），不会继承页面文字颜色；需要跟随主题变色时请内联 SVG，或用 CSS `mask`。

### 使用组件

组件是独立的 HTML 文件，可直接在浏览器中打开预览。复制到项目时，取出 `<body>` 内的组件标记和对应的 `<style>`，并确保页面已加载所需样式：

- 自创组件（10 个）和 Pixeliro 组件（29 个）引用 `00-tokens/tokens.css`；
- HyperUI 组件（15 个）引用 `00-tokens/vendor/hyperui-tailwind.css`（Tailwind 工具类），部分卡片含 Unsplash 外链图片。

自创组件中有 10 个在同一文件里并列展示了亮色与暗色（暗色部分包在 `class="theme dark"` 中）。

### 使用插画

```html
<!-- SVG：内联后可用 color 控制线条颜色 -->
<img src="ui-library/03-illustrations/empty-state/illustration_empty-cart_line_both_480x360.svg" alt="购物车为空">

<!-- PNG：适合不支持 SVG 的场景 -->
<img src="ui-library/03-illustrations/empty-state/png/illustration_empty-cart_line_both_480x360.png"
     srcset="ui-library/03-illustrations/empty-state/png/illustration_empty-cart_line_both_480x360.png 1x,
             ui-library/03-illustrations/empty-state/png/illustration_empty-cart_line_both_480x360@2x.png 2x,
             ui-library/03-illustrations/empty-state/png/illustration_empty-cart_line_both_480x360@3x.png 3x"
     alt="购物车为空">
```

### 使用模板

`04-templates/` 下是整页 HTML。HyperUI 模板引用 `../00-tokens/vendor/hyperui-tailwind.css`；Wallet 模板引用 `../00-tokens/vendor/wallet-tokens.css`，并从 jsDelivr 加载 Tailwind 浏览器版，需要联网。部分模板含 Unsplash 外链图片，正式使用前请替换。

## AI Agent 调用指南

外部 AI Agent（代码助手、设计助手等）建议按以下步骤调用本库。

### 1. 先读 `index.json`

```text
https://raw.githubusercontent.com/AusanKirito/ui-library/main/index.json
```

顶层字段：

| 字段 | 含义 |
|---|---|
| `name` | 索引名称 |
| `version` | 索引版本（当前 `0.1.0`） |
| `phase` | 阶段标记 |
| `generated` / `updated` | 生成日期 / 最近更新日期 |
| `count` | 素材总数 |
| `counts_by_type` | 按 `type` 统计 |
| `counts_by_source` | 按 `source` 统计 |
| `assets` | 素材条目数组 |

### 2. 素材条目字段

| 字段 | 含义 |
|---|---|
| `name` | 素材名（不含扩展名），也是 `_meta/<name>.json` 的文件名 |
| `type` | `icon`、`illustration`、`template`，或组件类型（`button`、`card`、`input`、`nav`、`alert`、`badge`、`modal`、`checkbox`、`radio`、`select`、`textarea`、`toggle`、`slider`、`avatar`、`list`、`table`、`pagination`、`footer`、`progress`） |
| `style` | `line`、`fill`、`modern` |
| `platform` | `web`、`app`、`both` |
| `scene` | 适用场景数组（中文），如 `通用`、`后台管理`、`工具`、`电商`、`社交`、`金融`、`营销`、`表单`、`教育`、`内容`、`导航`、`媒体`、`出行`、`餐饮`、`医疗` |
| `tags` | 中英文关键词数组，用于搜索 |
| `color` | 颜色方式，如 `currentColor` 或 `design-tokens (...)` |
| `file` | 素材文件的相对路径（相对仓库根目录） |
| `size` | 尺寸，如 `24`、`480x360`、`auto` |
| `format` | `svg` 或 `html` |
| `source` | 来源名称；自创为 `self-made` |
| `source_url` | 来源文件链接（固定到具体提交）；自创为空 |
| `source_site` | 来源站点；自创为空 |
| `license` | 协议：`MIT`、`ISC`、`Apache-2.0`；自创素材为 `MIT` |
| `license_url` | 协议原文链接；自创素材指向本仓库根目录 `LICENSE` |
| `collected_at` | 入库日期 |
| `checks` | 质检结果，如 `transparent_background`、`no_opaque_bg_rect`、`currentColor`，部分条目还有 `tokens_only`、`no_semi_transparency`、`png_alpha_binary`、`states`、`themes` |
| `notes` | 说明，包括相对上游做过的修改 |
| `stroke_width` | 描边宽度（部分图标和插画） |
| `grid` / `padding` | 图标网格与内边距（部分图标） |
| `png` | 插画的 PNG 1x / 2x / 3x 路径（仅插画） |
| `preview` | 预览图路径（部分素材） |
| `tokens` | 所依据的令牌版本（部分自创组件） |

### 3. 示例条目

```json
{
  "name": "icon_search_line_both_24",
  "type": "icon",
  "style": "line",
  "platform": "both",
  "scene": ["通用", "电商", "工具"],
  "color": "currentColor",
  "source": "Lucide",
  "source_url": "https://github.com/lucide-icons/lucide/blob/2f44fd7ca3943a86f73de4416ab316c8261eb232/icons/search.svg",
  "license": "ISC",
  "tags": ["搜索", "查找", "放大镜", "search", "find", "magnifier"],
  "file": "01-icons/line/icon_search_line_both_24.svg",
  "size": "24",
  "format": "svg",
  "license_url": "https://github.com/lucide-icons/lucide/blob/2f44fd7ca3943a86f73de4416ab316c8261eb232/LICENSE",
  "source_site": "https://lucide.dev",
  "collected_at": "2026-12-07",
  "checks": {
    "transparent_background": true,
    "no_opaque_bg_rect": true,
    "currentColor": true
  },
  "notes": "2026-12-11 质检：描边统一为 1.5px（上游为 2px）",
  "stroke_width": 1.5
}
```

### 4. 筛选

按 `type`、`style`、`platform`、`scene`、`tags` 组合筛选。`platform` 为 `both` 的素材可用于 Web 和 App，筛选某一端时应同时包含 `both`。

```js
const index = await fetch(
  "https://raw.githubusercontent.com/AusanKirito/ui-library/main/index.json"
).then(r => r.json());

// App 可用的线性图标，场景包含“表单”
const icons = index.assets.filter(a =>
  a.type === "icon" &&
  a.style === "line" &&
  ["app", "both"].includes(a.platform) &&
  a.scene.includes("表单")
);
```

```python
import json, urllib.request

url = "https://raw.githubusercontent.com/AusanKirito/ui-library/main/index.json"
assets = json.load(urllib.request.urlopen(url))["assets"]

# 关键词搜索：匹配名称或中英文标签
q = "empty"
hits = [a for a in assets if q in a["name"] or any(q in t.lower() for t in a["tags"])]
```

### 5. 获取文件

把条目的 `file`（以及插画的 `png` 路径）拼到 Raw 地址后面：

```text
https://raw.githubusercontent.com/AusanKirito/ui-library/main/<file>
```

### 6. 核对协议与署名

使用前读取 `_meta/<name>.json`（内容与 `index.json` 中的条目一致），查看 `license`、`source`、`source_url` 和 `notes`。各来源的 LICENSE 原文在 [`_meta/licenses/`](_meta/licenses/)。

### 7. 设计令牌

需要配色、圆角等规范时读取：

- <https://raw.githubusercontent.com/AusanKirito/ui-library/main/00-tokens/tokens.json>
- <https://raw.githubusercontent.com/AusanKirito/ui-library/main/00-tokens/tokens.css>

## 组合展示页

每周五用库内素材拼装一期展示页，每期同时提供 Web 1440 宽与 App 390 宽两个版本，用来检验素材组合在真实页面中的一致性。主题轮换顺序见 [`05-showcase/rotation.json`](05-showcase/rotation.json)：Web 落地页 → Web 后台 → App 首页 → App 表单流程 → 组件对照板。下一期（2027-01-01）为 **App 表单流程**。

| 日期 | 主题 | 说明 | Web | App |
|---|---|---|---|---|
| 2026-12-11 | Web 落地页 | Flowly 个人财务应用落地页 | [HTML](05-showcase/2026-12-11/landing_web_1440.html) · [PNG](05-showcase/2026-12-11/landing_web_1440.png) | [HTML](05-showcase/2026-12-11/landing_app_390.html) · [PNG](05-showcase/2026-12-11/landing_app_390.png) |
| 2026-12-18 | Web 后台 | Flowly Admin 订阅与结算后台 | [HTML](05-showcase/2026-12-18/admin_web_1440.html) · [PNG](05-showcase/2026-12-18/admin_web_1440.png) | [HTML](05-showcase/2026-12-18/admin_app_390.html) · [PNG](05-showcase/2026-12-18/admin_app_390.png) |
| 2026-12-25 | App 首页 | Flowly Learn 在线学习 App 首页及桌面版 | [HTML](05-showcase/2026-12-25/home_web_1440.html) · [PNG](05-showcase/2026-12-25/home_web_1440.png) | [HTML](05-showcase/2026-12-25/home_app_390.html) · [PNG](05-showcase/2026-12-25/home_app_390.png) |

每期用到的素材和发现的缺口记录在该期目录的 README 中：[第一期](05-showcase/2026-12-11/README.md) · [第二期](05-showcase/2026-12-18/README.md) · [第三期](05-showcase/2026-12-25/README.md)。

**第三期 · App 首页「Flowly Learn」（2026-12-25）**

![Flowly Learn App 首页展示页，Web 1440 宽](05-showcase/2026-12-25/home_web_1440.png)

<p align="center">
  <img src="05-showcase/2026-12-25/home_app_390.png" width="390" alt="Flowly Learn App 首页展示页，App 390 宽">
</p>

## 素材来源与开源协议

| 来源 | 站点 | 素材 | 数量 | 协议 | LICENSE 原文 |
|---|---|---|---:|---|---|
| Lucide | <https://lucide.dev> | 图标 | 17 | ISC | [Lucide.LICENSE.txt](_meta/licenses/Lucide.LICENSE.txt) |
| Heroicons | <https://heroicons.com> | 图标 | 8 | MIT | [Heroicons.LICENSE.txt](_meta/licenses/Heroicons.LICENSE.txt) |
| Tabler Icons | <https://tabler.io/icons> | 图标 | 2 | MIT | [Tabler-Icons.LICENSE.txt](_meta/licenses/Tabler-Icons.LICENSE.txt) |
| IconPark (Iconify) | <https://iconpark.oceanengine.com> | 图标 | 1 | Apache-2.0 | [IconPark-Iconify.LICENSE.txt](_meta/licenses/IconPark-Iconify.LICENSE.txt) |
| Pixeliro DesignKit | <https://github.com/pixeliro-sys/designkit-source-for-ai> | 组件 | 29 | MIT | [Pixeliro-DesignKit.LICENSE.txt](_meta/licenses/Pixeliro-DesignKit.LICENSE.txt) |
| HyperUI | <https://www.hyperui.dev> | 组件 15 · 模板 4 | 19 | MIT | [HyperUI.LICENSE.txt](_meta/licenses/HyperUI.LICENSE.txt) |
| Stack Vectors (hugocxl) | <https://github.com/hugocxl/stack/tree/main/vectors> | 插画 | 9 | MIT | [Stack-Vectors-hugocxl.LICENSE.txt](_meta/licenses/Stack-Vectors-hugocxl.LICENSE.txt) |
| Codex Design UI Templates (Wallet) | <https://codexdesign.io/templates> | 模板 | 4 | MIT | [Codex-Design-UI-Templates-Wallet.LICENSE.txt](_meta/licenses/Codex-Design-UI-Templates-Wallet.LICENSE.txt) |
| 自创（self-made） | — | 图标 60 · 组件 10 · 插画 9 | 79 | MIT | [LICENSE](LICENSE) |

说明：

- 开源素材的 `source_url` 固定到上游的具体提交，便于追溯原始文件。
- 部分收集素材为适配本库规范做过修改（如统一描边、圆角、去掉底色、补充 HTML 外壳），修改内容记录在对应条目的 `notes` 中。
- 使用开源素材时请遵守其原始协议：MIT 和 ISC 要求在副本中保留版权声明和许可声明；Apache-2.0 另有保留声明和标注修改等要求，详见对应 LICENSE 原文。
- 本项目原创内容，包括自创素材（`source: "self-made"`）、设计令牌（`00-tokens/tokens.json`、`00-tokens/tokens.css`）、组合展示页（`05-showcase/`）和本地脚本（`_tools/`），均采用 [MIT License](LICENSE)（Copyright (c) 2026 AusanKirito）。
- 从第三方收集的素材仍遵循其原始开源协议，记录在 `index.json`、`_meta/<素材名>.json` 和 [`_meta/licenses/`](_meta/licenses/) 中；根目录 `LICENSE` 不改变这些素材的协议。`00-tokens/vendor/` 中的上游样式同样遵循其来源项目的协议。
- 部分组件和模板引用了 Unsplash 图片外链或第三方 CDN，这些外部资源不在本库内，使用时请遵守其各自的条款。

## 本地工具与维护

脚本位于 [`_tools/`](_tools/)，在仓库根目录运行。

```bash
# 1. 为 index.json 中的每个素材生成预览 PNG 到 _previews/<素材名>.png
#    依赖：google-chrome 或 chromium（headless）、Pillow；--force 强制全部重新生成，否则跳过已是最新的预览
python3 _tools/make_previews.py [--force]

# 2. 把组件预览按类别拼成带文件名的总览图 _previews/sheet-*.png（先运行上一步）
python3 _tools/make_sheets.py

# 3. 整页截图：python3 _tools/shoot_fullpage.py <file.html> <out.png> <width> [scale]
python3 _tools/shoot_fullpage.py 05-showcase/2026-12-25/home_web_1440.html /tmp/home.png 1440
```

- `_tools/build_page_data.py`：读取 `index.json` 和令牌，生成浏览页用的数据文件 `_previews/page-data.txt`。
- `_tools/build_showcase_*.py`、`_tools/selfmade_*.py`、`_tools/collect_*.py`：各期展示页、自创批次和收集批次的生成脚本。
- 预览图的浅灰底 `#F8FAFC` 只用于预览，素材本身保持透明。
- 新增素材后：按命名规范保存文件，写入 `_meta/<素材名>.json`，同步更新 `index.json`（包括 `count` 和统计字段），再重新生成预览。
