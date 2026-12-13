# Echo 客户旅程与关键交互场景视觉化说明

> **负责人**：M3（汪一航，`wonder37-debug`）｜**阶段**：Phase 3（商业故事与客户场景设计）  
> **日期**：2026-12-13  
> **上游依据**：M1 九模块商业模式画布 v1.0（PR #31，`dafc6d3`）、M2 客户洞察与阶段二复核（PR #32，`294a447`）、M4 阶段三客户故事/客户旅程/关键交互场景（PR #36，`d50d3b6`，含 M1 两轮审阅裁定）  
> **设计方案性质声明**：本文件及全部 10 张视觉稿均属于**课程产品设计方案与预期路径示意**，不是已上线产品的实测截图或运营数据。文中与图中出现的角色「小林（28 岁，产品运营）」「小苏（24 岁，研究生）」为合成角色；「EP.18」「24:15」「民俗与庙会」「民俗其实是被需要才留下来的」「12 条回复」等均为情景示例，不代表真实节目内容、受访者原话或真实社区数据。

---

## 1. 任务与负责人

- **成员编号与职责**：M3（视觉化思考与多媒体表达负责人）
- **阶段与交付物**：Phase 3 —— 客户旅程与交互场景图（固定路径 `deliverables/M3/phase-3-scenario-visuals/scenario-visuals.md`）
- **交付范围**：
  1. 双路径七阶段客户旅程总览图及路径 A / 路径 B 七阶段详细旅程矩阵图（3 组 SVG + 高清 PNG）
  2. 双空间核心交互流向图（1 组 SVG + 高清 PNG）
  3. S1–S6 六个关键交互场景视觉稿（6 组 SVG + 高清 PNG）
  4. 本说明文档与可复现生成脚本（`scripts/`）
- **视觉风格延续**：严格延续第二阶段 `deliverables/M3/phase-2-visualization/assets/visual-style-tokens.json` 定义的「温润纸感·极简细线插画风」（暖纸底 `#FAF7F2` + 点阵、`#1E293B` 墨色线条、`#2563EB` 路径 A 个人收藏室、`#0D9488` 路径 B 内容社区、`#7C3AED` 跨空间自愿连接、`#D97706` 核心锚点与独立闭环、`#DC2626` 异常/降级/隐私红线，并复用 `echo-logo.svg` 原始矢量路径）。

---

## 2. 结论摘要

1. **双入口独立闭环清晰成立**：视觉化完整呈现了「路径 A：个人收藏室（默认私密，保存+回找即闭环）」与「路径 B：内容社区（免登录可读，只看不发即完成体验）」两条互不前置的实线闭环，以及仅在「使用」阶段按需触发的两条虚线自愿连接（S4 分享到社区、S5 收藏讨论回收藏室）。
2. **严格落实 PR #36 M1 审阅裁定**：两条路径统一采用「认知、评估、购买、使用、售后、评价、复购」七阶段结构；路径 A「回找」归属「使用」而非「售后」；路径 A「购买」指标使用「保存后账号创建率」，路径 B「使用」指标使用「浏览到回复转化率（回复人数 ÷ 浏览人数）」。
3. **四条隐私与降级红线全部落地到界面层**：个人记录默认私密；S4 发布前必须当次显式选择公开范围（默认不预选）；S3 冷启动零讨论页不展示私人收藏数或虚构热度；S5 原讨论被删除或隐藏后停止展示被删完整原文，仅保留用户批注与来源失效状态。
4. **可编辑源文件与高清预览完备**：全部 10 张图均提供可编辑矢量 `.svg` 源文件、1920px 宽高清 `.png` 预览图与 Python 生成脚本，且每张 PNG 均已完成逐张视觉核查。

---

## 3. 上游依据与冲突核对（M1 / M2 / M4）

