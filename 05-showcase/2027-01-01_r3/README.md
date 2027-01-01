# 展示页 2027-01-01_r3 · Web 后台（第十七期）

主题：**Flowly 工作空间管理后台**（虚构的集成、审计、资源配额与团队权限管理后台）。本期类型：**Web 后台**；下期：**App 首页**（见 `../rotation.json`）。

## 文件
- `admin_web_1440.html` / `admin_web_1440.png`：**1440×7027**，1x 完整长图。
- `admin_app_390.html` / `admin_app_390.png`：**390×11717**，1x 完整长图。
- 由 `_tools/build_showcase_2027-01-01_r3.py` 生成，使用 `_tools/shoot_fullpage.py` 通过 headless Chrome 导出。
- 样式引用 `../../00-tokens/tokens.css`。组件通过 Shadow DOM 复用库内 HTML/CSS；侧边栏与面包屑另引用库内 `00-tokens/vendor/hyperui-tailwind.css`。图标与插画直接内联库内透明 SVG。
- 两版均收录本轮全部 **38** 个新增素材。Web 版使用 **45** 个素材，App 版使用 **46** 个，合计 **48** 个。
- 仅在展示页内调整了导航、侧栏和面包屑的文案与部分图标，并将侧栏的外部头像替换为文字头像；未修改库内源素材。390px 页面增加响应式覆盖，审计日志与权限矩阵改为卡片布局。页面品牌与数据均为示例。

## 页面结构
1. **导航框架**：Web 左侧为既有 `nav_sidebar-accordion_modern_web_240x900`，顶部为 `nav_breadcrumbs-base_modern_web_auto`；App 顶部为 `nav_status-bar_modern_app_390x32`、`nav_top-app-bar-small_modern_app_360x64` 与分区导航，底部为 `nav_bottom-nav-4_modern_app_360x80`。
2. **概览与管理员引导**：既有 `card_stats-row_modern_web_auto` 与新增 `illustration_admin-onboarding_line_web_480x360`。
3. **运营概览**：既有 `card_kpi-sparkline_modern_web_auto`、`chart_line_modern_web_auto`、`chart_donut_modern_web_auto`。
4. **服务监控与资源配额**：新增 `badge_status-dots_modern_web_auto`、`progress_quota-usage_modern_web_auto`、`illustration_system-monitoring_line_web_480x360`，以及既有 `alert_system-maintenance_modern_web_auto`。
5. **组合筛选**：新增 `drawer_filter-panel_modern_web_auto` 与 `select_multi-filter_modern_web_auto`。
6. **审计与权限**：新增 `table_audit-log_modern_web_auto`、`table_role-permissions_modern_web_auto`。
7. **集成生态**：新增 `illustration_integrations-ecosystem_line_web_480x360` 与 `card_integrations-grid_modern_web_auto`。
8. **成员列表同步**：新增 `skeleton_admin-table_modern_web_auto`。
9. **暗色主题**：暗色状态徽标、资源配额，以及本轮 13 组共 26 个新增 Line / Fill 图标。
10. **页脚**：新增 `footer_saas-compact_modern_app_390xauto`。

## 本轮新增素材质检结果
检查 **38** 个（collect 9、icons 21、components 5、illustrations 3），**38/38 通过，未发现需要修复的素材问题**。

- **文件、命名与元数据**：源文件、元数据及预览齐全，命名符合 `类型_名称_风格_平台_尺寸`；`_meta/*.json` 与 `index.json` 一致。自创素材为 MIT 协议并链接到仓库 LICENSE；收集素材保留原有来源与协议。当前总数 **685**。
- **图标（26 个）**：`viewBox="0 0 24 24"`、`currentColor`、透明底；含描边的边界满足 2px 留白。线性图标实际描边 1.5px，端点和拐角为 round。
- **组件（9 个）**：仅使用 `00-tokens` 变量，无半透明阴影或半透明背景；默认、悬停、按下、禁用四态及亮暗两版完整。经浏览器计算样式复检，亮暗禁用态文字、徽标与选中项均使用禁用文字色。
- **插画（3 张）**：SVG 为 `currentColor`、透明底；9 张 1x/2x/3x 素材 PNG 尺寸正确，Alpha 仅含 0 或 255，无白底或白色边缘。
- **导出截图**：已目视检查两张长图并修复展示层排版：指标行宽度、环形图图例换行、反向图文布局，以及移动端维护通知、审计日志和权限矩阵。最终导出未发现裁切、重叠、破图或样式丢失。

