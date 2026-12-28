# 展示页 2026-12-28 · App 表单流程（第四期）

主题：**慧约 HealthPass（医疗预约登记与实名核验表单流程）**，集中验证并复用本轮（2026-12-28）新增的表单组件、表单高频图标与 3 张自创插画。本期类型：**App 表单流程**；下期：**组件对照板**（见 `../rotation.json`）。

## 文件
- `form_app_390.html` / `form_app_390.png`（390px 宽，@2x 导出为 780×3783，整页）
- `form_web_1440.html` / `form_web_1440.png`（1440×1251，整页，桌面联动伴生版）
- 样式严格引用 `../../00-tokens/tokens.css`，全部颜色、圆角、边框与字体均使用 `--ui-*` / `--kit-*` 令牌变量，无半透明阴影、无硬编码色值；26 个图标与插画 SVG 全部直接内联自库内文件。

## 本轮新增素材质检结果（2026-12-28，共 38 个）
- **命名规范与元数据**：38/38 通过（命名符合 `类型_名称_风格_平台_尺寸`，`_meta/*.json` 与 `index.json` 字段、协议与计数完全一致，总素材数 **196**）。
- **透明底与设计令牌**：25 个图标与 3 张插画 SVG 全部使用 `currentColor`、纯透明底、无半透明与硬编码色值；3 张插画的 9 张 PNG（1x/2x/3x）全部通过二值 Alpha（仅 0 或 255）与四角透明检测。
- **组件校验**：5 组自创组件（步骤条、日期选择器、校验态、筛选胶囊、Web 进度条）全部含默认/悬停/按下/禁用四态及亮暗两版、纯透明底无阴影；5 组 Pixeliro 收集组件均已接入 `tokens.css`，可随父容器 `.dark` 切换主题（后续可在组件对照板环节补齐独立亮暗四态对照版）。

## 用到的库内素材（共 26 个 SVG + 10 组本轮新增组件结构）
| 位置 | 素材文件 |
|---|---|
| 顶栏与导航图标 | `icon_arrow-left_line_both_24.svg`、`icon_chevron-right_line_both_24.svg`、`icon_help-circle_line_both_24.svg`、`icon_bell_line_both_24.svg`、`icon_sliders_line_both_24.svg` |
| 表单校验与安全图标 | `icon_shield-check_line_both_24.svg`、`icon_shield-check_fill_both_24.svg`、`icon_lock_line_both_24.svg`、`icon_lock_fill_both_24.svg`、`icon_eye-off_line_both_24.svg`、`icon_check_line_both_24.svg`、`icon_check-circle_fill_both_24.svg`、`icon_alert-triangle_line_both_24.svg`、`icon_info_line_both_24.svg`、`icon_user_line_both_24.svg` |
| 时间、附件与终态图标 | `icon_calendar_line_both_24.svg`、`icon_clock_line_both_24.svg`、`icon_upload_line_both_24.svg`、`icon_paperclip_line_both_24.svg`、`icon_file-text_line_both_24.svg`、`icon_x_line_both_24.svg`、`icon_copy_line_both_24.svg` |
| 本轮新增插画（3 张全部复用） | `illustration_security-verify_line_both_480x360.svg`（安全核验区）、`illustration_form-submitted_line_app_360x270.svg`（步骤 4 提交审核终态卡）、`illustration_empty-appointment_line_both_480x360.svg`（桌面端历史预约空态卡） |
| 本轮新增组件参照 | `progress_linear_modern_app_360x4.html`、`progress_linear_modern_web_auto.html`、`nav_stepper-horizontal_modern_app_360x64.html`、`nav_stepper-horizontal_modern_web_auto.html`、`nav_segmented-control_modern_app_320x36.html`、`badge_filter-chips_modern_app_360x40.html`、`input_date-picker_modern_app_360x56.html`、`input_date-picker_modern_web_auto.html`、`input_validation-states_modern_app_360x140.html`、`input_file-upload_modern_app_360x120.html` |

## 拼装暴露出的新缺口（已同步记入 `_meta/gaps-2026-12-28.md`）
1. **缺少短信/核验码分段输入框（OTP Input）**：实名核验表单常见 4/6 位分段验证码框与倒计时重发按钮。
2. **缺少已上传附件列表项组件（File Attachment Item）**：`input_file-upload` 仅含虚线上传区，缺少独立的文件预览条（图标、文件名、大小/校验态、删除按钮）。
3. **缺少 App 底部固定操作栏（Sticky Action Bar）**：多步表单底部双按钮栏（上一步 / 提交）目前需页面内手写。
4. **缺少预约时段选择网格（Time Slot Grid）**：日期选择器下方常配套的时段卡片（可选 / 已选 / 已满禁用），适合医疗/餐饮/出行场景。
5. **面向下期「组件对照板」的准备**：5 组 Pixeliro 收集表单组件目前为单态片段，后续可补齐亮暗四态对照版；另 `radius.xs: "4px"` 令牌仍待正式写入 `00-tokens`。
