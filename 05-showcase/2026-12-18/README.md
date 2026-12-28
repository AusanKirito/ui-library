# 展示页 2026-12-18 · Web 后台（第二期）

主题：Flowly Admin（延续第一期 Flowly 财务应用品牌的订阅与结算后台）。本期类型：**Web 后台**；下期：**App 首页**（见 `../rotation.json`）。

## 文件
- `admin_web_1440.html` / `admin_web_1440.png`（1440×1348，整页）
- `admin_app_390.html` / `admin_app_390.png`（390×1479，整页，同主题移动后台版）
- 生成脚本：`_tools/build_showcase_2026-12-18.py`（所有图标与插画 SVG 直接从库内文件内联）、`_tools/shoot_fullpage.py`（整页截图）
- 样式引用 `../../00-tokens/tokens.css`，全部颜色、圆角、边框与字体均使用 `--ui-*` / `--kit-*` 令牌变量，无任何外部素材。

## 用到的库内素材（优先复用本周 12-14 ~ 12-17 新入库素材）
| 位置 | 素材文件 |
|---|---|
| 品牌与侧边栏图标 | `icon_wallet_fill_both_24.svg`（本周新增）、`icon_home_fill_both_24.svg`、`icon_shopping-bag_line_both_24.svg`、`icon_wallet_line_both_24.svg`、`icon_ticket_line_both_24.svg`、`icon_calendar_line_both_24.svg`、`icon_file-text_line_both_24.svg`、`icon_user_line_both_24.svg`、`icon_mail_line_both_24.svg`、`icon_settings_line_both_24.svg`、`icon_play_fill_both_24.svg`（本周新增） |
| 顶栏与 KPI 图标 | `icon_search_line_both_24.svg`、`icon_bell_line_both_24.svg`、`icon_bell_fill_both_24.svg`、`icon_shopping-bag_fill_both_24.svg`（本周新增）、`icon_ticket_fill_both_24.svg`（本周新增） |
| 状态插画（本周新增） | `illustration_uploading_line_both_480x360.svg`（Web 同步队列卡片）、`illustration_payment-success_line_both_480x360.svg`（Web 与 App 结算完成卡片） |
| Web 顶栏与按钮（本周新增） | 参照 `nav_top-bar_modern_web_auto.html`、`button_primary-secondary_modern_web_auto.html` |
| 筛选表单控件（本周新增） | 参照 `select_dropdown-base_modern_web_auto.html`、`radio_group-base_modern_web_auto.html`、`checkbox_states_modern_both_auto.html`、`input_text-base_modern_web_auto.html`；App 版参照 `input_search-bar_modern_app_360x48.html`、`select_outlined_modern_app_360x56.html` |
| 头像组、分页、列表与反馈（本周新增） | 参照 `avatar_group-initials_modern_app_200x40.html`、`pagination_numbered_modern_app_300x40.html`、`list_item-2line_modern_app_360x72.html`、`alert_snackbar_modern_app_360x48.html`、`modal_bottom-sheet_modern_app_360x400.html` |
| 存量组件参照 | `nav_sidebar-accordion_modern_web_240x900.html`、`nav_breadcrumbs-base_modern_web_auto.html`、`card_stat-growth_modern_web_auto.html`、`badge_pill-base_modern_web_auto.html`、`badge_count_modern_app_24x16.html`、`modal_confirm-danger_modern_web_auto.html`、`nav_bottom-nav-4_modern_app_360x80.html` |

## 拼装暴露出的不协调问题与缺口（已记入下周 `_meta/gaps-2026-12-21.md`）
1. **复选框与单选框视觉区分度不足**：当前令牌最小圆角为 `radius-sm (8px)`，18×18px 的复选框用 8px 圆角后几乎变成圆形，和筛选栏里并排的 18px 单选框（`9999px`）非常接近；建议在 `00-tokens` 补 `radius.xs: "4px"` 专用于复选框等小控件。
2. **缺少 Web 数据表格（`table_basic_modern_web_auto`）**：库内尚无独立表格组件，本次按令牌变量手写。
3. **缺少 Web 分页器与单人头像**：`pagination_numbered` 和 `avatar_group-initials` 目前只有 App 版，缺少 Web 完整分页器（含每页条数/跳页）与多尺寸单人头像。
4. **缺少后台高频操作图标**：缺少 `download`（导出）、`plus`（新建）、`filter`（筛选）、`trash`（删除）、`refresh`（刷新）、`more-horizontal`（更多）、`alert-triangle`（警告），本次只能用 `file-text`、`bell` 等存量图标替代，语义不够直接。
5. **缺少警告/错误态提示组件**：后台异常挂起订单需要行内警告条与错误 Toast，目前库内仅有成功态。
