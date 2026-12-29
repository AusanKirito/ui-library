# 展示页 2026-12-29 · 组件对照板（第五期）

主题：**组件对照板（Component Comparison Board）**。把库内设计令牌、核心交互组件的四态矩阵、亮/暗双主题，以及本轮新增的表单 / 附件 / 时段 / OTP / 协议组件、line/fill 图标和插画，集中对照展示。本期类型：**组件对照板**；下期：**Web 落地页**（见 `../rotation.json`）。

## 文件
- `board_web_1440.html` / `board_web_1440.png`（1440px 宽，整页导出为 **1440×10393**）
- `board_app_390.html` / `board_app_390.png`（390px 宽，@2x 整页导出为 **780×42382**）
- 样式引用 `../../00-tokens/tokens.css`。页面自身的颜色、圆角、边框与字体使用 `--ui-*` / `--kit-*` 令牌变量，无半透明阴影、无硬编码色值。
- 组件以 iframe 嵌入 `02-components/` 原始 HTML，不改写素材；图标与插画直接内联 `01-icons/`、`03-illustrations/` 的 SVG。移动端自创规格板仅通过展示层 CSS 把状态网格重排为单列，并隐藏另一主题的 section，素材文件本身未改。

## 页面结构
### Web 1440
1. 设计令牌速览：色彩、交互状态别名、圆角、描边、暗色主题色、字体阶梯。
2. 核心交互组件四态矩阵：复选、单选、主/次按钮、头像、分页、下拉、行内警示、进度条、顶栏的 default / hover / pressed / disabled。
3. 亮 / 暗双主题对照：左侧亮色、右侧暗色，自创规格板取对应主题 section，收集组件置于亮色或暗色底。
4. 本轮新增表单 / 附件 / 时段 / OTP / 协议组件：OTP 分段输入、密码可见切换、OTP 倒计时重发、协议勾选、底部操作栏、附件条、时段网格，亮暗对照。
5. 本轮新增 Line / Fill 图标对照（14 组，亮底与暗底），以及常用线性图标。
6. 插画预览：本轮 3 张新增插画，以及暗色底上的既有插画。

### App 390
1. 设计令牌速览。
2. App 组件亮 / 暗与四态：步骤条、日期选择、校验态、筛选胶囊、促销横幅；收集组件分置于亮色与暗色底。
3. 本轮新增 App 表单与交互组件，亮色与暗色各一组。
4. 本轮新增图标 Line / Fill 对照、常用线性图标与暗色底填充图标。
5. App 插画预览。

## 本轮新增素材质检结果（自 2026-12-28T20:28:50+0800 以来，共 36 个）
覆盖：collect 8、icons 20、components 5、illustrations 3。**36/36 通过，发现问题并修复 0 项。**

- **透明底**：26 个图标 SVG 与 3 张插画 SVG 无不透明背景 rect / background，无半透明填充；7 个组件 HTML/CSS 为透明底，无 `box-shadow`、无半透明叠色；3 张插画的 9 张 PNG（1x/2x/3x）四角透明，Alpha 取值仅为 0 或 255。
- **设计令牌**：图标均为 `currentColor`、`viewBox="0 0 24 24"`；line 图标描边 1.5px，端点与拐角为 round。组件引用的 CSS 变量均能在 `00-tokens/tokens.css` 中找到，未发现硬编码颜色或圆角。插画使用令牌色（`currentColor`）。
- **命名与元数据**：文件名符合 `类型_名称_风格_平台_尺寸`；`_meta/<id>.json` 均存在且字段完整。自创素材为 `source="self-made"`、`license="MIT"`、`license_url="https://github.com/AusanKirito/ui-library/blob/main/LICENSE"`。`index.json` 收录全部 36 个，`count` = **232**，`counts_by_type` 与 `counts_by_source` 与实际条目一致。
- 质检后未改动任何素材文件。

## 引用的库内素材（两页合计 119 个；Web 94 个，App 98 个）
另引用 `00-tokens/tokens.css`。本轮新增 36 个素材在两页中均有出现。

