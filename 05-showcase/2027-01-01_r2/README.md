# 展示页 2027-01-01_r2 · Web 落地页（第十六期）

主题：**DesignKit Cloud**（一体化 SaaS 协作、集成与产品交付平台）。本期类型：**Web 落地页**；下期：**Web 后台**（见 `../rotation.json`）。

## 文件
- `landing_web_1440.html` / `landing_web_1440.png`：**1440×7403**，1x 完整长图。
- `landing_app_390.html` / `landing_app_390.png`：**390×11050**，1x 完整长图。
- 由 `_tools/build_showcase_2027-01-01_r2.py` 生成，使用 `_tools/shoot_fullpage.py` 通过 headless Chrome 导出。
- 样式引用 `../../00-tokens/tokens.css`。组件通过 Shadow DOM 复用库内 HTML/CSS，图标与插画直接内联库内透明 SVG。390px 页面增加展示层响应式样式，功能对比表改为分组布局。页面品牌、数据与价格均为示例。

## 页面结构
1. **顶部公告与导航**：`alert_announcement-bar`、`nav_landing-header`。
2. **Hero 主视觉与线索留资**：`illustration_hero-saas-platform` 640×400 与 `input_lead-capture-bar`。
3. **客户字标墙**：复用 `card_logo-cloud`。
4. **核心产品能力**：`card_feature-highlights`。
5. **整合与功能对比**：`illustration_feature-comparison` 与既有 `table_feature-comparison`。
6. **暗色主题 · 能力图标**：13 组、共 26 个新增 Line / Fill 图标。
7. **价格估算与定价方案**：`slider_pricing-estimator` 与 `card_pricing-tiers`。
8. **产品路线图**：`timeline_product-roadmap`。
9. **暗色主题 · 安全合规与客户评价**：`illustration_security-compliance`、`card_testimonial-metrics`。
10. **分类常见问题**：`accordion_faq-categorized`。
11. **暗色主题 · 底部订阅与页脚**：暗色 `input_lead-capture-bar` 与既有 `footer_saas-columns`。

## 本轮新增素材质检结果（自 2027-01-01T06:57:19+0800 以来，共 38 个）
覆盖：collect 9、icons 21、components 5、illustrations 3。**检查 38 个，发现并修复 5 个素材的 5 项问题；复检 38/38 通过。**

### 修复详情
- **`accordion_faq-categorized_modern_web_auto`**：亮暗两版禁用态中的信息徽标与选中分类标签未应用禁用文字色；选中标签在浅色禁用背景上为白色文字，难以辨认。.badge.info / .tab.is-selected 的选择器优先级高于通用禁用态规则。 修复：增加针对禁用态的 .tab.is-selected 和 .badge.info 规则，统一使用 --ui-disabled-fg、--ui-disabled-bg、--ui-disabled-border；已按原尺寸重新生成单图预览，保留原采集来源与协议。
- **`alert_announcement-bar_modern_web_auto`**：亮暗两版禁用态中的版本信息徽标仍保留信息色，未应用禁用文字色。.badge.info / .tab.is-selected 的选择器优先级高于通用禁用态规则。 修复：增加针对禁用态的 .tab.is-selected 和 .badge.info 规则，统一使用 --ui-disabled-fg、--ui-disabled-bg、--ui-disabled-border；已按原尺寸重新生成单图预览，保留原采集来源与协议。
- **`card_pricing-tiers_modern_web_auto`**：亮暗两版禁用态中的信息徽标与选中的月付标签未应用禁用文字色；选中标签在浅色禁用背景上为白色文字，难以辨认。.badge.info / .tab.is-selected 的选择器优先级高于通用禁用态规则。 修复：增加针对禁用态的 .tab.is-selected 和 .badge.info 规则，统一使用 --ui-disabled-fg、--ui-disabled-bg、--ui-disabled-border；已按原尺寸重新生成单图预览，保留原采集来源与协议。
- **`card_testimonial-metrics_modern_web_auto`**：亮暗两版禁用态中的“客户案例”徽标仍保留信息色，未应用禁用文字色。.badge.info / .tab.is-selected 的选择器优先级高于通用禁用态规则。 修复：增加针对禁用态的 .tab.is-selected 和 .badge.info 规则，统一使用 --ui-disabled-fg、--ui-disabled-bg、--ui-disabled-border；已按原尺寸重新生成单图预览，保留原采集来源与协议。
- **`slider_pricing-estimator_modern_web_auto`**：亮暗两版禁用态的滑块按钮 .pe-thumb 未指定文字颜色，浏览器默认计算色为半透明 rgba(16, 16, 16, 0.3)；该按钮本身无可见文字。 修复：为 .pe-thumb 指定 color: var(--ui-text)，禁用态指定 color: var(--ui-disabled-fg)，并更新单图预览时间戳（滑块无文字，预览画面不变）。

