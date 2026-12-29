# 展示页 2026-12-29 · Web 落地页（第六期）

主题：**Together 同舟**，一个虚构的团队协作工作空间。本期类型：**Web 落地页**；下期：**Web 后台**（见 ../rotation.json）。

## 文件
- landing_web_1440.html / landing_web_1440.png（1440px 宽，整页 **1440×5921**）
- landing_app_390.html / landing_app_390.png（390px 宽，整页 **390×9656**）
- 使用 _tools/shoot_fullpage.py 按 1x 导出两张完整截图。
- 样式引用 ../../00-tokens/tokens.css。从库内组件提取默认状态的标记与样式，并限定样式作用范围；图标与插画 SVG 直接内联。展示层调整了文案、所配图标和响应式布局。
- 定价卡取自库内 04-templates/template_pricing_modern_web_1440.html，展示时将原 Tailwind 外观映射为设计令牌。页面中的客户、品牌和价格均为示例。

## 页面结构
1. 顶部导航与主视觉：协作主题 Hero 插画、主次行动按钮、头像组。
2. 合作品牌 Logo 墙。
3. 六项产品功能卡片。
4. 工作方式：产品下拉菜单与权限分享 Popover。
5. 暗色适用场景：行业标签、教育 / 餐饮 / 医疗场景，以及课程完成和订单送达插画。
6. 快速上手：空状态卡片、卡片骨架屏和列表骨架屏。
7. 客户评价。
8. 三种价格方案。
9. 底部行动区与页脚。

App 390 版采用相同顺序，改为单列布局，并使用库内 App 顶部栏与 App 按钮。

## 本轮新增素材质检结果（自 2026-12-29T04:20:56+0800 以来，共 38 个）
覆盖：collect 10、icons 20、components 5、illustrations 3。**检查 38 个，发现并修复 7 个素材的 7 项问题；复检 38/38 通过。**

- **文件、命名与元数据**：38 个素材文件齐全，命名符合 类型_名称_风格_平台_尺寸；`_meta/<id>.json` 与 index.json 一致，license / license_url 完整。当前总数 **270**。
- **图标**：24 个图标均为 24×24、currentColor、透明底；13 个 line 图标为 1.5px 描边、round 端点与拐角。
- **插画**：3 张 SVG 使用 currentColor；9 张 PNG（1x/2x/3x）尺寸正确，四角透明，Alpha 仅为 0 或 255，可见像素均为令牌色 #314158。
- **组件**：11 个组件仅使用设计令牌，页面底色透明，无半透明阴影，支持亮暗主题；修复后四态齐全。

### 修复详情
- `icon_cake_fill_both_24`：描边路径缺少 `stroke-linejoin="round"`，已补齐。
- `tooltip_plain_modern_app_160x32`：原缺少完整四态，已补充默认、悬停、按下、禁用状态 CSS，保留原默认外观；可通过 data-state 固定展示指定状态。
- `skeleton_list_modern_app_360x120`：原缺少完整四态，已补充默认、悬停、按下、禁用状态 CSS，保留原默认外观；可通过 data-state 固定展示指定状态。
- `nav_drawer_modern_app_360x640`：原缺少完整四态（原先仅有悬停效果），已补充默认、悬停、按下、禁用状态 CSS，保留原默认外观；可通过 data-state 固定展示指定状态。
- `card_empty-state_modern_app_360x300`：原缺少完整四态（原先仅有悬停效果），已补充默认、悬停、按下、禁用状态 CSS，保留原默认外观；可通过 data-state 固定展示指定状态。
- `card_testimonial_modern_web_auto`：原缺少完整四态，已补充默认、悬停、按下、禁用状态 CSS，保留原默认外观；可通过 data-state 固定展示指定状态。
- `card_logo-cloud_modern_web_auto`：原缺少完整四态，已补充默认、悬停、按下、禁用状态 CSS，保留原默认外观；可通过 data-state 固定展示指定状态。
- 上述修改已同步到对应 `_meta/<id>.json` 和 index.json。

## 引用的库内素材（两页合计 45 个；Web 41 个，App 43 个）
另引用 00-tokens/tokens.css。

