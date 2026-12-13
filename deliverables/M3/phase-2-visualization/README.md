# Echo：让每一次思考，都有回音 — M3 Phase 2 商业模式可视化交付物

本目录为南京大学《需求与商业模式创新》课程大作业 **Echo（个人收藏室 + 内容社区）** 的 M3 Phase 2 可视化成果，包含与最终主视频完全一致的商业模式画布（SVG + 高清 PNG）、12 幕最终脚本与实测时间轴分镜、实际旁白文本、同步字幕、12 幕关键帧总览以及可复用 SVG 视觉素材。

## 一、主视频实测规格与口径依据

| 项目 | 实测参数 / 说明 |
| :--- | :--- |
| **交付版本** | `v5.1 终版定稿`（画布贯穿叙事 + 模块定位缩放归位 + 四阶段动态联动） |
| **主视频标题** | 《Echo：让每一次思考，都有回音》 |
| **分辨率与帧率** | `1920 × 1080`（16:9），`24 fps` |
| **音视频编码** | `H.264 (yuv420p)` + `AAC 48 kHz / Stereo` |
| **实际成片时长** | **07:45.11**（`465.11 s`，`11,162` 帧，严格不超过 8 分钟上限） |
| **B 站正式投稿链接** | [BV1EnyNzgEHW](https://www.bilibili.com/video/BV1EnyNzgEHW/)（P1 主视频 `07:52` + P2 讨论花絮 `04:51`，共 `12:43`，2026-12-12 22:44:47 发布，详见 `bilibili-video-link.md`） |
| **高清商业模式画布** | `2400 × 1500 px`（PNG 与可编辑 SVG 与视频内画布完全一致） |

- **当前画布依据**：本目录九模块商业模式画布与旁白内容均以团队 **M1 工作稿 `v0.1`** 为准，未编造任何定价数字、转化率或成本比例（第 10 幕采用定性轻资产结构取舍图，第 11 幕个人会员明确为候选权益）。若后续 M1 冻结的最终版商业模式画布有条目调整，再对照同步更新。
- **命名提议**：本阶段视觉素材统一采用 **Echo**（品牌理念：一段内容在自己心中留下回音，一种思考在他人那里得到回应；Slogan：让每一次思考，都有回音），已提请 M1 确认是否同步至全组正式文档。

## 二、目录与文件索引

```text
deliverables/M3/phase-2-visualization/
├── README.md                              # 本说明文档
├── bilibili-video-link.md                 # B 站正式投稿信息与双分 P 核验记录（BV1EnyNzgEHW）
├── video-script-and-storyboard.md         # 最终 12 幕脚本、实测时间轴（07:45.11 / 24fps）与分镜
├── visual-business-model-canvas.svg       # 可编辑矢量商业模式画布（2400×1500，与视频一致）
├── visual-business-model-canvas.png       # 高清商业模式画布 PNG（2400×1500，可直接插入课程报告）
├── keyframes-overview.png                 # 终版 12 幕代表性关键帧总览（4×3）
├── subtitles.srt                          # 与最终成片逐帧同步的 SRT 字幕（73 条）
├── narration/                             # 12 幕实际使用的纯文本旁白
│   ├── scene_01.txt ... scene_12.txt      # 分幕纯文本旁白
│   └── full_narration.txt                 # 完整旁白合集
└── assets/                                # 可复用矢量素材与视觉规范
    ├── echo-logo.svg                      # Echo 品牌标志（浅色底版）
    ├── echo-logo-dark.svg                 # Echo 品牌标志（深色底版）
    ├── subway-protagonist.svg             # 开场/收尾地铁主角极简细线插画
    ├── dual-space-architecture.svg        # Echo 双空间架构图（视频同款风格）
    ├── visual-style-tokens.json           # 色彩、字体与视频规格 Token 配置
    ├── bmc-modules/                       # 九个商业模式模块独立可编辑 SVG 图稿
    │   └── cs.svg, vp.svg, ch.svg, cr.svg, kr.svg, ka.svg, kp.svg, cost.svg, revenue.svg
    ├── bmc-module-relations.svg           # 五条模块联动与同一播客片段双路径示意图
    ├── product-architecture.svg           # 产品整体结构与 P0/P1/P2 边界示意图
    ├── dual-space-connection.svg          # 个人收藏室与内容社区可选连接关系图
    ├── work-and-fragment-discussion.svg   # 作品级与片段级讨论结构示意图
    ├── ui-wireframes.svg                  # 关键产品界面概念示意图（设计示例）
    └── customer-segments.svg              # 客户细分与两类任务示意图
```

## 三、质量自检摘要

1. **节奏与时长**：实际成片 `07:45.11`（严格 ≤ 8 分钟），九个商业模式模块采用「完整画布高亮定位 → 平滑缩放讲解 → 拉远归位」的递进呈现。
2. **第 12 幕联动同步**：四阶段模块联动、地铁回音呼应与 Echo 品牌收尾均已对齐旁白气口。
3. **口径诚实**：第 10 幕采用定性轻资产取舍对比（无虚构比例），第 11 幕清晰区分免费基础双空间与候选个人会员，不编造定价与转化数字。
4. **排版核验**：`visual-business-model-canvas.png` 与 `keyframes-overview.png` 均经逐帧目视复检，网格缝隙连线清晰，无文字遮挡、裁剪或溢出。