### 复检内容
- **文件、命名与元数据**：38 个素材的源文件、元数据及预览齐全，命名符合 `类型_名称_风格_平台_尺寸`；`_meta/*.json` 与 `index.json` 一致。自创素材保留 MIT 协议及仓库 LICENSE 链接，收集素材保留 Lucide ISC、HyperUI MIT、Flowbite MIT 原协议。当前总数 **647**。
- **图标（26 个）**：全部为 `viewBox="0 0 24 24"`、`currentColor`、透明底无背景底板；含描边的实际边界均满足 2px 留白。线性图标实际描边为 1.5px（收集图标缩放后已补偿），端点与拐角为 round。
- **组件（9 个）**：仅使用 `00-tokens` 变量，无硬编码颜色、无半透明阴影；透明页面底层，默认、悬停、按下、禁用四态及亮暗两版完整，禁用态文字复检通过。
- **插画（3 张）**：SVG 使用设计令牌规定的 `currentColor`、2px 描边及圆角，透明底；9 张 1x/2x/3x PNG 尺寸正确，四角透明，Alpha 仅含 0 或 255，可见像素均为 `#314158`。
- **导出截图**：已目视检查 Web 1440 与 App 390 截图；首次导出发现移动端截图截断页脚，固定 App 页面宽度为 390px 后重新导出，现两张长图均完整。

## 引用的库内素材（合计 41 个）
包含本轮全部 38 个新增素材及 3 个既有组件；另引用 `00-tokens/tokens.css`。

