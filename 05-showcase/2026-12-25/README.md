# 展示页 2026-12-25 · App 首页（第三期）

主题：Flowly Learn（在线学习 App 首页及桌面伴生版，复用本周新增的教育图标、移动端卡片与 App 插画）。本期类型：**App 首页**；下期：**App 表单流程**（见 `../rotation.json`）。

## 文件
- `home_app_390.html` / `home_app_390.png`（390×1749，@2x 导出，整页）
- `home_web_1440.html` / `home_web_1440.png`（1440×1306，整页，同主题桌面伴生版）
- 样式引用 `../../00-tokens/tokens.css`，全部颜色、圆角、边框与字体均使用 `--ui-*` / `--kit-*` 令牌变量，所有图标与插画 SVG 均直接从库内文件内联，无任何外部素材。

## 用到的库内素材（优先复用本周 12-21 ~ 12-24 新入库素材）
| 位置 | 素材文件 |
|---|---|
| 顶栏与导航图标 | `icon_graduation-cap_fill_both_24.svg`（本周新增）、`icon_home_fill_both_24.svg`、`icon_book-open_line_both_24.svg`、`icon_award_line_both_24.svg`（本周新增）、`icon_user_line_both_24.svg`、`icon_search_line_both_24.svg`、`icon_filter_line_both_24.svg`（本周新增）、`icon_download_line_both_24.svg`（本周新增）、`icon_bell_line_both_24.svg` |
| 功能入口与列表图标 | `icon_book-open_fill_both_24.svg`（本周新增）、`icon_award_fill_both_24.svg`（本周新增）、`icon_file-text_fill_both_24.svg`（本周新增）、`icon_file-text_line_both_24.svg`、`icon_play_fill_both_24.svg`、`icon_bookmark_line_both_24.svg`、`icon_calendar_line_both_24.svg`、`icon_check-circle_fill_both_24.svg`（本周新增）、`icon_alert-triangle_line_both_24.svg`（本周新增）、`icon_refresh_line_both_24.svg`（本周新增）、`icon_more-horizontal_line_both_24.svg`（本周新增）、`icon_plus_line_both_24.svg`（本周新增） |
| App 插画（本周新增） | `illustration_hero-mobile_line_app_390x300.svg`（主线课程 Hero 卡）、`illustration_empty-courses_line_app_360x270.svg`（离线缓存空态卡） |
| 本周新增组件参照 | `avatar_sizes_modern_web_auto.html`、`alert_inline-warning_modern_web_auto.html`、`card_banner-promo_modern_app_360x140.html`、`card_feature-grid_modern_app_360xauto.html`、`card_feature-icon_modern_web_auto.html`、`table_basic_modern_web_auto.html`、`footer_columns_modern_web_auto.html` |
| 存量组件参照 | `nav_top-app-bar-small_modern_app_360x64.html`、`nav_top-bar_modern_web_auto.html`、`input_search-bar_modern_app_360x48.html`、`button_primary-secondary_modern_web_auto.html`、`badge_count_modern_app_24x16.html`、`badge_pill-base_modern_web_auto.html`、`list_item-2line_modern_app_360x72.html`、`nav_bottom-nav-4_modern_app_360x80.html` |

## 拼装暴露出的缺口（已记入下周 `_meta/gaps-2026-12-28.md`）
1. **缺少进度条组件（Progress Bar）**：App 首页的“最近学习”课程进度目前只能写纯文字“75% / 30%”，缺少线性进度条组件（含亮暗色与主色/成功态）。
2. **缺少筛选标签栏（Horizontal Filter Chips / Segmented Control）**：App 首页搜索栏下方通常需要横向分类筛选胶囊，目前库内只有静态 `badge_pill`，缺少可切换的筛选 Chip / 分段控件。
3. **缺少 App 表单流程关键组件（面向下周五 2027-01-01「App 表单流程」轮换）**：步骤条（Stepper）、文件/图片上传区（Upload Dropzone）、日期选择器（Date Picker）、表单校验错误提示行与提交成功反馈页。
4. **缺少辅助导航与表单操作图标**：`chevron-right` / `arrow-left`（列表右箭头与返回键）、`eye` / `eye-off`（密码可见切换）、`lock`（安全/权限）、`clock`（时长/截止时间）。
5. **令牌小圆角待确认**：`00-tokens/tokens.json` 当前最小圆角为 `radius.sm (8px)`，表格复选框等小控件已使用 `4px`，建议下周确认是否补充 `radius.xs: "4px"`。
