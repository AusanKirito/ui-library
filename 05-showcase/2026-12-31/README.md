# 展示页 2026-12-31 · Web 落地页（第十一期）

主题：**迅达云商 SwiftCommerce**（虚构的电商极速结算与同城即时履约 SaaS 平台）。本期类型：**Web 落地页**；下期：**Web 后台**（见 ../rotation.json）。

## 文件
- `landing_web_1440.html` / `landing_web_1440.png`：**1440×4973**，1x 完整长图。
- `landing_app_390.html` / `landing_app_390.png`：**390×7851**，1x 完整长图。
- 由 `_tools/build_showcase_2026-12-31.py` 生成，使用 `_tools/shoot_fullpage.py` 通过 headless Chrome 导出。
- 样式引用 `../../00-tokens/tokens.css`，组件通过 Shadow DOM 原样嵌入库内 HTML/CSS，图标与插画直接内联库内透明 SVG。页面品牌、数据与价格均为示例。

## 页面结构
1. **顶部导航与 Hero 主视觉**：嵌入本轮新增 `card_hero-metrics-strip_modern_web_auto`、主次 CTA 按钮与 960×600 主视觉线稿插画 `illustration_hero-express-checkout_line_web_960x600`。
2. **合规与安全信任背书横幅**：嵌入 `card_trust-banner_modern_web_auto`（ISO 27001 / 等保三级 / PCI-DSS / 7×24 / 全国节点）。
3. **核心产品能力与成对图标带**：6 项能力卡片 + 8 组新增 Line / Fill 成对图标展示。
4. **双栏结算与商家批量履约预览**：嵌入 `card_checkout-two-column_modern_web_auto` 与 `nav_bulk-action-toolbar_modern_web_auto`。
5. **暗色主题 · 支付与卡券异常兜底（`.dark`）**：暗色面板下嵌入 `modal_payment-status_modern_both_auto`、`card_coupon-empty-expired_modern_app_360xauto`，并搭配 `illustration_payment-failed_line_both_480x360` 与 `illustration_empty-coupons_line_both_480x360`。
6. **版本与功能对比表**：嵌入 `table_feature-comparison_modern_web_auto`。
7. **移动端 App 下载 CTA**：嵌入 `card_app-download-cta_modern_web_auto`。
8. **预约产品演示与更新订阅**：嵌入 `input_newsletter-demo_modern_web_auto`。
9. **多栏页脚**：基于 00-tokens 变量构建。

## 本轮新增素材质检结果（自 2026-12-30T17:29:53+0800 以来，共 38 个）
覆盖：collect 10、icons 20、components 5、illustrations 3。**检查 38 个，发现并修复 10 个素材的 10 项问题；复检 38/38 通过。**

### 修复详情
- **补齐 10 张单图预览 PNG**：最新一轮 `collect` 新增的 6 个线性图标（`icon_smartphone_line_both_24`、`icon_laptop_line_both_24`、`icon_rocket_line_both_24`、`icon_sparkles_line_both_24`、`icon_zap_line_both_24`、`icon_globe_line_both_24`）与 4 个 HyperUI Web 组件（`card_app-download-cta_modern_web_auto`、`input_newsletter-demo_modern_web_auto`、`table_feature-comparison_modern_web_auto`、`card_checkout-two-column_modern_web_auto`）缺少 `_previews/<素材名>.png` 单图预览，已全部按规范补齐（图标 320×320 亮暗对照图，Web 组件 1040px 全宽预览图）。

### 复检内容
- **文件、命名与元数据**：38 个素材文件齐全，命名全部符合 `类型_名称_风格_平台_尺寸`；`_meta/*.json` 与 `index.json` 完全一致，license / license_url 完整。当前总数 **460**。
- **图标（26 个）**：全部为 `viewBox="0 0 24 24"`、`currentColor`、透明底无底板；经 headless Chrome `getBBox()` 实测，26 个图标图形均严格落在 2px 留白安全区内（0 个越界）；线性图标为 1.5px 描边与 round 端点/拐角。
- **组件（9 个）**：全部引用 `00-tokens/tokens.css`，仅使用合法令牌变量（0 个未定义变量、0 个硬编码色值、0 个非 none 阴影），透明背景，四态齐全，支持 `.dark` 暗色切换。
- **插画（3 张）**：SVG 使用 `currentColor`、透明底、无半透明属性；9 张 1x/2x/3x PNG 尺寸正确，四角透明，Alpha 通道严格二值化（仅 0 或 255）。
- **导出截图**：已目视核查 Web 1440 与 App 390 两张整页截图，排版对齐、无截断、无重叠、无破图。

