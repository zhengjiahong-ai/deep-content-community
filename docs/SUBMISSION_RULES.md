# 团队提交路径与协作规则

> 适用项目：深度内容思考与共鸣社区——产品设计与商业模式大作业  
> 仓库：zhengjiahong-ai/deep-content-community  
> 默认分支：main  
> 规则负责人：M1

## 1. 提交总原则

- 每位成员只向自己的 deliverables/Mx/ 目录提交独立成果；跨成员共用的最终文件由 M1 整合。
- 不直接向 main 推送，不覆盖他人文件，不在一个 PR 中混入无关任务。
- 每项成果使用独立工作分支和 Pull Request（PR）；M1 审阅通过后合并。
- 先提交可审阅的 Markdown、SVG、表格或源文件，再补充最终导出件；不要只提交无法编辑的截图。
- 所有路径均相对于仓库根目录。首次提交时按下列路径创建文件即可。

## 2. 各成员固定提交地址

### M1：产品构思、商业模式与总整合

| 交付物 | 仓库路径 |
|---|---|
| 阶段一：驱动因素、HMW、候选创意及筛选 | deliverables/M1/phase-1-ideation/ideation-and-concept-selection.md |
| 阶段二：九模块商业模式画布 | deliverables/M1/phase-2-business-model/business-model-canvas.md |
| 阶段二：画布模块说明、价值流与市场逻辑 | deliverables/M1/phase-2-business-model/business-model-explanation.md |
| 阶段三：团队/公司视角商业故事 | deliverables/M1/phase-3-team-story/team-story.md |
| 阶段四：终稿整合与验收记录 | deliverables/M1/phase-4-integration/integration-and-final-review.md |
| 整合报告工作稿 | reports/FINAL_REPORT_DRAFT.md（由 M1 维护） |

### M2：客户洞察与客户侧复核

| 交付物 | 仓库路径 |
|---|---|
| 阶段一：两类客户移情图 | deliverables/M2/phase-1-customer-insights/empathy-maps.md |
| 阶段一：客户洞察与需求差异分析 | deliverables/M2/phase-1-customer-insights/customer-insight-synthesis.md |
| 阶段二：客户细分与价值主张复核 | deliverables/M2/phase-2-customer-review/customer-value-review.md |
| 阶段三：客户故事与场景真实性复核 | deliverables/M2/phase-3-story-review/customer-story-review.md |
| 阶段四：客户侧交叉审查 | deliverables/M2/phase-4-cross-review/customer-side-final-review.md |

### M3：视觉化思考与多媒体产物

| 交付物 | 仓库路径 |
|---|---|
| 阶段一：教师视觉化要求核对 | deliverables/M3/phase-1-visualization-brief/visualization-requirements.md |
| 阶段二：视频脚本与分镜 | deliverables/M3/phase-2-visualization/video-script-and-storyboard.md |
| 阶段二：画布视觉稿及源文件 | deliverables/M3/phase-2-visualization/visual-business-model-canvas.svg（或等价可编辑源文件） |
| 阶段二：B站发布信息 | deliverables/M3/phase-2-visualization/bilibili-video-link.md |
| 阶段三：客户旅程与交互场景图 | deliverables/M3/phase-3-scenario-visuals/scenario-visuals.md |
| 阶段四：视觉与视频终检 | deliverables/M3/phase-4-media-review/media-final-review.md |

视频文件不要求直接存入 Git 仓库。将视频发布到 B 站，在链接文件中记录标题、URL、发布日期、视频中使用的画布版本和必要说明；脚本、分镜、画布源文件及可复用素材留在仓库。

### M4：市场潜力、客户故事与场景

| 交付物 | 仓库路径 |
|---|---|
| 阶段一：客户与商业机会初步分析 | deliverables/M4/phase-1-opportunity-analysis/opportunity-analysis.md |
| 阶段二：TAM / SAM / SOM 估算 | deliverables/M4/phase-2-market-sizing/market-sizing.md |
| 阶段三：客户视角商业故事 | deliverables/M4/phase-3-customer-journey/customer-story.md |
| 阶段三：完整客户旅程 | deliverables/M4/phase-3-customer-journey/customer-journey.md |
| 阶段三：关键交互场景与触点 | deliverables/M4/phase-3-customer-journey/scenario-design.md |
| 阶段四：市场数据与场景证据审查 | deliverables/M4/phase-4-evidence-review/market-and-scenario-evidence-review.md |

## 3. 分支、提交与 PR 命名

### 分支命名

每个独立任务使用一个分支：

