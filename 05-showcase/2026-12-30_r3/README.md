# 展示页 2026-12-30 r3 · 组件对照板（第十期）

主题：**组件对照板（电商结算、配送与后台操作）**。本期类型：**组件对照板**；下期：**Web 落地页**（见 ../rotation.json）。

## 文件
- board_web_1440.html / board_web_1440.png：**1440×10917**，1x 完整长图。
- board_app_390.html / board_app_390.png：**390×27009**，1x 完整长图。
- 由 _tools/build_showcase_2026-12-30_r3.py 生成，使用 _tools/shoot_fullpage.py 和 headless Chrome 命令行导出。
- 样式引用 ../../00-tokens/tokens.css。组件通过 Shadow DOM 复用库内 HTML/CSS，图标与插画内联库内 SVG；Web 四列展示时按比例缩放原本 360px 宽的组件。页面内容均为示例数据。

## 页面结构
- 两页均依次展示：亮暗设计令牌、3 张新增插画、13 组（26 个）新增 Line / Fill 图标、9 个新增组件、库内基础按钮与步骤条。
- **Web 1440**：9 个新增组件全部展示亮色、暗色下的 default / hover / active / disabled，共 72 个实例。
- **App 390**：9 个新增组件均展示亮色四态和暗色默认态；地址列表另展示暗色四态，共 48 个新增组件实例。

## 本轮新增素材质检结果（自 2026-12-30T10:10:19+0800 以来，共 38 个）
覆盖：collect 10、icons 20、components 5、illustrations 3。**检查 38 个，发现并修复 21 项问题，涉及 20 个素材；复检 38/38 通过。**

### 修复详情
- icon_shield-alert_fill_both_24：盾牌底部原到 22.29px，底部留白不足 2px。已将图形缩放为 0.98 并居中，修复后纵向范围为 2.18–21.81px；同步更新 _meta 和 index.json 备注。
- icons 环节新增的 20 个图标原先只有合集预览，缺少 _previews/<素材名>.png 单图预览。已补齐全部 20 张，其中修复后的盾牌图标使用修复后的 SVG 生成。
- 组件和插画未修改，因此无需重新导出组件或插画 PNG。

