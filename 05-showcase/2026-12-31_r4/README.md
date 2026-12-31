# 展示页 2026-12-31_r4 · App 表单流程（第十四期）

主题：**安行预约**，一个虚构的实名认证与服务预约 App，展示实名认证、预约资料、签署核对、提交审核，以及校验反馈、草稿保存和会话恢复分支。本期类型：**App 表单流程**；下期：**组件对照板**（2027-01-01，见 `../rotation.json`）。

## 文件与截图说明
- `form_app_390.html` / `form_app_390.png`：**390×6839**，390px 宽，1x 完整长图，包含四个主步骤及校验、草稿、暗色会话过期分支。
- `form_web_1440.html` / `form_web_1440.png`：**1440×5679**，1440px 宽，1x 完整长图，包含多步表单总览、分支状态、暗色组件、交互状态及全部本轮新增图标。
- 由 `_tools/build_showcase_2026-12-31_r4.py` 生成，使用 `_tools/shoot_fullpage.py` 通过 headless Chrome 导出。两张截图均已目视检查。
- 样式引用 `../../00-tokens/tokens.css`。组件通过 Shadow DOM 嵌入库内 HTML/CSS；图标与插画内联库内透明 SVG。Web 版复用 **52** 个库内素材，App 版复用 **34** 个，两页合计 **53** 个。页面品牌与数据均为示例。

## 本轮新增素材质检结果

自 2026-12-31T16:03:00+0800 以来新增 **37** 个素材（collect 9、icons 20、components 5、illustrations 3）。**检查 37 个，发现 0 个问题，修复 0 个；37/37 全部通过。**

- **图标（26 个）**：均为 24×24 viewBox、currentColor、透明底，无实底背景矩形；13 个 line 图标使用 round 端点与拐角。13 个 fill 图标由纯填充路径构成，没有描边，沿用库内面性图标的写法。
- **插画（3 张）**：SVG 使用 currentColor，无背景底板，局部矩形为线稿图形；9 张 1x/2x/3x PNG 尺寸正确、底色透明，Alpha 仅为 0 或 255，可见像素均为统一的深色，无白色边缘。
- **组件（8 个）**：页面为透明底，无半透明阴影或硬编码色值，仅使用 00-tokens 变量；亮色和暗色版本均包含默认、悬停、按下、禁用四态。
- **命名、元数据与索引**：命名符合规范；元数据字段完整，引用文件均存在；_meta 与 index.json 一致。自创素材为 MIT，Lucide 为 ISC，Flowbite 与 HyperUI 为 MIT。当前共 **571** 个素材，无重复条目，分类与来源统计一致。

## 用到的库内素材（共 53 个）

### 组件（14 个）

- [`input_identity-document_modern_app_360xauto`](../../02-components/input/input_identity-document_modern_app_360xauto.html)（本轮新增） · App、Web
- [`nav_sticky-action-bar_modern_app_360x72`](../../02-components/navigation/nav_sticky-action-bar_modern_app_360x72.html) · App、Web
- [`nav_top-app-bar-small_modern_app_360x64`](../../02-components/navigation/nav_top-app-bar-small_modern_app_360x64.html) · App、Web
- [`nav_stepper-horizontal_modern_app_360x64`](../../02-components/navigation/nav_stepper-horizontal_modern_app_360x64.html) · App、Web
- [`input_date-range_modern_app_360xauto`](../../02-components/form/input_date-range_modern_app_360xauto.html)（本轮新增） · App、Web
- [`input_repeatable-fields_modern_app_360xauto`](../../02-components/form/input_repeatable-fields_modern_app_360xauto.html)（本轮新增） · App、Web
- [`input_tag-entry_modern_app_360xauto`](../../02-components/form/input_tag-entry_modern_app_360xauto.html)（本轮新增） · App、Web
- [`input_signature-pad_modern_app_360xauto`](../../02-components/form/input_signature-pad_modern_app_360xauto.html)（本轮新增） · App、Web
- [`card_form-review_modern_app_360xauto`](../../02-components/card/card_form-review_modern_app_360xauto.html)（本轮新增） · App、Web
- [`checkbox_consent-agreement_modern_app_360x48`](../../02-components/form/checkbox_consent-agreement_modern_app_360x48.html) · App、Web
- [`button_filled_modern_app_160x40`](../../02-components/button/button_filled_modern_app_160x40.html) · App、Web
- [`button_outlined_modern_app_160x40`](../../02-components/button/button_outlined_modern_app_160x40.html) · App、Web
- [`alert_form-validation-summary_modern_app_360xauto`](../../02-components/feedback/alert_form-validation-summary_modern_app_360xauto.html)（本轮新增） · App、Web
- [`modal_form-draft-exit_modern_app_360xauto`](../../02-components/feedback/modal_form-draft-exit_modern_app_360xauto.html)（本轮新增） · App、Web

### 图标（36 个）