| 上游来源 | 仓库路径 / PR | 本阶段直接吸收的关键基线 |
| --- | --- | --- |
| M1 商业模式画布 v1.0 | `deliverables/M1/phase-2-business-model/business-model-canvas.md`（PR #31） | 双空间架构、基础功能免费（含检索/导出/隐私/举报）、个人会员为可选候选权益且不预设价格与转化率、不自建播放器与不托管完整音频。 |
| M2 客户洞察与阶段二复核 | `deliverables/M2/phase-1-customer-insights/`、`deliverables/M2/phase-2-customer-review/customer-value-review.md`（PR #32） | U01–U08 定性动机线索与 U02/U06 反向证据；明确「收藏讨论（S5）」目前无真实行为证据，列为 HYPOTHESIS 候选能力。注：截至 2026-12-13，M2 尚未提交 Phase 3 客户故事复核 PR（`deliverables/M2/phase-3-story-review/customer-story-review.md` 尚未入库），后续若 M2 提出修订意见，M3 将按需同步更新。 |
| M4 阶段三交付与 M1 审阅意见 | `deliverables/M4/phase-3-customer-journey/`（PR #36，已合并至 `d50d3b6`） | 三个设计情景故事、双路径七阶段旅程、S1–S6 场景与降级方案；吸收 PR #36 第一轮 5 项修订与第二轮 2 项指标口径统一。 |
| M3 第二阶段视觉规范 | `deliverables/M3/phase-2-visualization/assets/visual-style-tokens.json`、`echo-logo.svg` | 延续配色、字体、Logo 矢量与 `EP.18 / 24:15 / 民俗` 统一示例，保证阶段二视频、画布与阶段三场景图口径一致。 |

**冲突检查结果**：经逐项比对，当前 `main`（`d50d3b6`）下 M1 画布 v1.0 与 M4 PR #36 已完成对齐，未发现需修改他人文件的硬性矛盾；M2 Phase 3 复核尚未提交属于正常协作时序缺口，已在第 11 节记录。

---

## 4. 客户旅程视觉图（Task 1）

### 4.1 双路径七阶段客户旅程总览

![Echo 双路径七阶段客户旅程总览](previews/customer-journey-overview.png)

- 矢量源文件：[assets/customer-journey-overview.svg](assets/customer-journey-overview.svg)｜高清预览：[previews/customer-journey-overview.png](previews/customer-journey-overview.png)
- **结构要点**：上下并行呈现路径 A（个人收藏室）与路径 B（内容社区）的七阶段主线；跨空间连接仅以紫色虚线标注在「04 使用」阶段之间，强调两入口可独立闭环；底部显式列出「锚点缺失 / 社区冷启动 / 只存不聊」三条失败与降级保护。

### 4.2 路径 A：个人收藏室七阶段详细旅程矩阵

![路径 A：个人收藏室七阶段详细旅程矩阵](previews/customer-journey-personal.png)

- 矢量源文件：[assets/customer-journey-personal.svg](assets/customer-journey-personal.svg)｜高清预览：[previews/customer-journey-personal.png](previews/customer-journey-personal.png)
- **结构要点**：围绕合成角色小林（`EP.18 · 24:15`），按「用户目标 / 关键行为 / 核心触点 / 主要阻碍 / 产品响应与兜底 / 待验证指标」展开七阶段矩阵；明确「回找」归属「使用」，「购买」指标使用 M1 审阅定稿的「保存后账号创建率 / 会员页访问率」，所有指标均不设目标值。

### 4.3 路径 B：内容社区七阶段详细旅程矩阵

![路径 B：内容社区七阶段详细旅程矩阵](previews/customer-journey-community.png)

- 矢量源文件：[assets/customer-journey-community.svg](assets/customer-journey-community.svg)｜高清预览：[previews/customer-journey-community.png](previews/customer-journey-community.png)
- **结构要点**：围绕合成角色小苏（群聊链接进入 `EP.18` 作品页），强调多数情况下「购买」是 0 元且无账号的浏览体验；准确引用 E-219（54.6% 读评论、19.4% 发评论，两项可重叠，不推算纯浏览比例），使用阶段指标采用 M1 审阅定稿的「浏览到回复转化率（回复人数 ÷ 浏览人数）」。

---

## 5. 双空间核心交互流向图（Task 2）

![Echo 双空间核心交互流向图](previews/dual-space-flow.png)