work/m{成员号}/phase-{阶段号}-{简短任务名}

示例：
- work/m2/phase-1-customer-insights
- work/m3/phase-2-visualization
- work/m4/phase-3-customer-journey

分支从最新 main 创建；若期间 main 已有相关更新，提交 PR 前先同步并解决冲突。

### Commit 命名

建议采用：
- docs(M2): add phase-1 customer empathy maps
- assets(M3): add business model video materials
- docs(M4): add customer journey and scenario design

### PR 标题

统一格式：

[M2][Phase 1] 客户洞察与移情图

PR 只包含一个成员的一项逻辑交付，确有紧密关联的配套文件可以放在同一 PR。

## 4. 每项交付的文件结构

优先使用 Markdown。每份主要交付至少包含：

1. **任务与负责人：**成员编号、阶段、交付物名称。
2. **结论摘要：**本次得到的核心结论。
3. **分析过程：**让其他成员能理解结论如何形成。
4. **证据与来源：**事实、推断、假设分开；外部来源给出标题、机构/作者、日期、URL 和访问日期。
5. **限制与待确认项：**明确未知内容，不用确定语气掩盖缺口。
6. **与下游任务的关系：**说明哪些结论可被其他成员直接使用，哪些仍需 M1 决策。
7. **自检清单：**按本任务验收标准逐项确认。

图表优先提供 SVG 或可编辑源文件；必要时同时提供 PNG/PDF 预览。演示文稿或其他二进制文件应保留源文件，避免只交截图。

## 5. PR 描述模板

每个 PR 的说明至少回答：

- 负责人 / 阶段：
- 交付物路径：
- 本次完成：
- 核心结论：
- 证据来源与限制：
- 仍待确认的问题：
- 对产品定义 / 商业模式画布的影响：
- 自检结果：
- 是否需要 M1 裁定：

若 PR 修改已经冻结的目标客户、产品范围、价值主张、九模块画布或收入模式，必须在 PR 标题或正文中明确标注“涉及冻结决策”，不得悄悄改变。

## 6. 研究证据和内容规范

1. 事实（FACT）、推断（INFERENCE）和假设（HYPOTHESIS）必须区分。
2. 8 份真实访谈是便利样本，只支持定性理解，不推算总体比例。
3. 16 份 AI 模拟材料只能辅助探索反例，不得作为真实用户证据、市场统计或用户原话引用。
4. 不虚构用户数量、市场规模、转化率、付费率、价格、收入、成本或合作关系。
5. 市场规模估算必须说明数据来源、统计口径、地区、时间、计算公式和假设。
6. 竞品功能应区分官方说明、实际体验和用户反馈；“未观察到”不能直接写成“不支持”。
7. 不把分享或评论行为直接推导为用户愿意迁移到新社区。
8. 保护访谈对象隐私，使用 U01—U08 等匿名编号，不提交可识别个人的信息。
9. 新商业模式画布是课程设计方案，不是已运营或已验证的业务事实。
10. 会员价格与付费意愿没有运营证据时，只能写成待验证的设计假设。

## 7. 审阅、合并和阶段冻结

- M1 是所有阶段交付的最终验收者；其他成员可提出交叉审阅意见。
- PR 未通过审阅前，不得标记为阶段完成。
- M1 合并 PR 后，在阶段计划中更新状态并记录冻结版本或提交链接。
- 发现事实错误、证据缺口或跨章节矛盾时，退回对应负责人修订。
- 阶段冻结只代表本次课程方案形成稳定版本；不代表产品已上线或市场假设已被验证。
- 任何人发现需要修改已冻结内容时，先开 PR 并说明理由、证据和影响，由 M1 裁定是否解冻。

## 8. 禁止事项

- 不直接向 main 推送或强制覆盖历史文件。
- 不把多名成员的工作混在一个提交中。
- 不只提交图片而不提供可编辑内容或源文件。
- 不把 AI 模拟访谈伪装成真实访谈。
- 不复制未经核实的外部数据或把推断包装成事实。
- 不擅自修改统一产品定位或商业模式画布。
- 不把未完成内容标记为 PASS，也不以“已提交”替代验收。

## 9. 最终提交

最终整合报告由 M1 维护在 reports/FINAL_REPORT_DRAFT.md，并导出教师要求的最终格式。B站视频由 M3 发布并在规定路径提交链接。最终提交由 M1 统一完成。

教师公布的最终提交期限为 **2026-12-28 20:00（北京时间）**；本规则不另设成员内部截止日期。