### icon（79）
- `01-icons/line/icon_alert-triangle_line_both_24.svg` · Web · self-made
- `01-icons/line/icon_arrow-left_line_both_24.svg` · Web · Lucide
- `01-icons/fill/icon_bell_fill_both_24.svg` · App · Heroicons
- `01-icons/line/icon_bell_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_calendar-check_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_calendar-check_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_calendar_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_calendar_line_both_24.svg` · Web/App · Heroicons
- `01-icons/fill/icon_camera_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_camera_line_both_24.svg` · Web/App · Heroicons
- `01-icons/fill/icon_car_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_car_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_cart_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_cart_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_chat_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_chat_line_both_24.svg` · Web/App · Heroicons
- `01-icons/line/icon_check_line_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_chevron-right_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_clock_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_clock_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_coffee_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_coffee_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_download_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_download_line_both_24.svg` · Web/App · Lucide
- `01-icons/line/icon_eye-off_line_both_24.svg` · Web/App · Lucide
- `01-icons/line/icon_eye_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_file-check_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_file-check_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_filter_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_filter_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_headphones_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_headphones_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_heart_fill_both_24.svg` · App · Heroicons
- `01-icons/line/icon_heart_line_both_24.svg` · Web/App · Lucide
- `01-icons/line/icon_help-circle_line_both_24.svg` · Web · self-made
- `01-icons/fill/icon_home_fill_both_24.svg` · App · Heroicons
- `01-icons/line/icon_home_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_id-card_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_id-card_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_image_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_image_line_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_info_line_both_24.svg` · Web · self-made
- `01-icons/line/icon_lock_line_both_24.svg` · Web · Lucide
- `01-icons/fill/icon_mail_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_mail_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_map-pin_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_map-pin_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_medical-cross_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_medical-cross_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_microphone_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_microphone_line_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_more-horizontal_line_both_24.svg` · Web · self-made
- `01-icons/fill/icon_music_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_music_line_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_pencil_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_phone_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_phone_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_plane_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_plane_line_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_plus_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_scan-face_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_scan-face_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_search_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_search_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_settings_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_settings_line_both_24.svg` · Web/App · Lucide
- `01-icons/line/icon_shield-check_line_both_24.svg` · Web · self-made
- `01-icons/line/icon_sliders_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_timer_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_timer_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_trash_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_trash_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_upload_fill_both_24.svg` · App · self-made
- `01-icons/line/icon_upload_line_both_24.svg` · Web/App · self-made
- `01-icons/fill/icon_user_fill_both_24.svg` · App · Heroicons
- `01-icons/line/icon_user_line_both_24.svg` · Web/App · Lucide
- `01-icons/fill/icon_video_fill_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_video_line_both_24.svg` · Web/App · self-made
- `01-icons/line/icon_x_line_both_24.svg` · Web/App · self-made

### illustration（7）
- `03-illustrations/empty-state/illustration_empty-appointment_line_both_480x360.svg` · Web · self-made
- `03-illustrations/empty-state/illustration_empty-courses_line_app_360x270.svg` · App · self-made
- `03-illustrations/empty-state/illustration_empty-media_line_app_360x270.svg` · Web/App · self-made
- `03-illustrations/success-state/illustration_form-submitted_line_app_360x270.svg` · Web/App · self-made
- `03-illustrations/loading-state/illustration_order-preparing_line_app_360x270.svg` · Web/App · self-made
- `03-illustrations/onboarding/illustration_security-verify_line_both_480x360.svg` · Web · self-made
- `03-illustrations/success-state/illustration_trip-booked_line_both_480x360.svg` · Web/App · self-made

### button（3）
- `02-components/button/button_filled_modern_app_160x40.html` · Web/App · Pixeliro DesignKit
- `02-components/button/button_outlined_modern_app_160x40.html` · Web/App · Pixeliro DesignKit
- `02-components/button/button_primary-secondary_modern_web_auto.html` · Web · self-made

### input（9）
- `02-components/form/input_date-picker_modern_app_360x56.html` · App · self-made
- `02-components/form/input_date-picker_modern_web_auto.html` · Web · Pixeliro DesignKit
- `02-components/form/input_otp-code_modern_app_360x56.html` · Web/App · Pixeliro DesignKit
- `02-components/form/input_otp-resend_modern_app_360x96.html` · Web/App · self-made
- `02-components/form/input_password-toggle_modern_app_360x56.html` · Web/App · Pixeliro DesignKit
- `02-components/form/input_search-bar_modern_app_360x48.html` · Web · Pixeliro DesignKit
- `02-components/form/input_text-field-outlined_modern_app_360x56.html` · Web/App · Pixeliro DesignKit
- `02-components/form/input_time-slot-grid_modern_app_360x120.html` · Web/App · self-made
- `02-components/form/input_validation-states_modern_app_360x140.html` · App · self-made