## 引用的库内素材（合计 48 个）

| 素材文件 | Web 1440 | App 390 | 来源 / 协议 | 本轮新增 |
|---|---|---|---|---|
| [`01-icons/line/icon_user-plus_line_both_24.svg`](../../01-icons/line/icon_user-plus_line_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_link_line_both_24.svg`](../../01-icons/line/icon_link_line_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_workflow_line_both_24.svg`](../../01-icons/line/icon_workflow_line_both_24.svg) | ✓ | ✓ | Lucide / ISC | ✓ |
| [`03-illustrations/onboarding/illustration_admin-onboarding_line_web_480x360.svg`](../../03-illustrations/onboarding/illustration_admin-onboarding_line_web_480x360.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_sliders-horizontal_line_both_24.svg`](../../01-icons/line/icon_sliders-horizontal_line_both_24.svg) | ✓ | ✓ | Lucide / ISC | ✓ |
| [`02-components/card/card_stats-row_modern_web_auto.html`](../../02-components/card/card_stats-row_modern_web_auto.html) | ✓ | ✓ | Pixeliro DesignKit / MIT | — |
| [`01-icons/fill/icon_columns-3_fill_both_24.svg`](../../01-icons/fill/icon_columns-3_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/card/card_kpi-sparkline_modern_web_auto.html`](../../02-components/card/card_kpi-sparkline_modern_web_auto.html) | ✓ | ✓ | HyperUI / MIT | — |
| [`02-components/data-display/chart_line_modern_web_auto.html`](../../02-components/data-display/chart_line_modern_web_auto.html) | ✓ | ✓ | self-made / MIT | — |
| [`02-components/data-display/chart_donut_modern_web_auto.html`](../../02-components/data-display/chart_donut_modern_web_auto.html) | ✓ | ✓ | self-made / MIT | — |
| [`01-icons/line/icon_table-2_line_both_24.svg`](../../01-icons/line/icon_table-2_line_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/feedback/badge_status-dots_modern_web_auto.html`](../../02-components/feedback/badge_status-dots_modern_web_auto.html) | ✓ | ✓ | Flowbite / MIT | ✓ |
| [`02-components/feedback/progress_quota-usage_modern_web_auto.html`](../../02-components/feedback/progress_quota-usage_modern_web_auto.html) | ✓ | ✓ | HyperUI / MIT | ✓ |
| [`03-illustrations/loading-state/illustration_system-monitoring_line_web_480x360.svg`](../../03-illustrations/loading-state/illustration_system-monitoring_line_web_480x360.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/feedback/alert_system-maintenance_modern_web_auto.html`](../../02-components/feedback/alert_system-maintenance_modern_web_auto.html) | ✓ | ✓ | self-made / MIT | — |
| [`02-components/feedback/drawer_filter-panel_modern_web_auto.html`](../../02-components/feedback/drawer_filter-panel_modern_web_auto.html) | ✓ | ✓ | Flowbite / MIT | ✓ |
| [`02-components/form/select_multi-filter_modern_web_auto.html`](../../02-components/form/select_multi-filter_modern_web_auto.html) | ✓ | ✓ | Flowbite / MIT | ✓ |
| [`01-icons/fill/icon_scroll-text_fill_both_24.svg`](../../01-icons/fill/icon_scroll-text_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/table/table_audit-log_modern_web_auto.html`](../../02-components/table/table_audit-log_modern_web_auto.html) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_user-plus_fill_both_24.svg`](../../01-icons/fill/icon_user-plus_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/table/table_role-permissions_modern_web_auto.html`](../../02-components/table/table_role-permissions_modern_web_auto.html) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_handshake_fill_both_24.svg`](../../01-icons/fill/icon_handshake_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_braces_line_both_24.svg`](../../01-icons/line/icon_braces_line_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_archive_line_both_24.svg`](../../01-icons/line/icon_archive_line_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`03-illustrations/hero/illustration_integrations-ecosystem_line_web_480x360.svg`](../../03-illustrations/hero/illustration_integrations-ecosystem_line_web_480x360.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/card/card_integrations-grid_modern_web_auto.html`](../../02-components/card/card_integrations-grid_modern_web_auto.html) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_list-filter_line_both_24.svg`](../../01-icons/line/icon_list-filter_line_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/feedback/skeleton_admin-table_modern_web_auto.html`](../../02-components/feedback/skeleton_admin-table_modern_web_auto.html) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_arrow-right_line_both_24.svg`](../../01-icons/line/icon_arrow-right_line_both_24.svg) | ✓ | ✓ | Lucide / ISC | ✓ |
| [`01-icons/fill/icon_arrow-right_fill_both_24.svg`](../../01-icons/fill/icon_arrow-right_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_menu_line_both_24.svg`](../../01-icons/line/icon_menu_line_both_24.svg) | ✓ | ✓ | Lucide / ISC | ✓ |
| [`01-icons/fill/icon_menu_fill_both_24.svg`](../../01-icons/fill/icon_menu_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_workflow_fill_both_24.svg`](../../01-icons/fill/icon_workflow_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_sliders-horizontal_fill_both_24.svg`](../../01-icons/fill/icon_sliders-horizontal_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_scroll-text_line_both_24.svg`](../../01-icons/line/icon_scroll-text_line_both_24.svg) | ✓ | ✓ | Lucide / ISC | ✓ |
| [`01-icons/line/icon_handshake_line_both_24.svg`](../../01-icons/line/icon_handshake_line_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/line/icon_columns-3_line_both_24.svg`](../../01-icons/line/icon_columns-3_line_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_list-filter_fill_both_24.svg`](../../01-icons/fill/icon_list-filter_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_table-2_fill_both_24.svg`](../../01-icons/fill/icon_table-2_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_link_fill_both_24.svg`](../../01-icons/fill/icon_link_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_braces_fill_both_24.svg`](../../01-icons/fill/icon_braces_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`01-icons/fill/icon_archive_fill_both_24.svg`](../../01-icons/fill/icon_archive_fill_both_24.svg) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/navigation/footer_saas-compact_modern_app_390xauto.html`](../../02-components/navigation/footer_saas-compact_modern_app_390xauto.html) | ✓ | ✓ | self-made / MIT | ✓ |
| [`02-components/navigation/nav_sidebar-accordion_modern_web_240x900.html`](../../02-components/navigation/nav_sidebar-accordion_modern_web_240x900.html) | ✓ | — | HyperUI / MIT | — |
| [`02-components/navigation/nav_breadcrumbs-base_modern_web_auto.html`](../../02-components/navigation/nav_breadcrumbs-base_modern_web_auto.html) | ✓ | — | HyperUI / MIT | — |
| [`02-components/navigation/nav_status-bar_modern_app_390x32.html`](../../02-components/navigation/nav_status-bar_modern_app_390x32.html) | — | ✓ | self-made / MIT | — |
| [`02-components/navigation/nav_top-app-bar-small_modern_app_360x64.html`](../../02-components/navigation/nav_top-app-bar-small_modern_app_360x64.html) | — | ✓ | Pixeliro DesignKit / MIT | — |
| [`02-components/navigation/nav_bottom-nav-4_modern_app_360x80.html`](../../02-components/navigation/nav_bottom-nav-4_modern_app_360x80.html) | — | ✓ | Pixeliro DesignKit / MIT | — |