- 矢量源文件：[assets/dual-space-flow.svg](assets/dual-space-flow.svg)｜高清预览：[previews/dual-space-flow.png](previews/dual-space-flow.png)
- **四条流向说明**：
  - **流向 A（蓝色实线）**：外部内容 → 系统分享/手工记录 → 个人收藏室（默认私密）→ 日后检索回顾 → 返回原内容（失败降级链接+快照）→ **独立退出点 A**。
  - **流向 B（青色实线）**：作品/讨论链接 → 社区作品页（免登录可读）→ 片段讨论串（带锚点上下文）→ 治理与撤回保障 → **独立退出点 B**（阅读后直接离开或回访）。
  - **流向 C（紫色虚线，A → B，对应 S4）**：个人收藏室 → 主动点「带到社区」→ 选择挂载位置 → 发布预览与公开范围显式确认（默认不预选）→ 社区讨论。
  - **流向 D（紫色虚线，B → A，对应 S5）**：社区片段讨论 → 主动点「收藏讨论」→ 按需登录 → 保存来源关联与可选批注 → 个人收藏室（类型标为「讨论」）。

---

## 6. 六个关键交互场景视觉稿（Task 3）

### 6.1 S1：保存一个播客片段（路径 A 入口）

![S1 保存一个播客片段](previews/s01-fragment-capture.png)

- 源文件：[assets/s01-fragment-capture.svg](assets/s01-fragment-capture.svg)｜预览：[previews/s01-fragment-capture.png](previews/s01-fragment-capture.png)
- **核心设计**：在播客 App 现场经系统分享呼出轻量收藏卡，自动带入可得元数据，随记与标签均可选，默认「仅自己可见」；保存完成仅给轻提示，不弹分享弹窗；无账号先本地保存。右侧显式给出「无时间点参数（标待补）」与「无任何元数据（仅存文字、出处未记录）」两类降级态，并将「3 步内完成」标为待验证设计目标（HYPOTHESIS）。

### 6.2 S2：凭记忆找回记录并返回来源（路径 A 核心回流）

![S2 凭记忆找回记录并返回来源](previews/s02-search-and-revisit.png)

- 源文件：[assets/s02-search-and-revisit.svg](assets/s02-search-and-revisit.svg)｜预览：[previews/s02-search-and-revisit.png](previews/s02-search-and-revisit.png)
- **核心设计**：检索「民俗」同时匹配随记正文、来源标题与所属作品，按保存时间倒序（不做黑箱相关度）；详情页明确展示外部来源跳转且声明「不内置播放器」；跳回失败时展示「链接可能已失效」与「本地来源快照（非原文）」，并提供打开原链接与重新绑定入口；空搜索结果给出「按保存时间浏览 / 按来源浏览」两条备选路径。

### 6.3 S3：直接进入社区浏览讨论（路径 B 入口）

![S3 直接进入社区浏览讨论](previews/s03-community-browse.png)

- 源文件：[assets/s03-community-browse.svg](assets/s03-community-browse.svg)｜预览：[previews/s03-community-browse.png](previews/s03-community-browse.png)
- **核心设计**：从群聊链接直达浏览器作品页，未登录即可完整阅读片段列表与讨论串（不设注册墙、不放「注册解锁更多」漏斗），回复或收藏时才按需登录，看完可直接离开；冷启动 0 讨论页仅提示「这个片段还没有公开讨论」并提供「看看其他已有讨论的片段 / 写下第一条」入口，严禁展示私人收藏数或虚构热度。

### 6.4 S4：从收藏室主动分享到社区（A → B 自愿连接）

![S4 从收藏室主动分享到社区](previews/s04-share-to-community.png)

- 源文件：[assets/s04-share-to-community.svg](assets/s04-share-to-community.svg)｜预览：[previews/s04-share-to-community.png](previews/s04-share-to-community.png)
- **核心设计**：入口靠后置于详情页次要区域；选择挂载到具体片段或作品级后进入发布预览，清晰区分「引用片段与出处」和「我的随记」；公开范围采用**默认不预选**的强制单选（「仅链接可见」或「所有可浏览该作品的人」），未选前发布按钮置灰，取消即回到私密；来源锚点失效时允许发布但显式标明「来源链接失效」。

### 6.5 S5：将有启发的讨论收藏回个人收藏室（B → A 自愿连接）

![S5 将有启发的讨论收藏回个人收藏室](previews/s05-save-discussion.png)