- [`icon_file-signature_line_both_24`](../../01-icons/line/icon_file-signature_line_both_24.svg)（本轮新增） · App、Web
- [`icon_scan-text_line_both_24`](../../01-icons/line/icon_scan-text_line_both_24.svg)（本轮新增） · App、Web
- [`icon_save_line_both_24`](../../01-icons/line/icon_save_line_both_24.svg)（本轮新增） · App、Web
- [`icon_chevron-right_line_both_24`](../../01-icons/line/icon_chevron-right_line_both_24.svg) · App、Web
- [`icon_sun_line_both_24`](../../01-icons/line/icon_sun_line_both_24.svg) · App、Web
- [`icon_wifi_line_both_24`](../../01-icons/line/icon_wifi_line_both_24.svg)（本轮新增） · App、Web
- [`icon_battery_fill_both_24`](../../01-icons/fill/icon_battery_fill_both_24.svg)（本轮新增） · App、Web
- [`icon_arrow-left_line_both_24`](../../01-icons/line/icon_arrow-left_line_both_24.svg) · App、Web
- [`icon_history_line_both_24`](../../01-icons/line/icon_history_line_both_24.svg) · App、Web
- [`icon_help-circle_line_both_24`](../../01-icons/line/icon_help-circle_line_both_24.svg) · App、Web
- [`icon_check_line_both_24`](../../01-icons/line/icon_check_line_both_24.svg) · App、Web
- [`icon_undo-2_line_both_24`](../../01-icons/line/icon_undo-2_line_both_24.svg)（本轮新增） · App、Web
- [`icon_stamp_line_both_24`](../../01-icons/line/icon_stamp_line_both_24.svg)（本轮新增） · App、Web
- [`icon_clock_line_both_24`](../../01-icons/line/icon_clock_line_both_24.svg) · App
- [`icon_list-checks_line_both_24`](../../01-icons/line/icon_list-checks_line_both_24.svg)（本轮新增） · App、Web
- [`icon_refresh_line_both_24`](../../01-icons/line/icon_refresh_line_both_24.svg) · App、Web
- [`icon_moon_line_both_24`](../../01-icons/line/icon_moon_line_both_24.svg) · App、Web
- [`icon_clipboard-check_line_both_24`](../../01-icons/line/icon_clipboard-check_line_both_24.svg)（本轮新增） · Web
- [`icon_signature_line_both_24`](../../01-icons/line/icon_signature_line_both_24.svg)（本轮新增） · Web
- [`icon_signature_fill_both_24`](../../01-icons/fill/icon_signature_fill_both_24.svg)（本轮新增） · Web
- [`icon_save_fill_both_24`](../../01-icons/fill/icon_save_fill_both_24.svg)（本轮新增） · Web
- [`icon_scan-text_fill_both_24`](../../01-icons/fill/icon_scan-text_fill_both_24.svg)（本轮新增） · Web
- [`icon_contact_line_both_24`](../../01-icons/line/icon_contact_line_both_24.svg)（本轮新增） · Web
- [`icon_contact_fill_both_24`](../../01-icons/fill/icon_contact_fill_both_24.svg)（本轮新增） · Web
- [`icon_undo-2_fill_both_24`](../../01-icons/fill/icon_undo-2_fill_both_24.svg)（本轮新增） · Web
- [`icon_list-checks_fill_both_24`](../../01-icons/fill/icon_list-checks_fill_both_24.svg)（本轮新增） · Web
- [`icon_wifi_fill_both_24`](../../01-icons/fill/icon_wifi_fill_both_24.svg)（本轮新增） · Web
- [`icon_battery_line_both_24`](../../01-icons/line/icon_battery_line_both_24.svg)（本轮新增） · Web
- [`icon_stamp_fill_both_24`](../../01-icons/fill/icon_stamp_fill_both_24.svg)（本轮新增） · Web
- [`icon_file-signature_fill_both_24`](../../01-icons/fill/icon_file-signature_fill_both_24.svg)（本轮新增） · Web
- [`icon_clipboard-check_fill_both_24`](../../01-icons/fill/icon_clipboard-check_fill_both_24.svg)（本轮新增） · Web
- [`icon_eraser_line_both_24`](../../01-icons/line/icon_eraser_line_both_24.svg)（本轮新增） · Web
- [`icon_eraser_fill_both_24`](../../01-icons/fill/icon_eraser_fill_both_24.svg)（本轮新增） · Web
- [`icon_calendar-range_line_both_24`](../../01-icons/line/icon_calendar-range_line_both_24.svg)（本轮新增） · Web
- [`icon_calendar-range_fill_both_24`](../../01-icons/fill/icon_calendar-range_fill_both_24.svg)（本轮新增） · Web
- [`icon_shield-check_line_both_24`](../../01-icons/line/icon_shield-check_line_both_24.svg) · Web

### 插画（3 个）

- [`illustration_identity-verification-pending_line_app_360x270`](../../03-illustrations/loading-state/illustration_identity-verification-pending_line_app_360x270.svg)（本轮新增） · App、Web
- [`illustration_form-draft-saved_line_app_360x270`](../../03-illustrations/success-state/illustration_form-draft-saved_line_app_360x270.svg)（本轮新增） · App、Web
- [`illustration_form-session-expired_line_app_360x270`](../../03-illustrations/error-state/illustration_form-session-expired_line_app_360x270.svg)（本轮新增） · App、Web