| 素材文件 | 使用页面 | 来源 | 本轮新增 |
|---|---|---|---|
| `03-illustrations/hero/illustration_hero-collaboration_line_web_960x600.svg` | Web / App | self-made | 是 |
| `03-illustrations/success-state/illustration_course-completed_line_both_480x360.svg` | Web / App | self-made | 是 |
| `03-illustrations/success-state/illustration_order-delivered_line_app_360x270.svg` | Web / App | self-made | 是 |
| `02-components/card/card_feature-icon_modern_web_auto.html` | Web / App | Pixeliro DesignKit |  |
| `01-icons/line/icon_inbox_line_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/line/icon_panel-left_line_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/line/icon_languages_line_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/fill/icon_megaphone_fill_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/fill/icon_heart-pulse_fill_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/fill/icon_navigation_fill_both_24.svg` | Web / App | self-made | 是 |
| `02-components/data-display/avatar_group-initials_modern_app_200x40.html` | Web / App | Pixeliro DesignKit |  |
| `02-components/navigation/nav_top-bar_modern_web_auto.html` | Web | self-made |  |
| `02-components/button/button_primary-secondary_modern_web_auto.html` | Web | self-made |  |
| `01-icons/fill/icon_star_fill_both_24.svg` | Web / App | Heroicons | 是 |
| `01-icons/line/icon_check-circle_line_both_24.svg` | Web / App | self-made |  |
| `02-components/card/card_logo-cloud_modern_web_auto.html` | Web / App | Pixeliro DesignKit | 是 |
| `02-components/navigation/nav_dropdown-menu_modern_web_auto.html` | Web / App | self-made | 是 |
| `02-components/feedback/tooltip_popover_modern_web_auto.html` | Web / App | self-made | 是 |
| `02-components/navigation/nav_tabs-base_modern_app_360x48.html` | Web / App | self-made | 是 |
| `01-icons/line/icon_school_line_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/line/icon_utensils_line_both_24.svg` | Web / App | self-made |  |
| `01-icons/line/icon_heart-pulse_line_both_24.svg` | Web / App | self-made |  |
| `01-icons/line/icon_navigation_line_both_24.svg` | Web / App | self-made |  |
| `01-icons/line/icon_backpack_line_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/fill/icon_chef-hat_fill_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/line/icon_pizza_line_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/line/icon_salad_line_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/fill/icon_bowl_fill_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/fill/icon_pill_fill_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/fill/icon_stethoscope_fill_both_24.svg` | Web / App | self-made | 是 |
| `01-icons/fill/icon_thermometer_fill_both_24.svg` | Web / App | self-made | 是 |
| `02-components/card/card_empty-state_modern_web_auto.html` | Web / App | self-made | 是 |
| `02-components/feedback/skeleton_card_modern_web_auto.html` | Web / App | self-made | 是 |
| `02-components/feedback/skeleton_list_modern_app_360x120.html` | Web / App | Pixeliro DesignKit | 是 |
| `02-components/card/card_testimonial_modern_web_auto.html` | Web / App | Pixeliro DesignKit | 是 |
| `01-icons/fill/icon_quote_fill_both_24.svg` | Web / App | self-made | 是 |
| `02-components/navigation/nav_segmented-control_modern_app_320x36.html` | Web / App | Pixeliro DesignKit |  |
| `04-templates/template_pricing_modern_web_1440.html` | Web / App | HyperUI |  |
| `01-icons/line/icon_check_line_both_24.svg` | Web / App | self-made |  |
| `02-components/feedback/tooltip_plain_modern_app_160x32.html` | Web / App | Pixeliro DesignKit | 是 |
| `02-components/navigation/footer_columns_modern_web_auto.html` | Web / App | Pixeliro DesignKit |  |
| `02-components/navigation/nav_top-app-bar-small_modern_app_360x64.html` | App | Pixeliro DesignKit |  |
| `01-icons/line/icon_search_line_both_24.svg` | App | Lucide |  |
| `02-components/button/button_filled_modern_app_160x40.html` | App | Pixeliro DesignKit |  |
| `02-components/button/button_outlined_modern_app_160x40.html` | App | Pixeliro DesignKit |  |

## 拼装中发现的缺口
已追加到 _meta/gaps-2026-12-29.md。

- **P1 独立的令牌化定价卡**：库内没有独立定价卡组件；本次从 04-templates/template_pricing_modern_web_1440.html 提取三张定价卡，并将 Tailwind 样式映射到 00-tokens。建议补充含推荐方案、四态及亮暗主题的 Web / App 定价卡。
- **P1 FAQ 常见问题折叠组件**：定价区之后缺少可直接使用的 FAQ / Accordion，库内仅有 help-circle 图标，因此本次未加入常见问题区块。
- **P1 中文落地页与移动端适配变体**：Logo 墙、客户评价、功能卡、导航和页脚原文为英文或通用占位内容，本次在展示层改为中文；部分 Web 组件为固定宽度，Logo 墙与页脚需额外适配移动端。建议提供中文默认文案和响应式落地页组件。
- **P2 关键数据统计与底部转化区**：缺少适合落地页的统计数字组（stats banner）和整宽 CTA / 邮箱订阅区块；本次底部行动区由现有按钮和令牌布局组合。
- **P2 图形品牌 Logo 墙与集成生态**：card_logo-cloud_modern_web_auto 只有文字品牌；缺少带图形标识的合作伙伴 Logo，以及展示第三方集成的 integration grid。
- **P2 Web 行业场景切换与配套素材**：行业切换使用了 App 端 nav_tabs-base_modern_app_360x48；缺少 Web 宽版行业场景切换组件、物流专用 truck / package 图标和医疗行业插画。
- **P2 App 端落地页页脚与导航**：页脚仅有 Web 版 footer_columns_modern_web_auto，本次通过展示层 CSS 改为移动布局。建议补充移动端落地页页脚，以及可承载品牌、链接和下拉入口的 App 落地页导航。

## 视觉核验
已查看两张完整 PNG 及其分段截图：中文显示正常，图标与插画完整，未发现重叠、截断或布局错位。浏览器检查未发现页面横向溢出、损坏图片或重复 ID。