## 引用的库内素材（合计 34 个）
另引用 `00-tokens/tokens.css`。

| 素材文件 | Web 1440 | App 390 | 来源 | 本轮新增 |
|---|---|---|---|---|
| [01-icons/fill/icon_rocket_fill_both_24.svg](../../01-icons/fill/icon_rocket_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_zap_fill_both_24.svg](../../01-icons/fill/icon_zap_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [02-components/card/card_hero-metrics-strip_modern_web_auto.html](../../02-components/card/card_hero-metrics-strip_modern_web_auto.html) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_sparkles_fill_both_24.svg](../../01-icons/fill/icon_sparkles_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_rocket_line_both_24.svg](../../01-icons/line/icon_rocket_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/line/icon_laptop_line_both_24.svg](../../01-icons/line/icon_laptop_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [03-illustrations/hero/illustration_hero-express-checkout_line_web_960x600.svg](../../03-illustrations/hero/illustration_hero-express-checkout_line_web_960x600.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_globe_line_both_24.svg](../../01-icons/line/icon_globe_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [02-components/card/card_trust-banner_modern_web_auto.html](../../02-components/card/card_trust-banner_modern_web_auto.html) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_zap_line_both_24.svg](../../01-icons/line/icon_zap_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/line/icon_cloud_line_both_24.svg](../../01-icons/line/icon_cloud_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_code_line_both_24.svg](../../01-icons/line/icon_code_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_cpu_line_both_24.svg](../../01-icons/line/icon_cpu_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_bar-chart-2_line_both_24.svg](../../01-icons/line/icon_bar-chart-2_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_smartphone_line_both_24.svg](../../01-icons/line/icon_smartphone_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/line/icon_sparkles_line_both_24.svg](../../01-icons/line/icon_sparkles_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/fill/icon_globe_fill_both_24.svg](../../01-icons/fill/icon_globe_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_terminal_line_both_24.svg](../../01-icons/line/icon_terminal_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_terminal_fill_both_24.svg](../../01-icons/fill/icon_terminal_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_layers_line_both_24.svg](../../01-icons/line/icon_layers_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_layers_fill_both_24.svg](../../01-icons/fill/icon_layers_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_pie-chart_line_both_24.svg](../../01-icons/line/icon_pie-chart_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_pie-chart_fill_both_24.svg](../../01-icons/fill/icon_pie-chart_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_laptop_fill_both_24.svg](../../01-icons/fill/icon_laptop_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_smartphone_fill_both_24.svg](../../01-icons/fill/icon_smartphone_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [02-components/card/card_checkout-two-column_modern_web_auto.html](../../02-components/card/card_checkout-two-column_modern_web_auto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/navigation/nav_bulk-action-toolbar_modern_web_auto.html](../../02-components/navigation/nav_bulk-action-toolbar_modern_web_auto.html) | ✓ | ✓ | self-made | ✓ |
| [02-components/feedback/modal_payment-status_modern_both_auto.html](../../02-components/feedback/modal_payment-status_modern_both_auto.html) | ✓ | ✓ | self-made | ✓ |
| [03-illustrations/error-state/illustration_payment-failed_line_both_480x360.svg](../../03-illustrations/error-state/illustration_payment-failed_line_both_480x360.svg) | ✓ | ✓ | self-made | ✓ |
| [02-components/card/card_coupon-empty-expired_modern_app_360xauto.html](../../02-components/card/card_coupon-empty-expired_modern_app_360xauto.html) | ✓ | ✓ | self-made | ✓ |
| [03-illustrations/empty-state/illustration_empty-coupons_line_both_480x360.svg](../../03-illustrations/empty-state/illustration_empty-coupons_line_both_480x360.svg) | ✓ | ✓ | self-made | ✓ |
| [02-components/table/table_feature-comparison_modern_web_auto.html](../../02-components/table/table_feature-comparison_modern_web_auto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/card/card_app-download-cta_modern_web_auto.html](../../02-components/card/card_app-download-cta_modern_web_auto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/input/input_newsletter-demo_modern_web_auto.html](../../02-components/input/input_newsletter-demo_modern_web_auto.html) | ✓ | ✓ | HyperUI | ✓ |
