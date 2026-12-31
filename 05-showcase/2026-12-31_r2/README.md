# 展示页 2026-12-31_r2 · Web 后台（第十二期）

主题：**云枢开放平台 · CloudPivot Console**（虚构的企业级 API 网关、Webhook 事件总线与微服务可观测性后台）。本期类型：**Web 后台**；下期：**App 首页**（见 `../rotation.json`）。

## 文件
- `admin_web_1440.html` / `admin_web_1440.png`：**1440×3275**，1x 完整长图。
- `admin_app_390.html` / `admin_app_390.png`：**390×4497**（以实测导出尺寸为准），1x 完整长图。
- 由 `_tools/build_showcase_2026-12-31_r2.py` 生成，使用 `_tools/shoot_fullpage.py` 通过 headless Chrome 导出。
- 样式引用 `../../00-tokens/tokens.css`，组件通过 Shadow DOM 原样嵌入库内 HTML/CSS，图标（27 个）与插画（3 张）直接内联库内透明 SVG（Web 版共复用 **38** 个库内素材，App 版复用 **20** 个）。页面品牌、指标与节点数据均为示例。

## 页面结构
1. **侧边导航与顶部栏**：采用本轮新增的 13 组运维/开放平台图标（`activity`、`server`、`hard-drive`、`network`、`key-round`、`webhook`、`plug`、`fingerprint`、`git-branch`、`git-merge`、`bug`、`user-cog`、`file-spreadsheet`），含网关集群负载条、面包屑、全局搜索与快捷按钮。
2. **系统维护通知横幅**：嵌入 `alert_system-maintenance_modern_web_auto`。
3. **核心服务指标与实时趋势**：嵌入 `card_kpi-sparkline_modern_web_auto`。
4. **微服务健康巡检 + 实时聚合分析加载**：左侧嵌入 `card_service-health_modern_web_auto`，右侧搭配本轮新增 `illustration_loading-analytics_line_web_480x360` 线稿插画。
5. **API 密钥管理 + 右侧详情抽屉**：左侧嵌入 `table_api-keys_modern_web_auto`，右侧嵌入 `drawer_detail-panel_modern_web_auto`。
6. **Webhook 投递监控与事件订阅**：双栏嵌入 `list_webhook-deliveries_modern_web_auto` 与 `toggle_webhook-events_modern_web_auto`。
7. **夜间值守暗色模式（`.dark`）**：展示本轮 13 组 Line / Fill 成对图标、两张透明底线稿插画（`illustration_empty-table-filter_line_both_480x360`、`illustration_system-maintenance_line_both_480x360`）及暗色版 `alert_system-maintenance_modern_web_auto`。
8. **企业级多栏页脚**：嵌入 `footer_saas-columns_modern_web_auto`。

## 本轮新增素材质检结果（自 2026-12-31T01:08:12+0800 以来，共 37 个）
覆盖：collect 9、icons 20、components 5、illustrations 3。**检查 37 个，发现并修复 20 个图标元数据缺失 `preview` 字段 + `index.json` `updated_at` 滞后；复检 37/37 全部通过。**

### 修复详情
- **补全 20 个自创图标的 `preview` 字段**：`icons` 环节新增的 20 个图标（`icon_server_fill_both_24` 至 `icon_plug_fill_both_24`）在 `_previews/` 目录已有单图预览 PNG，但 `_meta/<id>.json` 与 `index.json` 遗漏了 `"preview": "_previews/<id>.png"` 字段，已全部补齐并同步刷新 `index.json` 的 `updated_at`。

### 复检内容
- **文件、命名与元数据**：37 个素材文件齐全，命名全部符合 `类型_名称_风格_平台_尺寸`；`_meta/*.json` 与 `index.json` 完全一致，MIT / 开源许可字段完整。当前素材库总数 **497**。
- **图标（26 个）**：全部为 `viewBox="0 0 24 24"`、`currentColor`、纯透明底、无硬编码色值或半透明；line 图标均为 1.5px 描边与 round 端点/拐角；经 headless Chrome `getBBox()` 实测，26 个图标均在 2px 留白安全区内（越界数 0）。
- **组件（8 个）**：全部引用 `00-tokens/tokens.css`，0 个未定义变量、0 个硬编码色值、0 个非 `none` 阴影，透明底，四态齐全，均支持 `.dark` 令牌切换（3 个 collect 组件源文件不含独立 `.dark` 展示块，但已在暗色容器中验证自适应）。
- **插画（3 张）**：SVG 使用 `currentColor`、透明底、无半透明；9 张 1x/2x/3x PNG 尺寸正确，四角全透明，Alpha 通道仅含 0 或 255（`non_binary_alpha = 0`）。

## 新发现缺口（已同步至 `_meta/gaps-2026-12-31.md`）
1. **P1 App 首页核心组件（服务下期「App 首页」轮换）**：缺少移动端首页通知/待办摘要卡（`card_inbox-digest_modern_app_360xauto`）、横向滑动精选卡片流（`list_horizontal-cards_modern_app_360xauto`）及底部安全区浮动操作按钮/胶囊栏。
2. **P1 App 端运维/API 密钥紧凑列表卡**：Web 表格（如 `table_api-keys_modern_web_auto`）在 390px 端需要横向滚动，缺少移动端专属密钥/Webhook 摘要卡片组件。
3. **P2 3 个 collect 组件源文件补充独立暗色对照块**：`card_kpi-sparkline_modern_web_auto`、`drawer_detail-panel_modern_web_auto`、`footer_saas-columns_modern_web_auto` 已支持 `.dark` 令牌切换，可在源文件中补齐独立暗色预览区以统一单图预览体验。
4. **P2 App 首页生活/内容场景图标与插画**：下期轮换为「App 首页」，建议补充移动端首页常用的签到/礼盒/扫一扫/定位/客服/钱包等成对图标及 App 首页欢迎/空态插画。