- 源文件：[assets/s05-save-discussion.svg](assets/s05-save-discussion.svg)｜预览：[previews/s05-save-discussion.png](previews/s05-save-discussion.png)
- **核心设计**：在讨论条目点击收藏触发按需登录（涉及写入个人库），收藏卡展示原回复、作者、所属作品片段、原讨论链接与可选批注，入库后类型标为「讨论」与普通「片段」区分；原讨论被作者删除或隐藏后，收藏室显示「原内容已删除」，**不再展示被删完整原文**，仅保留用户批注与来源失效状态及「删除这条收藏」入口。本场景明确标定为候选能力（HYPOTHESIS，不列入 P0 必需项）。

### 6.6 S6：隐私控制、数据导出与售后处理（双空间保障）

![S6 隐私控制、数据导出与售后处理](previews/s06-privacy-and-support.png)

- 源文件：[assets/s06-privacy-and-support.svg](assets/s06-privacy-and-support.svg)｜预览：[previews/s06-privacy-and-support.png](previews/s06-privacy-and-support.png)
- **核心设计**：以四象限治理视图呈现：(1) 三档公开范围（仅自己默认 / 仅链接可见 / 所有可浏览者，每次分享独立选择不继承）；(2) 基础导出免费（Markdown/HTML）vs 批量导出属候选个人会员（不预设价格），导出失败支持重试与分批；(3) 删除二次确认且默认不联动删除社区帖；(4) 一级举报入口 + 站内反馈 + 超时升级人工队列（计入成本项 C$，不虚构 SLA 时限）以及失效链接重绑。

---

## 7. 跨交付物追溯矩阵（场景 × 故事 × 旅程 × 画布）

| 场景编号 | 对应视觉文件 | 对应客户故事（M4 `customer-story.md`） | 对应客户旅程阶段（M4 `customer-journey.md`） | 对应商业模式画布模块（M1 `business-model-canvas.md`） |
| --- | --- | --- | --- | --- |
| S1 保存片段 | `s01-fragment-capture.svg` | 故事一：小林通勤听 EP.18 顺手保存（含无时间点降级） | 路径 A：认知 → 评估 → 购买 → 使用 | CH（系统分享入口）、VP（片段+出处+随记）、KA（解析定位）、KR（来源信息）、RS（基础免费） |
| S2 找回记录 | `s02-search-and-revisit.svg` | 故事一：周四晚搜「民俗」找回并点回 24:15 | 路径 A：使用（含回找）→ 售后（失效重绑）→ 评价 | KR（个人记录与检索索引）、KA（检索/回跳/失效维护）、VP（找回并回到来源）、C$（不自建播放器） |
| S3 直接看讨论 | `s03-community-browse.svg` | 故事二：小苏从群聊链接进 EP.18 作品页只看不发 | 路径 B：认知 → 评估 → 购买 → 使用 → 评价 | CH（作品/讨论链接直达）、VP（浏览是一等公民）、CR（允许只看不发、初期集中运营少量作品） |
| S4 分享到社区 | `s04-share-to-community.svg` | 故事三：小林主动将随记带到 EP.18 24:15 片段 | 路径 A「使用」→（虚线自愿）→ 路径 B「使用」 | VP（分享是选项）、CR（默认私密与公开范围自主）、KA（按作品与片段组织讨论） |
| S5 收藏讨论 | `s05-save-discussion.svg` | 故事二/三：小苏次日回访收藏讨论；小林收藏回复 | 路径 B「使用」→（虚线自愿）→ 路径 A「使用」 | VP（讨论回流）、CR（撤回与隐私边界）、KR（讨论关联）、RS（基础免费，候选能力 HYPOTHESIS） |
| S6 隐私与售后 | `s06-privacy-and-support.svg` | 故事五节边界说明（失效锚点、版权与数据归属） | 路径 A / B：售后 → 复购（可选会员边界） | CR（隐私/举报治理）、RS（基础导出免费 vs 批量导出会员候选）、KA（治理与维护）、C$（审核与支持成本） |

---

## 8. 竞品差异与设计取舍（诚实口径）

本设计**不宣称**「时间戳评论」「作品摘录」或「稍后阅读」为 Echo 首创，而是基于已有竞品观察做出结构取舍：

