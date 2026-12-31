# 展示页 2026-12-31_r3 · App 首页（第十三期）

主题：**日日安好 · DailyWell**，一个虚构的生活服务 App，整合晨间问候、会员资产、生活服务、账单待办、签到、内容推荐、消息通知与账户安全。本期类型：**App 首页**；下期：**App 表单流程**（见 `../rotation.json`）。

## 文件与截图说明
- `home_app_390.html` / `home_app_390.png`：**390×3040**，390px 宽，1x 完整长图。亮色 App 首页，从顶部状态与导航栏开始，到底部四项导航结束。
- `home_web_1440.html` / `home_web_1440.png`：**1440×4462**，1440px 宽，1x 完整长图。包含亮色「晨间首页」与暗色「晚间日常」双机对照、插画与图标侧栏、精选组件、暗色组件、全部本轮新增图标及交互状态对照。
- 由 `_tools/build_showcase_2026-12-31_r3.py` 生成，使用 `_tools/shoot_fullpage.py` 通过 headless Chrome 导出。两张截图均已目视检查。
- 样式引用 `../../00-tokens/tokens.css`。组件通过 Shadow DOM 嵌入库内 HTML/CSS；图标与插画内联库内透明 SVG。Web 版复用 **48** 个库内素材，App 版复用 **33** 个，两页合计 **50** 个。页面品牌与数据均为示例。

## 本轮新增素材质检结果（自 2026-12-31T08:31:00+0800 以来，共 37 个）
覆盖：collect 9、icons 20、components 5、illustrations 3。**检查 37 个，发现并修复 4 个问题；复检 37/37 全部通过。**

### 修复详情
1. **`list_api-keys-compact_modern_app_360xauto`**：密钥区域使用了写死的等宽字体。将 `00-tokens/tokens.json` 中已有的 `font.family-mono` 导出为 `00-tokens/tokens.css` 的 `--ui-font-mono`，并改为引用该变量。
2. **`list_service-status-compact_modern_app_360xauto`**：SLA 数值同样使用写死的等宽字体，已改为 `var(--ui-font-mono)`。
3. **`card_inbox-digest_modern_app_360xauto`**：通知描述使用单行省略号，在 360/390px 窄屏下截断文字；已改为自动换行。展示页中进一步让描述占据下一行的更多宽度，使每条描述完整显示为一行。
4. **`illustration_empty-notifications_line_app_360x270`**：元数据 `notes` 中「圆角  取自 radius 令牌」缺少具体数值，已按 SVG 中的对话气泡补为 `12px`，并同步 `index.json`。

修改过的 3 个组件已重新生成单图预览。

### 复检内容
- **文件、命名与元数据**：37 个素材文件及元数据引用齐全，命名符合 `类型_名称_风格_平台_尺寸`；`_meta/*.json` 与 `index.json` 一致。自创素材为 MIT，收集素材来源与许可已核对（Lucide 为 ISC，Flowbite 与 HyperUI 为 MIT）。当前素材库总数 **534**，分类及来源统计一致。
- **图标（26 个）**：全部为 `viewBox="0 0 24 24"`、`currentColor`、纯透明底；13 个 line 图标为 1.5px 描边、round 端点与拐角；经 headless Chrome `getBBox()` 测量，均在 2px 留白范围内。
- **组件（8 个）**：均引用 `00-tokens/tokens.css`，页面透明底，无非 `none` 阴影；亮暗两版下默认、悬停、按下、禁用四态均有区别。
- **插画（3 张）**：SVG 使用 `currentColor`，无背景底板；9 张 1x/2x/3x PNG 尺寸正确，四角透明，Alpha 仅为 0 或 255。

## 用到的库内素材（共 50 个）

### 组件（14 个）

