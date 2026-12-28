# 展示页 2026-12-11 · Web 落地页（第一期）

主题：Flowly（虚构的个人财务应用）落地页。本期类型：**Web 落地页**；下期：Web 后台（见 `../rotation.json`）。

## 文件
- `landing_web_1440.html` / `landing_web_1440.png`（1440×1516，整页）
- `landing_app_390.html` / `landing_app_390.png`（390×1872，整页，同主题移动版）
- 生成脚本：`_tools/build_showcase_2026-12-11.py`（拼 HTML，图标/插画 SVG 从库内文件内联）、`_tools/shoot_fullpage.py`（整页截图）
- 样式引用 `../../00-tokens/tokens.css`，颜色/圆角全部用 `--ui-*` 变量（圆角 8/12/9999，边框 1px）。

## 用到的库内素材
| 位置 | 素材文件 |
|---|---|
| 主视觉插画 | `illustration_get-started_line_both_480x360.svg`（Web、App 都用） |
| Logo | `icon_wallet_line_both_24.svg` |
| 导航栏右侧 | `icon_search_line_both_24.svg`、`icon_user_line_both_24.svg` |
| 标签 | `icon_megaphone_line_both_24.svg` |
| 功能卡片 | `icon_wallet_line_both_24.svg`、`icon_qrcode_line_both_24.svg`、`icon_bell_line_both_24.svg` |
| 页脚联系方式 | `icon_mail_line_both_24.svg`、`icon_map-pin_line_both_24.svg`（仅 Web）、`icon_chat_line_both_24.svg` |
| 主/次按钮 | 样式参照 `button_solid-bordered_modern_web_auto.html`（Get started / Learn more），用令牌变量重写，不是直接嵌入 |
| 功能卡片外观 | 样式参照 `card_stat-growth_modern_web_auto.html` 的边框卡片，重写 |

## 发现的不协调问题
1. 库里没有 **Web 导航栏**（只有侧边栏、面包屑、标签页）和 **页脚**，两者是本页临时手写，没有入库素材。
2. 图标线宽 1.5px，而 `illustration_get-started` 是上游 Stack Vectors 的 1.05px 细线、带 stroke-opacity 分层，放在一起插画明显偏细、偏淡，风格也是等轴测线稿，与自创插画（2px、平面）不统一。
3. 这张插画在 1440 宽的半屏里留白很大（画面内容只占 480×360 画布的一半左右），显得小。
4. 上游 HyperUI 按钮/卡片用的是 Tailwind `rounded-lg`（8px）+ `border-gray-100`、`indigo-600` 等 Tailwind 色，与令牌虽然数值接近，但不是令牌变量，直接嵌入会引入非令牌颜色（如 gray-100），所以本页重写。
5. 没有主题化的 Hero 配图以外的“产品截图/手机框”素材，主视觉只能用抽象插画。