| 已有产品形态 | 已存在的能力（客观承认） | Echo 双空间设计的选择性取舍 |
| --- | --- | --- |
| 小宇宙等播客平台 | 已具备单集内时间戳评论与播客收听体验 | Echo 不自建播放器、不搬运完整音频，聚焦跨来源个人思考归档（默认私密）与不依赖特定播客 App 的独立作品/片段讨论入口。 |
| 豆瓣书影音 / 笔记摘录 | 已具备作品条目、书评影评与摘录功能 | Echo 强调「保存时默认私密、检索面向个人随记、分享前显式选范围」的双空间解耦，不以公开短评作为个人记录的前提。 |
| Cubox / 稍后阅读与备忘录 | 已具备网页收藏、摘录与全文保存能力；实测（E-340）显示跳回微信原页往往仅到顶部 | Echo 显式承认跨平台精确定位可能失效，将「锚点待补」「链接失效重绑」「本地来源快照（非全文复制）」作为一等降级态设计，而非隐藏失败。 |

> 注：以上竞品能力对照严格遵守 `docs/SUBMISSION_RULES.md` 第 6.6 条，不将「未观察到」写成「竞品不支持」。

---

## 9. 证据分级与待验证清单（FACT / INFERENCE / HYPOTHESIS / TBD）

| 分类 | 具体条目 | 来源依据 |
| --- | --- | --- |
| **FACT（事实）** | 2024 年播客调查显示 54.6% 受访者阅读评论、19.4% 发表评论（两项可重叠，不推算纯浏览比例）；复旦报告显示 23.7% 单集评论区出现多轮对话。 | E-219、E-109（经 M1/M4 核验） |
| **FACT（事实）** | 团队对 Cubox 的实测显示跳回微信原网页仅能到达页面顶部，跨平台精确锚点回跳存在现实限制。 | E-340（M4 `scenario-design.md`） |
| **FACT（事实）** | 8 份真实访谈（U01–U08，便利样本）提供定性任务线索：U05 切备忘录灵感断、U07 截图丢出处、U03/U06 旧记录回找不便、U01/U04 交流动机，以及 U02/U06 现有办法够用、U05/U06 对公开讨论兴趣弱的反向证据。 | `deliverables/M2/phase-1-customer-insights/` |
| **INFERENCE（推断）** | 路径 A 评估阶段的操作成本决定用户去留（由 U05/U08 表述推断）；无障碍基础导出有助于建立信任（由 U08 推断）。 | M4 `customer-journey.md`、`scenario-design.md` |
| **HYPOTHESIS（待验证假设）** | S1「3 步内完成保存」设计目标；第三方播客 App 分享参数带入成功率；「不装 App 免登录可读」对回复转化的影响；S5「讨论收藏」是否会被真实使用；个人会员（同步/批量导出/高级检索）的真实付费意愿；所有旅程待验证指标（无目标值）。 | M1 画布 v1.0、M2 复核、M4 阶段三文档 |
| **TBD（待定）** | 个人会员具体定价策略；社区举报处理的具体人工响应时限（SLA）；首期冷启动合作创作者名单；M2 Phase 3 客户故事真实性复核后的微调意见。 | 留待后续阶段或原型验证后决定 |

---

## 10. 视觉资产清单与课程报告使用建议

全部源文件位于 `deliverables/M3/phase-3-scenario-visuals/`：

| 序号 | 矢量源文件（`assets/`） | 高清预览（`previews/`） | 推荐报告插图位置 |
| --- | --- | --- | --- |
| 1 | `customer-journey-overview.svg` | `customer-journey-overview.png` | 课程报告「客户旅程」总起整页大图 |
| 2 | `customer-journey-personal.svg` | `customer-journey-personal.png` | 路径 A 个人收藏室七阶段拆解节 |
| 3 | `customer-journey-community.svg` | `customer-journey-community.png` | 路径 B 内容社区七阶段拆解节 |
| 4 | `dual-space-flow.svg` | `dual-space-flow.png` | 产品架构与「双空间独立且自愿连接」说明节 |
| 5 | `s01-fragment-capture.svg` | `s01-fragment-capture.png` | 关键交互场景 S1（路径 A 入口，评审优先查看） |
| 6 | `s02-search-and-revisit.svg` | `s02-search-and-revisit.png` | 关键交互场景 S2（路径 A 回找与失效降级） |
| 7 | `s03-community-browse.svg` | `s03-community-browse.png` | 关键交互场景 S3（路径 B 入口与冷启动降级，评审优先查看） |
| 8 | `s04-share-to-community.svg` | `s04-share-to-community.png` | 关键交互场景 S4（A → B 隐私显式选择） |
| 9 | `s05-save-discussion.svg` | `s05-save-discussion.png` | 关键交互场景 S5（B → A 候选能力与原帖删除态） |
| 10 | `s06-privacy-and-support.svg` | `s06-privacy-and-support.png` | 关键交互场景 S6（隐私、导出、删除与治理） |