- [`nav_top-app-bar-small_modern_app_360x64`](../../02-components/navigation/nav_top-app-bar-small_modern_app_360x64.html) · App、Web
- [`badge_count_modern_app_24x16`](../../02-components/feedback/badge_count_modern_app_24x16.html) · App、Web
- [`avatar_group-initials_modern_app_200x40`](../../02-components/data-display/avatar_group-initials_modern_app_200x40.html) · App、Web
- [`input_search-suggest_modern_app_360xauto`](../../02-components/input/input_search-suggest_modern_app_360xauto.html)（本轮新增） · App、Web
- [`nav_quick-actions_modern_app_360xauto`](../../02-components/navigation/nav_quick-actions_modern_app_360xauto.html) · App
- [`card_member-assets_modern_app_360xauto`](../../02-components/card/card_member-assets_modern_app_360xauto.html)（本轮新增） · App、Web
- [`card_lifestyle-shortcuts_modern_app_360xauto`](../../02-components/card/card_lifestyle-shortcuts_modern_app_360xauto.html)（本轮新增） · App、Web
- [`card_bill-todo-summary_modern_app_360xauto`](../../02-components/card/card_bill-todo-summary_modern_app_360xauto.html)（本轮新增） · App、Web
- [`list_horizontal-cards_modern_app_360xauto`](../../02-components/list/list_horizontal-cards_modern_app_360xauto.html)（本轮新增） · App、Web
- [`card_inbox-digest_modern_app_360xauto`](../../02-components/card/card_inbox-digest_modern_app_360xauto.html)（本轮新增） · App、Web
- [`list_service-status-compact_modern_app_360xauto`](../../02-components/list/list_service-status-compact_modern_app_360xauto.html)（本轮新增） · App、Web
- [`list_api-keys-compact_modern_app_360xauto`](../../02-components/list/list_api-keys-compact_modern_app_360xauto.html)（本轮新增） · App、Web
- [`nav_bottom-nav-4_modern_app_360x80`](../../02-components/navigation/nav_bottom-nav-4_modern_app_360x80.html) · App、Web
- [`nav_top-bar_modern_web_auto`](../../02-components/navigation/nav_top-bar_modern_web_auto.html) · Web

### 图标（33 个）

