# 展示页 2026-12-30 · App 首页（第八期）

主题：**城间日常 · Cityday**，一个虚构的城市生活 App，整合周末出行、每日目标、城市播客、生活数据、物流与同城动态。本期类型：**App 首页**；下期：**App 表单流程**（见 ../rotation.json）。

## 文件
- home_app_390.html / home_app_390.png（390×4550，@2x 导出，PNG 780×9100）
- home_web_1440.html / home_web_1440.png（1440×2360，@2x 导出，PNG 2880×4720）
- 由 _tools/build_showcase_2026-12-30.py 生成，使用 _tools/shoot_fullpage.py 导出。
- 样式引用 ../../00-tokens/tokens.css。新增组件通过 shadow DOM 直接复用库内结构与样式；图标与插画均从库内 SVG 内联。页面内容均为示例数据。

## 页面结构
- **App 390**：顶栏、搜索与分类筛选、城市出行轮播、八宫格快捷服务、每日目标、优惠券、媒体推荐与播放器、三个生活数据图表、运单、同城动态、消息通知及底部导航。
- **Web 1440**：亮色“发现首页”、暗色“我的日常”、亮色“同城与消息”三屏并列展示，下方为暗色桌面伴生视图，并排展示消费分布、学习时长与物流异常提醒。

## 用到的库内素材（共 45 个）
| 类型 | 素材文件 |
|---|---|
| 组件 | `nav_top-app-bar-small_modern_app_360x64.html`、`badge_count_modern_app_24x16.html`、`input_search-bar_modern_app_360x48.html`、`badge_filter-chips_modern_app_360x40.html`、`card_carousel-banner_modern_app_360xauto.html`（本轮新增）、`nav_quick-actions_modern_app_360xauto.html`（本轮新增）、`card_daily-goal_modern_app_360xauto.html`（本轮新增）、`card_coupon_modern_app_360xauto.html`（本轮新增）、`card_audio-player_modern_app_360xauto.html`（本轮新增）、`chart_line_modern_app_360xauto.html`（本轮新增）、`chart_donut_modern_app_360xauto.html`（本轮新增）、`chart_bar_modern_app_360xauto.html`（本轮新增）、`list_order-card_modern_app_360xauto.html`（本轮新增）、`card_social-feed_modern_app_360xauto.html`（本轮新增）、`card_notification-center_modern_app_360xauto.html`（本轮新增）、`nav_bottom-nav-4_modern_app_360x80.html`、`nav_top-bar_modern_web_auto.html` |
| 图标 | `icon_map-pin_line_both_24.svg`、`icon_share-2_line_both_24.svg`（本轮新增）、`icon_bell_line_both_24.svg`、`icon_search_line_both_24.svg`、`icon_sliders_line_both_24.svg`、`icon_qrcode_fill_both_24.svg`（本轮新增）、`icon_train-front_fill_both_24.svg`（本轮新增）、`icon_bus_fill_both_24.svg`（本轮新增）、`icon_badge-percent_line_both_24.svg`（本轮新增）、`icon_podcast_fill_both_24.svg`（本轮新增）、`icon_film_fill_both_24.svg`（本轮新增）、`icon_notebook-pen_line_both_24.svg`（本轮新增）、`icon_users_fill_both_24.svg`（本轮新增）、`icon_podcast_line_both_24.svg`、`icon_chevron-right_line_both_24.svg`、`icon_radio_line_both_24.svg`（本轮新增）、`icon_chart-column_line_both_24.svg`、`icon_home_fill_both_24.svg`、`icon_inbox_line_both_24.svg`、`icon_user_line_both_24.svg`、`icon_home_line_both_24.svg`、`icon_user_fill_both_24.svg`、`icon_inbox_fill_both_24.svg`（本轮新增）、`icon_refresh_line_both_24.svg`、`icon_phone_line_both_24.svg` |
| 插画 | `illustration_hero-city-travel_line_app_390x300.svg`（本轮新增）、`illustration_hero-media-player_line_app_390x300.svg`（本轮新增）、`illustration_delivery-issue_line_app_360x270.svg`（本轮新增） |

## 本轮新增素材质检结果（自 2026-12-29T18:56:21+0800 以来，共 38 个）
覆盖：collect 10、icons 20、components 5、illustrations 3。**检查 38 个，发现并修复 2 个素材的 2 项问题；复检 38/38 通过。**

- **文件、命名与元数据**：38 个素材文件齐全，命名符合 类型_名称_风格_平台_尺寸；index.json 与 _meta/ 元数据一致。36 个为 MIT；2 个 Lucide 图标保留上游 ISC 协议，均有 license_url。当前素材库总数 **346**。
- **图标（24 个）**：均为 24×24、currentColor、纯透明底。line 图标实际描边为 1.5px，端点与拐角为 round；icon_train-front_line_both_24 和 icon_share-2_line_both_24 内部缩放 0.9，描边值 1.6667 用于补偿，实际仍为 1.5px。
- **插画（3 张）**：SVG 使用 currentColor，无底板与半透明；9 张 PNG（1x/2x/3x）尺寸正确，Alpha 仅为 0 或 255，可见像素为令牌色 #314158。
- **组件（11 个）**：仅使用 00-tokens/tokens.css 令牌，页面透明底，无硬编码色值或非 none 阴影；浏览器检查亮暗两版下默认、悬停、按下、禁用四态均正常。

### 修复详情
- icon_radio_fill_both_24：为 2 条描边路径补充 stroke-linejoin="round"。
- icon_notebook-pen_fill_both_24：为 1 条描边路径补充 stroke-linejoin="round"。
- 已为上述两个图标生成独立预览 _previews/icon_radio_fill_both_24.png 和 _previews/icon_notebook-pen_fill_both_24.png；原总览图视觉效果不变。

## 新发现缺口（已同步至 _meta/gaps-2026-12-30.md）
1. **P1 轮播横幅的插画插槽**：card_carousel-banner 默认只提供小图标位置，本轮需在展示页中改写布局才能放入城市出行插画；缺少支持横版主视觉插画的 App 轮播 / 紧凑 Banner 变体。
2. **P1 App 首页紧凑摘要卡与推荐横滑列表**：完整展示 11 个新组件后，App 首页长图达 390×4550；缺少紧凑版每日目标、消费摘要卡，以及城市目的地 / 播客横向推荐卡。
3. **P1 天气与今日行程卡**：首页顶栏只能显示城市和日期，缺少天气概况及今日行程 / 日程卡片。
4. **P1 下期 App 表单流程**：缺少 App 收货地址表单（省市区三级选择）、城市或配送方式单选列表，以及表单错误汇总 / 提交失败重试页。
5. **P2 社交与优惠详情**：缺少独立的 App 评论输入栏，以及优惠券领取成功弹层。
6. **P2 图表分类色令牌**：缺少独立的 chart series 颜色令牌，环形图将普通消费分类“购物”映射为 --ui-danger，容易被理解为警告。
7. **P2 社交、优惠与健康内容**：缺少社交社区、优惠活动、每日健康主题插画；可补 cloud-sun（天气）、footprints（步行）、droplet（饮水）图标，以及 badge-percent、list-music、send 等图标的 fill 配对。