### checkbox（2）
- `02-components/form/checkbox_consent-agreement_modern_app_360x48.html` · Web/App · self-made
- `02-components/form/checkbox_states_modern_both_auto.html` · Web · self-made

### radio（1）
- `02-components/form/radio_group-base_modern_web_auto.html` · Web · self-made

### select（2）
- `02-components/form/select_dropdown-base_modern_web_auto.html` · Web · self-made
- `02-components/form/select_outlined_modern_app_360x56.html` · Web/App · Pixeliro DesignKit

### textarea（1）
- `02-components/form/textarea_outlined_modern_app_360x120.html` · Web · Pixeliro DesignKit

### alert（2）
- `02-components/feedback/alert_inline-warning_modern_web_auto.html` · Web · self-made
- `02-components/feedback/alert_snackbar_modern_app_360x48.html` · Web/App · Pixeliro DesignKit

### badge（1）
- `02-components/feedback/badge_filter-chips_modern_app_360x40.html` · App · self-made

### card（1）
- `02-components/card/card_banner-promo_modern_app_360x140.html` · App · self-made

### avatar（1）
- `02-components/data-display/avatar_sizes_modern_web_auto.html` · Web · self-made

### list（2）
- `02-components/data-display/list_file-attachment_modern_app_360x56.html` · Web/App · self-made
- `02-components/data-display/list_item-2line_modern_app_360x72.html` · Web/App · Pixeliro DesignKit

### nav（6）
- `02-components/navigation/nav_bottom-nav-4_modern_app_360x80.html` · Web/App · Pixeliro DesignKit
- `02-components/navigation/nav_segmented-control_modern_app_320x36.html` · Web/App · Pixeliro DesignKit
- `02-components/navigation/nav_stepper-horizontal_modern_app_360x64.html` · App · self-made
- `02-components/navigation/nav_sticky-action-bar_modern_app_360x72.html` · Web/App · self-made
- `02-components/navigation/nav_top-app-bar-small_modern_app_360x64.html` · App · Pixeliro DesignKit
- `02-components/navigation/nav_top-bar_modern_web_auto.html` · Web · self-made

### pagination（1）
- `02-components/navigation/pagination_with-size_modern_web_auto.html` · Web · self-made

### progress（1）
- `02-components/feedback/progress_linear_modern_web_auto.html` · Web · self-made

## 拼装「组件对照板」时发现的新缺口（已同步记入 `_meta/gaps-2026-12-28.md`）
1. **缺少 Tooltip / Popover**：对照板无法展示悬停说明或气泡定位组件，库内没有 tooltip、popover。
2. **缺少 Skeleton 骨架屏**：加载态只有线性进度条与「订单准备中」插画，没有列表 / 卡片骨架。
3. **缺少 Drawer 抽屉**：已有 `modal_bottom-sheet_modern_app_360x400` 与确认弹窗，没有侧滑抽屉。
4. **缺少 Empty-state 卡片组件**：空态目前只有插画，没有带标题、说明和操作按钮的空态卡片。
5. **缺少 App 端 Tabs**：`nav_tabs-base_modern_web_auto` 仅 Web；App 只有分段控件。
6. **收集组件状态矩阵覆盖不足**：Pixeliro 收集的按钮、输入、选择、文本域、搜索、Snackbar、列表、分段控件、底部导航、日期选择、OTP、密码切换仍是单态片段。亮/暗对照只能靠展示底色区分，没有组件自身的 hover / pressed / disabled 与独立暗色规格。
7. **令牌缺口仍在**：`00-tokens` 仍无 `radius.xs: "4px"`（表格内小复选框沿用 4px）。
8. **面向下期「Web 落地页」**：已有页脚、功能卡片、顶栏和 Hero 插画，但缺少客户评价 / 引用卡片、Logo 墙，以及导航下拉菜单。