- [`icon_sun_line_both_24`](../../01-icons/line/icon_sun_line_both_24.svg)（本轮新增） · App、Web
- [`icon_map-pin_line_both_24`](../../01-icons/line/icon_map-pin_line_both_24.svg) · App、Web
- [`icon_headset_line_both_24`](../../01-icons/line/icon_headset_line_both_24.svg)（本轮新增） · App、Web
- [`icon_bell-ring_line_both_24`](../../01-icons/line/icon_bell-ring_line_both_24.svg)（本轮新增） · App、Web
- [`icon_chevron-right_line_both_24`](../../01-icons/line/icon_chevron-right_line_both_24.svg) · App、Web
- [`icon_smile_fill_both_24`](../../01-icons/fill/icon_smile_fill_both_24.svg)（本轮新增） · App、Web
- [`icon_piggy-bank_line_both_24`](../../01-icons/line/icon_piggy-bank_line_both_24.svg)（本轮新增） · App、Web
- [`icon_gamepad-2_fill_both_24`](../../01-icons/fill/icon_gamepad-2_fill_both_24.svg)（本轮新增） · App、Web
- [`icon_crown_line_both_24`](../../01-icons/line/icon_crown_line_both_24.svg)（本轮新增） · App、Web
- [`icon_trophy_fill_both_24`](../../01-icons/fill/icon_trophy_fill_both_24.svg)（本轮新增） · App、Web
- [`icon_moon_line_both_24`](../../01-icons/line/icon_moon_line_both_24.svg)（本轮新增） · App、Web
- [`icon_trophy_line_both_24`](../../01-icons/line/icon_trophy_line_both_24.svg)（本轮新增） · App、Web
- [`icon_shield-check_line_both_24`](../../01-icons/line/icon_shield-check_line_both_24.svg) · App
- [`icon_home_fill_both_24`](../../01-icons/fill/icon_home_fill_both_24.svg) · App、Web
- [`icon_list-todo_line_both_24`](../../01-icons/line/icon_list-todo_line_both_24.svg)（本轮新增） · App、Web
- [`icon_inbox_line_both_24`](../../01-icons/line/icon_inbox_line_both_24.svg) · App、Web
- [`icon_user_line_both_24`](../../01-icons/line/icon_user_line_both_24.svg) · App、Web
- [`icon_home_line_both_24`](../../01-icons/line/icon_home_line_both_24.svg) · Web
- [`icon_list-todo_fill_both_24`](../../01-icons/fill/icon_list-todo_fill_both_24.svg)（本轮新增） · Web
- [`icon_sun_fill_both_24`](../../01-icons/fill/icon_sun_fill_both_24.svg)（本轮新增） · Web
- [`icon_moon_fill_both_24`](../../01-icons/fill/icon_moon_fill_both_24.svg)（本轮新增） · Web
- [`icon_smile_line_both_24`](../../01-icons/line/icon_smile_line_both_24.svg)（本轮新增） · Web
- [`icon_umbrella_line_both_24`](../../01-icons/line/icon_umbrella_line_both_24.svg)（本轮新增） · Web
- [`icon_umbrella_fill_both_24`](../../01-icons/fill/icon_umbrella_fill_both_24.svg)（本轮新增） · Web
- [`icon_alarm-clock_line_both_24`](../../01-icons/line/icon_alarm-clock_line_both_24.svg)（本轮新增） · Web
- [`icon_alarm-clock_fill_both_24`](../../01-icons/fill/icon_alarm-clock_fill_both_24.svg)（本轮新增） · Web
- [`icon_piggy-bank_fill_both_24`](../../01-icons/fill/icon_piggy-bank_fill_both_24.svg)（本轮新增） · Web
- [`icon_headset_fill_both_24`](../../01-icons/fill/icon_headset_fill_both_24.svg)（本轮新增） · Web
- [`icon_crown_fill_both_24`](../../01-icons/fill/icon_crown_fill_both_24.svg)（本轮新增） · Web
- [`icon_bell-ring_fill_both_24`](../../01-icons/fill/icon_bell-ring_fill_both_24.svg)（本轮新增） · Web
- [`icon_receipt_line_both_24`](../../01-icons/line/icon_receipt_line_both_24.svg)（本轮新增） · Web
- [`icon_receipt_fill_both_24`](../../01-icons/fill/icon_receipt_fill_both_24.svg)（本轮新增） · Web
- [`icon_gamepad-2_line_both_24`](../../01-icons/line/icon_gamepad-2_line_both_24.svg)（本轮新增） · Web

### 插画（3 个）

- [`illustration_app-home-welcome_line_app_360x270`](../../03-illustrations/onboarding/illustration_app-home-welcome_line_app_360x270.svg)（本轮新增） · App、Web
- [`illustration_daily-checkin-done_line_app_360x270`](../../03-illustrations/success-state/illustration_daily-checkin-done_line_app_360x270.svg)（本轮新增） · App、Web
- [`illustration_empty-notifications_line_app_360x270`](../../03-illustrations/empty-state/illustration_empty-notifications_line_app_360x270.svg)（本轮新增） · App、Web

## 新发现缺口（已同步至 `_meta/gaps-2026-12-31.md`）
1. **P1 App 表单流程组件**：实名认证证件上传与 OCR 核对、提交前信息确认卡、草稿保存与退出确认弹层、可增删表单行与标签输入。
2. **P2 表单补充组件**：手写签名、日期范围选择、多字段校验错误汇总。
3. **图标与插画**：签名、保存草稿、文字识别、联系人等成对图标；实名审核中、草稿已保存、表单会话过期插画。
4. **P2 首页细节**：横向推荐卡与搜索热词的 360px 紧凑版本，以及独立的手机系统状态栏。
