# 展示页 2026-12-30 r2 · App 表单流程（第九期）

主题：**极速达 · 订单配送与收货表单**，展示电商 / 同城配送从添加收货地址、选择配送、使用优惠券，到提交订单及失败重试的完整流程。本期类型：**App 表单流程**；下期：**组件对照板**（见 ../rotation.json）。

## 文件
- form_app_390.html / form_app_390.png：页面 390×5708，@2x 完整长图 780×11416。
- form_web_1440.html / form_web_1440.png：页面 1440×3084，@2x 完整长图 2880×6168。
- 由 _tools/build_showcase_2026-12-30_r2.py 生成，使用 _tools/shoot_fullpage.py 导出。
- 样式引用 ../../00-tokens/tokens.css，无硬编码色值和阴影。组件通过 shadow DOM 复用库内结构与样式，图标和插画从库内 SVG 内联；文案按场景替换。页面内容均为示例数据。

## 页面结构
- **App 390**：无收货地址、填写地址、选择配送、暗色确认订单、提交失败重试、提交成功，以及本轮图标对照。
- **Web 1440**：顶部流程总览；第一行为填写地址（亮色）、选择配送（暗色）、确认订单（暗色）；第二行为提交失败（亮色）、地址校验（暗色）、提交成功（暗色）；下方为桌面辅助视图和图标对照。

## 用到的库内素材（去重后共 59 个）
其中包含本轮新增素材 32 个。

### 组件（17 个）

| 素材文件 | App 390 | Web 1440 | 本轮新增 |
|---|---|---|---|
| `card_empty-state_modern_app_360x300.html` | ✓ | — | — |
| `list_item-2line_modern_app_360x72.html` | ✓ | ✓ | — |
| `nav_stepper-horizontal_modern_app_360x64.html` | ✓ | ✓ | — |
| `input_shipping-address_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `nav_sticky-action-bar_modern_app_360x72.html` | ✓ | ✓ | — |
| `radio_delivery-method_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `input_time-slot-grid_modern_app_360x120.html` | ✓ | ✓ | — |
| `card_weather-schedule_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `modal_coupon-claimed_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `card_compact-summary_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `input_comment-bar_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `checkbox_consent-agreement_modern_app_360x48.html` | ✓ | ✓ | — |
| `alert_form-error-retry_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `list_order-card_modern_app_360xauto.html` | ✓ | — | — |
| `card_carousel-banner-visual_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `card_horizontal-recommend_modern_app_360xauto.html` | ✓ | ✓ | ✓ |
| `nav_top-app-bar-small_modern_app_360x64.html` | — | ✓ | — |

### 图标（38 个）

| 素材文件 | App 390 | Web 1440 | 本轮新增 |
|---|---|---|---|
| `icon_truck_fill_both_24.svg` | ✓ | ✓ | — |
| `icon_map-pin-house_line_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_cloud-sun_line_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_plus_line_both_24.svg` | ✓ | — | — |
| `icon_history_line_both_24.svg` | ✓ | ✓ | — |
| `icon_history_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_rotate-ccw_line_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_chevron-down_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_check_line_both_24.svg` | ✓ | ✓ | — |
| `icon_map-pin-house_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_pencil_line_both_24.svg` | ✓ | ✓ | — |
| `icon_truck_line_both_24.svg` | ✓ | ✓ | — |
| `icon_flame_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_package_line_both_24.svg` | ✓ | ✓ | — |
| `icon_cloud-sun_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_ticket-check_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_shopping-bag_line_both_24.svg` | ✓ | ✓ | — |
| `icon_badge-percent_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_calendar-clock_line_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_message-square-plus_line_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_shield-check_line_both_24.svg` | ✓ | ✓ | — |
| `icon_chevron-right_line_both_24.svg` | ✓ | ✓ | — |
| `icon_check-circle_fill_both_24.svg` | ✓ | ✓ | — |
| `icon_shopping-bag_fill_both_24.svg` | ✓ | ✓ | — |
| `icon_droplet_line_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_calendar-clock_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_ticket-check_line_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_rotate-ccw_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_badge-percent_line_both_24.svg` | ✓ | ✓ | — |
| `icon_message-square-plus_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_send_line_both_24.svg` | ✓ | ✓ | — |
| `icon_send_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_compass_line_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_compass_fill_both_24.svg` | ✓ | ✓ | ✓ |
| `icon_arrow-left_line_both_24.svg` | — | ✓ | — |
| `icon_help-circle_line_both_24.svg` | — | ✓ | — |
| `icon_info_line_both_24.svg` | — | ✓ | — |
| `icon_home_line_both_24.svg` | — | ✓ | — |

### 插画（4 个）

| 素材文件 | App 390 | Web 1440 | 本轮新增 |
|---|---|---|---|
| `illustration_empty-address_line_app_360x270.svg` | ✓ | ✓ | ✓ |
| `illustration_form-submit-failed_line_app_360x270.svg` | ✓ | ✓ | ✓ |
| `illustration_order-preparing_line_app_360x270.svg` | ✓ | ✓ | — |
| `illustration_hero-social-community_line_app_390x300.svg` | ✓ | ✓ | ✓ |