- **复现命令**：在 `deliverables/M3/phase-3-scenario-visuals/scripts/` 目录下依次运行 `python3 generate_journeys_and_flow.py` 与 `python3 generate_scenarios.py`，即可重新生成全部 10 份 SVG 与 1920px PNG。

---

## 11. 限制与待 M1 确认项

1. **M2 Phase 3 复核尚未入库**：截至 2026-12-13，仓库中尚无 M2 的 `customer-story-review.md` PR。若 M2 后续对客户故事、场景真实性或 S5 呈现方式提出修订意见并经 M1 确认，M3 将基于脚本快速同步修订视觉稿。
2. **示例数据边界**：所有图稿中的 `EP.18 / 24:15 / 12 条回复 / 小林 / 小苏` 均为统一情景示例；若 M1 在终稿整合时希望统一更换示例文案，可直接修改 `scripts/` 对应文本并一键重渲染。
3. **非实测原型声明**：本组视觉稿属于低—中保真产品交互方案示意，用于评审商业逻辑与界面约束，不代表已开发完成的上线软件。
4. **待 M1 裁定事项**：本次交付完全遵循冻结版画布 v1.0 与 PR #36 审阅意见，**不涉及修改冻结决策**；仅请 M1 确认：(a) 10 张图稿的版面与口径是否满足最终课程报告插图要求；(b) 是否批准合并作为 Phase 3 M3 视觉化交付基准。

---

## 12. 自检清单与下游衔接

### 12.1 M3 自检（逐项核验，不虚标）

- [x] 全部交付仅位于 `deliverables/M3/phase-3-scenario-visuals/`，未修改其他成员文件，未混入 Phase 2 B 站链接 PR（PR #34）内容
- [x] 延续第二阶段「温润纸感·极简细线插画风」与 `echo-logo.svg` 品牌资产，视觉口径与画布 v1.0、视频 Scene 04 一致
- [x] 两条客户旅程均严格按「认知、评估、购买、使用、售后、评价、复购」七阶段展开，回找归属「使用」，指标口径与 PR #36 M1 二轮审阅完全一致
- [x] 双空间流向图清晰区分两条实线独立闭环、两条虚线自愿连接及两个独立退出点
- [x] S1–S6 全部覆盖正常主路径与失败/降级态（无时间点、无元数据、空搜索、跳回失败、0 讨论冷启动、原讨论删除、导出失败）
- [x] 四条隐私红线全部落实：默认私密、S4 发布前不预选公开范围、S3 冷启动不展示私人收藏数、S5 原帖删除不续展完整原文
- [x] 未编造会员定价、转化率、付费率、SLA 承诺或虚构热度；每张图均标注「设计方案示意」与示例数据说明
- [x] 全部 10 份 SVG 均已通过 `cairosvg` 渲染为高清 PNG，并逐张完成视觉检查（已修复 S1 图标截断、S1/S3 `✕` 缺字形、S5/S6 换行溢出四处问题并复检通过）
- [ ] 待 M1 审阅验收后方可标记为 Phase 3 完成（遵循 `docs/SUBMISSION_RULES.md` 第 7 节）

### 12.2 与下游任务的衔接

- **供 M1（总整合）**：可直接引用 `previews/*.png` 嵌入 `reports/FINAL_REPORT_DRAFT.md` 并在导出 PDF/Word 时使用对应 SVG/PNG 高清图；建议优先在正文嵌入总览图、`dual-space-flow.png`、`s01-fragment-capture.png` 与 `s03-community-browse.png`，其余场景图按章节或附录排布。
- **供 M2（Phase 3 复核 / Phase 4 交叉审查）**：可直接核对图稿中对 U01–U08、E-219、E-340 的引用口径及 S5 候选能力定性是否严谨。
- **供 M3（Phase 4 视觉终检）**：将在 `deliverables/M3/phase-4-media-review/media-final-review.md` 中对 Phase 2 画布、B 站成片与 Phase 3 全部 10 张图做跨阶段口径终检。