| 素材文件 | Web 1440 | App 390 | 来源 | 本轮新增 |
|---|---|---|---|---|
| [02-components/feedback/alert_announcement-bar_modern_web_auto.html](../../02-components/feedback/alert_announcement-bar_modern_web_auto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/navigation/nav_landing-header_modern_web_auto.html](../../02-components/navigation/nav_landing-header_modern_web_auto.html) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_blocks_line_both_24.svg](../../01-icons/line/icon_blocks_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/line/icon_feather_line_both_24.svg](../../01-icons/line/icon_feather_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_badge-check_fill_both_24.svg](../../01-icons/fill/icon_badge-check_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_monitor-smartphone_line_both_24.svg](../../01-icons/line/icon_monitor-smartphone_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [03-illustrations/hero/illustration_hero-saas-platform_line_web_640x400.svg](../../03-illustrations/hero/illustration_hero-saas-platform_line_web_640x400.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_gauge_line_both_24.svg](../../01-icons/line/icon_gauge_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/line/icon_git-commit_line_both_24.svg](../../01-icons/line/icon_git-commit_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_cast_line_both_24.svg](../../01-icons/line/icon_cast_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [02-components/input/input_lead-capture-bar_modern_web_auto.html](../../02-components/input/input_lead-capture-bar_modern_web_auto.html) | ✓ | ✓ | self-made | ✓ |
| [02-components/card/card_logo-cloud_modern_web_auto.html](../../02-components/card/card_logo-cloud_modern_web_auto.html) | ✓ | ✓ | Pixeliro DesignKit | — |
| [02-components/card/card_feature-highlights_modern_web_auto.html](../../02-components/card/card_feature-highlights_modern_web_auto.html) | ✓ | ✓ | self-made | ✓ |
| [03-illustrations/hero/illustration_feature-comparison_line_web_480x360.svg](../../03-illustrations/hero/illustration_feature-comparison_line_web_480x360.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_puzzle_line_both_24.svg](../../01-icons/line/icon_puzzle_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_messages-square_line_both_24.svg](../../01-icons/line/icon_messages-square_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [02-components/table/table_feature-comparison_modern_web_auto.html](../../02-components/table/table_feature-comparison_modern_web_auto.html) | ✓ | ✓ | HyperUI | — |
| [01-icons/fill/icon_gauge_fill_both_24.svg](../../01-icons/fill/icon_gauge_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_blocks_fill_both_24.svg](../../01-icons/fill/icon_blocks_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_monitor-smartphone_fill_both_24.svg](../../01-icons/fill/icon_monitor-smartphone_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_git-pull-request_line_both_24.svg](../../01-icons/line/icon_git-pull-request_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/fill/icon_git-pull-request_fill_both_24.svg](../../01-icons/fill/icon_git-pull-request_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_milestone_line_both_24.svg](../../01-icons/line/icon_milestone_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/fill/icon_milestone_fill_both_24.svg](../../01-icons/fill/icon_milestone_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_funnel_line_both_24.svg](../../01-icons/line/icon_funnel_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_funnel_fill_both_24.svg](../../01-icons/fill/icon_funnel_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_feather_fill_both_24.svg](../../01-icons/fill/icon_feather_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_puzzle_fill_both_24.svg](../../01-icons/fill/icon_puzzle_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_cast_fill_both_24.svg](../../01-icons/fill/icon_cast_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_git-commit_fill_both_24.svg](../../01-icons/fill/icon_git-commit_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_messages-square_fill_both_24.svg](../../01-icons/fill/icon_messages-square_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_badge-check_line_both_24.svg](../../01-icons/line/icon_badge-check_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_message-square-quote_line_both_24.svg](../../01-icons/line/icon_message-square-quote_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_message-square-quote_fill_both_24.svg](../../01-icons/fill/icon_message-square-quote_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [02-components/form/slider_pricing-estimator_modern_web_auto.html](../../02-components/form/slider_pricing-estimator_modern_web_auto.html) | ✓ | ✓ | self-made | ✓ |
| [02-components/card/card_pricing-tiers_modern_web_auto.html](../../02-components/card/card_pricing-tiers_modern_web_auto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/data-display/timeline_product-roadmap_modern_web_auto.html](../../02-components/data-display/timeline_product-roadmap_modern_web_auto.html) | ✓ | ✓ | self-made | ✓ |
| [03-illustrations/hero/illustration_security-compliance_line_both_480x360.svg](../../03-illustrations/hero/illustration_security-compliance_line_both_480x360.svg) | ✓ | ✓ | self-made | ✓ |
| [02-components/card/card_testimonial-metrics_modern_web_auto.html](../../02-components/card/card_testimonial-metrics_modern_web_auto.html) | ✓ | ✓ | Flowbite | ✓ |
| [02-components/data-display/accordion_faq-categorized_modern_web_auto.html](../../02-components/data-display/accordion_faq-categorized_modern_web_auto.html) | ✓ | ✓ | Flowbite | ✓ |
| [02-components/navigation/footer_saas-columns_modern_web_auto.html](../../02-components/navigation/footer_saas-columns_modern_web_auto.html) | ✓ | ✓ | HyperUI | — |

## 拼装中发现的新缺口
已有素材核实：多栏页脚已有 `footer_columns_modern_web_auto`、`footer_saas-columns_modern_web_auto`；客户 Logo 墙已有 `card_logo-cloud_modern_web_auto`（现为文字字标）。本轮已直接复用这些素材，因此不将 Web 页脚和客户 Logo 墙记为缺失。

1. **多客户行业案例卡片**（P1）：库内已有 `card_testimonial_modern_web_auto` 与 `card_testimonial-metrics_modern_web_auto`，可展示单条评价及指标，但缺少包含行业、业务挑战、解决方案与成果的多案例网格或轮播 `card_case-studies_modern_web_auto`。
2. **第三方集成生态与开发者代码示例**（P1）：现有 `blocks`、`puzzle`、`webhook` 等图标可表示集成能力，但缺少展示第三方集成目录的 `card_integrations-grid_modern_web_auto`，以及可切换语言并复制代码的 `card_code-quickstart_modern_web_auto`。
3. **移动端专用落地页组件**（P1）：本轮 9 个组件均为 `web` 端；库内没有 `app` / `both` 端的落地页导航、分类 FAQ、多档定价与功能对比表。390px 页面需额外编写响应式覆盖，`table_feature-comparison_modern_web_auto` 原表格在窄屏下逐字换行，本轮在展示页内改为分组布局。建议补充 `table_feature-comparison_modern_app_390xauto`、`footer_saas-compact_modern_app_390xauto` 和带可展开菜单的移动端落地页导航。
4. **产品演示视频与落地页底部转化区**（P2）：现有 `card_app-download-cta_modern_web_auto` 仅面向 App 下载，`nav_stepper-horizontal_modern_web_auto` 为通用步骤条。缺少产品演示视频预览 `card_demo-video_modern_web_auto`，以及页面底部的通用试用转化横幅 `card_final-cta_modern_web_auto`。
5. **集成生态插画与常用行动图标**（P2）：57 张插画中尚无第三方集成生态、自动化工作流主题插画，建议补充 `illustration_integrations-ecosystem_line_web_480x360`；图标缺少 `arrow-right`、`menu`、`workflow`、`handshake` 的 line / fill 版本，Hero 主次按钮因此使用 `feather` 和 `blocks` 代替常规前进箭头。

详细记录见 [`_meta/gaps-2027-01-01.md`](../../_meta/gaps-2027-01-01.md)。