### 复检内容
- **文件、命名与元数据**：38 个素材文件齐全，命名符合 类型_名称_风格_平台_尺寸；_meta/*.json 与 index.json 完整一致。28 个自创素材均为 source=self-made、license=MIT，license_url 指向本仓库 LICENSE；10 个收集素材保留上游协议。当前共 **422** 个素材。
- **图标（26 个）**：均为 viewBox 0 0 24 24、currentColor，无背景底板；线性图标实际描边为 1.5px，端点和拐角为 round。6 个收集的线性图标内部缩放 0.9，内部描边 1.6667 用于补偿缩放，实际描边仍为 1.5px。
- **组件（9 个）**：仅使用 00-tokens 变量，无硬编码色值、阴影或半透明效果，页面底色透明。5 个自创组件的卡片表面沿用 --ui-bg 令牌。亮暗主题下 default / hover / active / disabled 均有可见区分；收集的 4 个组件通过祖先元素的 .dark 切换暗色。
- **插画（3 张）**：SVG 使用 currentColor，无底板和半透明效果；9 张 1x/2x/3x PNG 尺寸正确，Alpha 仅为 0 或 255，可见像素均为令牌色 #314158。
- **导出图**：检查两张导出图，未发现截断、重叠、破图或白色描边；本地引用均可访问。

## 使用的库内素材（去重后共 40 个）
Web 40 个，App 40 个；两页均包含本轮全部 38 个新增素材。另引用 00-tokens/tokens.css 与 00-tokens/tokens.json。

### 组件（11 个）

| 素材文件 | Web 1440 | App 390 | 来源 | 本轮新增 |
|---|---|---|---|---|
| [02-components/button/button_primary-secondary_modern_web_auto.html](../../02-components/button/button_primary-secondary_modern_web_auto.html) | ✓ | ✓ | self-made | — |
| [02-components/card/card_checkout-price-breakdown_modern_app_360xauto.html](../../02-components/card/card_checkout-price-breakdown_modern_app_360xauto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/form/input_address-field-error_modern_app_360xauto.html](../../02-components/form/input_address-field-error_modern_app_360xauto.html) | ✓ | ✓ | self-made | ✓ |
| [02-components/data-display/list_checkout-items_modern_app_360xauto.html](../../02-components/data-display/list_checkout-items_modern_app_360xauto.html) | ✓ | ✓ | self-made | ✓ |
| [02-components/data-display/list_saved-addresses_modern_app_360xauto.html](../../02-components/data-display/list_saved-addresses_modern_app_360xauto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/feedback/modal_coupon-selector_modern_app_360xauto.html](../../02-components/feedback/modal_coupon-selector_modern_app_360xauto.html) | ✓ | ✓ | self-made | ✓ |
| [02-components/navigation/nav_bulk-action-bar_modern_web_360xauto.html](../../02-components/navigation/nav_bulk-action-bar_modern_web_360xauto.html) | ✓ | ✓ | self-made | ✓ |
| [02-components/navigation/nav_stepper-horizontal_modern_app_360x64.html](../../02-components/navigation/nav_stepper-horizontal_modern_app_360x64.html) | ✓ | ✓ | self-made | — |
| [02-components/form/radio_payment-method_modern_app_360xauto.html](../../02-components/form/radio_payment-method_modern_app_360xauto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/form/textarea_delivery-note_modern_app_360xauto.html](../../02-components/form/textarea_delivery-note_modern_app_360xauto.html) | ✓ | ✓ | HyperUI | ✓ |
| [02-components/feedback/tooltip_notification-popover_modern_web_360xauto.html](../../02-components/feedback/tooltip_notification-popover_modern_web_360xauto.html) | ✓ | ✓ | self-made | ✓ |

### 图标（26 个）

| 素材文件 | Web 1440 | App 390 | 来源 | 本轮新增 |
|---|---|---|---|---|
| [01-icons/fill/icon_banknote_fill_both_24.svg](../../01-icons/fill/icon_banknote_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_banknote_line_both_24.svg](../../01-icons/line/icon_banknote_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/fill/icon_bike_fill_both_24.svg](../../01-icons/fill/icon_bike_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_bike_line_both_24.svg](../../01-icons/line/icon_bike_line_both_24.svg) | ✓ | ✓ | Tabler Icons | ✓ |
| [01-icons/fill/icon_coins_fill_both_24.svg](../../01-icons/fill/icon_coins_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_coins_line_both_24.svg](../../01-icons/line/icon_coins_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_credit-card_fill_both_24.svg](../../01-icons/fill/icon_credit-card_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_credit-card_line_both_24.svg](../../01-icons/line/icon_credit-card_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/fill/icon_landmark_fill_both_24.svg](../../01-icons/fill/icon_landmark_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_landmark_line_both_24.svg](../../01-icons/line/icon_landmark_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/fill/icon_locker_fill_both_24.svg](../../01-icons/fill/icon_locker_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_locker_line_both_24.svg](../../01-icons/line/icon_locker_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_package-check_fill_both_24.svg](../../01-icons/fill/icon_package-check_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_package-check_line_both_24.svg](../../01-icons/line/icon_package-check_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/fill/icon_percent_fill_both_24.svg](../../01-icons/fill/icon_percent_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_percent_line_both_24.svg](../../01-icons/line/icon_percent_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_receipt-text_fill_both_24.svg](../../01-icons/fill/icon_receipt-text_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_receipt-text_line_both_24.svg](../../01-icons/line/icon_receipt-text_line_both_24.svg) | ✓ | ✓ | Lucide | ✓ |
| [01-icons/fill/icon_scan-line_fill_both_24.svg](../../01-icons/fill/icon_scan-line_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_scan-line_line_both_24.svg](../../01-icons/line/icon_scan-line_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_shield-alert_fill_both_24.svg](../../01-icons/fill/icon_shield-alert_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_shield-alert_line_both_24.svg](../../01-icons/line/icon_shield-alert_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_store_fill_both_24.svg](../../01-icons/fill/icon_store_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_store_line_both_24.svg](../../01-icons/line/icon_store_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/fill/icon_tag_fill_both_24.svg](../../01-icons/fill/icon_tag_fill_both_24.svg) | ✓ | ✓ | self-made | ✓ |
| [01-icons/line/icon_tag_line_both_24.svg](../../01-icons/line/icon_tag_line_both_24.svg) | ✓ | ✓ | self-made | ✓ |

### 插画（3 个）

| 素材文件 | Web 1440 | App 390 | 来源 | 本轮新增 |
|---|---|---|---|---|
| [03-illustrations/hero/illustration_card-destination-thumb_line_app_320x240.svg](../../03-illustrations/hero/illustration_card-destination-thumb_line_app_320x240.svg) | ✓ | ✓ | self-made | ✓ |
| [03-illustrations/hero/illustration_coupon-promo_line_app_360x270.svg](../../03-illustrations/hero/illustration_coupon-promo_line_app_360x270.svg) | ✓ | ✓ | self-made | ✓ |
| [03-illustrations/hero/illustration_hero-daily-health_line_app_390x300.svg](../../03-illustrations/hero/illustration_hero-daily-health_line_app_390x300.svg) | ✓ | ✓ | self-made | ✓ |

## 拼装发现的新缺口

1. **P1 Web 桌面宽屏结算区**：本轮 7 个地址、商品、费用、优惠券和支付组件均为 App 360px。缺少 Web 双栏结算组件（左侧商品与地址、右侧费用摘要），下期 Web 落地页展示桌面端产品界面时只能缩放或重复使用窄卡片。
2. **P1 下期 Web 落地页的下载与促销 CTA**：库内已有 download、qrcode 图标，但缺少组合了应用商店入口、二维码和优惠活动信息的落地页 CTA 组件；也缺少 Web 邮箱订阅 / 预约演示表单。
3. **P2 Web 全宽批量操作工具栏**：nav_bulk-action-bar_modern_web_360xauto 和 tooltip_notification-popover_modern_web_360xauto 虽标记为 Web，仍按 360px 设计。缺少可横跨桌面表格的批量操作栏，以及适合 Web 落地页的宽屏功能对比表。
4. **P2 优惠券与支付异常状态**：优惠券选择弹层只有存在可用券的示例，缺少无可用优惠券、优惠券全部过期，以及支付失败 / 支付处理中对应的组件和插画。
5. **P2 电商与同城配送 Web 主视觉插画**：本轮 3 张插画均为 App 尺寸，库内 Web 主视觉尚无电商结算或同城配送主题；下期若制作此类落地页，需要一张 960×600 的宽幅插画。
6. **P2 暗色语义色令牌**：--ui-danger、--ui-success 在暗色主题中未单独定义，费用明细和地址错误提示中的小号红色、绿色文字在深色背景上偏暗。建议补充暗色语义色及其浅底令牌。

下期展示页：**Web 落地页**。