## 本轮新增素材质检结果（自 2026-12-30 02:29 以来，共 38 个）
覆盖：collect 10、icons 20、components 5、illustrations 3。**检查 38 个，发现并修复 2 个素材的问题；复检 38/38 通过。**

- **命名、文件与元数据**：38 个素材命名均符合 类型_名称_风格_平台_尺寸；_meta/*.json 与 index.json 一致，素材、插画 PNG 和预览文件均存在。28 个自创素材为 MIT，license_url 指向本仓库 LICENSE；其余 10 个保留上游协议（Lucide 5 个 ISC、HyperUI 4 个 MIT、Tabler Icons 1 个 MIT）。当前素材库共 **384** 个。
- **图标（26 个）**：均为 viewBox="0 0 24 24"、currentColor，无背景底板；描边端点和拐角修复后均为 round。5 个 Lucide 线性图标根元素为 stroke-width="1.5"，内部缩放 0.9，内部描边 1.6667 用于补偿，实际仍约 1.5px，与上轮处理一致。其余线性图标描边均为 1.5。icon_badge-percent_fill_both_24 实测留白约 1.989px，属于可忽略的路径舍入误差，其余图标均满足 2px 留白。
- **组件（9 个）**：均引用 00-tokens/tokens.css，未发现硬编码色值或非 none 阴影；页面底色透明。浏览器复测亮色和暗色下的默认、悬停、按下、禁用状态均有可见区分。5 个自创卡片 / 弹层的卡片表面使用 --ui-bg 令牌，与库内既有同类组件一致。
- **插画（3 张）**：SVG 使用 currentColor，无底板和半透明效果；9 张 1x/2x/3x PNG 尺寸正确，Alpha 仅为 0 或 255，可见像素均为令牌色 #314158。

### 修复详情
- icon_cloud-sun_fill_both_24：为阳光光线描边路径补充 stroke-linejoin="round"。
- alert_form-error-retry_modern_app_360xauto：.ui-item.error-card 的红色边框覆盖了按下和禁用状态；已补充状态规则，使按下时边框为 --ui-primary-press，禁用时为 --ui-disabled-border 虚线，保留默认和悬停时的错误语义色。
- 同步更新上述两个素材的 _meta/*.json 和 index.json 备注，并重新生成 _previews/icon_cloud-sun_fill_both_24.png、_previews/alert_form-error-retry_modern_app_360xauto.png。

## 新发现缺口（已同步至 _meta/gaps-2026-12-30.md）
1. **P1 已保存地址选择列表**：确认订单页需要在多个已存地址间切换、识别默认地址并编辑或删除；本轮只能用通用双行列表 list_item-2line 展示单个地址。 建议：list_saved-addresses_modern_app_360xauto。
2. **P1 结算费用明细卡**：card_compact-summary 面向双指标和进度展示，无法逐项列出商品金额、配送费、优惠抵扣和实付金额；本轮隐藏了进度条，并把费用压缩成一行算式。 建议：card_checkout-price-breakdown_modern_app_360xauto，以及 App 商品清单组件。
3. **P1 支付方式选择**：订单确认流程缺少微信支付、支付宝、银行卡和货到付款的选择组件，本期确认页只能在未展示支付方式的情况下提交。 建议：radio_payment-method_modern_app_360xauto，以及对应支付方式图标。
4. **P1 局部暗色容器中的 --kit-* 令牌**：--kit-text 等别名只在 :root 定义，嵌套 .dark 容器内仍解析为亮色值；早期 list_item-2line 在暗色屏中的标题因此不可见。本轮仅在展示页内重新声明别名。下期组件对照板会并排展示亮暗两版，建议在此之前处理。 建议：在 00-tokens/tokens.css 的 .dark 中重新声明全部 --kit-* 颜色别名，或将早期组件统一迁移到 --ui-*。
5. **P2 专用配送备注与无法签收偏好**：现有 input_comment-bar 是社交评论栏，带表情和图片入口；订单配送需要联系不上时放快递柜、门卫代收等固定选项。 建议：textarea_delivery-note_modern_app_360xauto。
6. **P2 多优惠券选择与不可用状态**：modal_coupon-claimed 只展示单张优惠券领取成功，结算时无法切换多张券或说明未达门槛的原因。 建议：modal_coupon-selector_modern_app_360xauto。
7. **P2 地址表单字段级错误提示**：input_shipping-address 没有内置的字段下方错误文案，本轮只能标红输入框，并另放一条错误汇总提示。 建议：在 input_shipping-address 中增加字段级 error 文案，或新增 input_address-field-error_modern_app_360xauto。
8. **P2 同城骑手与优惠活动视觉素材**：库内配送图标以 truck、package 为主，缺少骑手 / 电动车、快递柜图标；优惠券场景也没有配套插画，横向推荐商品只能用放大的图标代替商品图。 建议：icon_bike_line/fill_both_24、icon_package-check_line/fill_both_24、icon_locker_line/fill_both_24、illustration_coupon-promo_line_app_360x270。
