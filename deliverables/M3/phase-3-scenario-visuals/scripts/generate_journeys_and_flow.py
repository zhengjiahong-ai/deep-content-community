#!/usr/bin/env python3
"""Generate the 3 customer journey SVGs and 1 dual-space core flow SVG + HD PNG previews."""

from pathlib import Path
import cairosvg

from svg_kit import (
    TOKENS,
    card,
    icon_lock,
    icon_warning,
    page_chrome,
    pill,
    text_el,
    wrapped_text,
)

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
PREVIEWS_DIR = BASE_DIR / "previews"


def save_svg_and_png(name: str, svg_content: str, png_width: int = 1920) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
    svg_path = ASSETS_DIR / f"{name}.svg"
    png_path = PREVIEWS_DIR / f"{name}.png"
    svg_path.write_text(svg_content, encoding="utf-8")
    cairosvg.svg2png(
        bytestring=svg_content.encode("utf-8"),
        write_to=str(png_path),
        output_width=png_width,
    )
    print(f"Generated {svg_path.name} + {png_path.name}")


def build_journey_overview() -> str:
    w, h = 1920, 1080
    header, footer = page_chrome(
        w,
        h,
        badge="TASK 1 · OVERVIEW",
        title="Echo 双路径七阶段客户旅程总览",
        subtitle="两条独立入口（实线闭环）｜自愿连接仅在「使用」阶段可选触发（虚线）",
        footer_left="设计预期路径示意（非真实运营数据，未设指标目标值）｜示例：EP.18 · 24:15 · 民俗与庙会 · 12 条回复均为情景示例",
        badge_bg=TOKENS["gold_bg"],
        badge_fg=TOKENS["gold"],
    )
    parts = [header]

    # Top Legend Strip
    ly = 124
    parts.append(card(44, ly, 1832, 46, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    lx = 68
    parts.append(f'<line x1="{lx}" y1="{ly+23}" x2="{lx+36}" y2="{ly+23}" stroke="{TOKENS["indigo"]}" stroke-width="3" marker-end="url(#arr-indigo)" />')
    parts.append(text_el(lx + 46, ly + 28, "路径 A：个人收藏室（独立闭环，默认私密）", size=13.5, fill=TOKENS["ink"], weight="600"))

    lx = 468
    parts.append(f'<line x1="{lx}" y1="{ly+23}" x2="{lx+36}" y2="{ly+23}" stroke="{TOKENS["teal"]}" stroke-width="3" marker-end="url(#arr-teal)" />')
    parts.append(text_el(lx + 46, ly + 28, "路径 B：内容社区（独立闭环，免登录可读）", size=13.5, fill=TOKENS["ink"], weight="600"))

    lx = 868
    parts.append(f'<line x1="{lx}" y1="{ly+23}" x2="{lx+38}" y2="{ly+23}" stroke="{TOKENS["purple"]}" stroke-width="2.6" stroke-dasharray="6,4" marker-end="url(#arr-purple)" />')
    parts.append(text_el(lx + 48, ly + 28, "跨空间自愿连接（可选分支，非必经步骤）", size=13.5, fill=TOKENS["purple"], weight="600"))

    lx = 1298
    parts.append(f'<rect x="{lx}" y="{ly+13}" width="18" height="18" rx="4" fill="{TOKENS["coral_bg"]}" stroke="{TOKENS["coral"]}" stroke-width="1.4" />')
    parts.append(text_el(lx + 26, ly + 28, "失败与降级保护（锚点缺失 / 冷启动 / 隐私边界）", size=13.5, fill=TOKENS["coral"], weight="600"))

    stages_a = [
        ("1", "认知", "听播客/读长文时产生想法", "原平台系统分享菜单\n或粘贴链接入口", "不离开原播放现场"),
        ("2", "评估", "第一次试存，看是否带出处", "轻量收藏卡：自动带入\n标题、时间点与链接", "随记可选，不强制分类"),
        ("3", "购买", "免费获取使用资格", "基础免费（先存后建号）\n个人会员为可选升级", "保存后账号创建率"),
        ("4", "使用", "保存片段 + 日后检索回找", "收藏卡、搜索框与回跳\n回找归属「使用」阶段", "★ 核心闭环 · 默认私密"),
        ("5", "售后", "处理失效、导出与删除", "失效重新绑定、基础导出\n免费、删除二次确认", "不把回找拆进售后"),
        ("6", "评价", "与截图/备忘录自我对比", "靠真实找回体验建立价值\n不做弹窗催评", "30 日留存待验证"),
        ("7", "复购", "决定持续免费用或升级", "继续免费使用；或按需\n订阅高级同步/批量导出", "不预设价格与转化率"),
    ]

    stages_b = [
        ("1", "认知", "在群/主播处看到讨论链接", "微信、兴趣社群或\n创作者主页直达链接", "链接可预览片段上下文"),
        ("2", "评估", "判断讨论有没有信息量", "作品页（不装 App 可读）\n按片段/时间点组织", "冷启动不展示私人收藏数"),
        ("3", "购买", "零门槛免费浏览", "浏览免登录；仅回复或\n收藏时按需登录；会员可选", "浏览是一等公民"),
        ("4", "使用", "读懂理解；可选回复或收藏", "片段讨论串、锚点上下文\n看完即可离开，无需发帖", "★ 核心闭环 · 允许只看"),
        ("5", "售后", "处理不适与隐私撤回", "内容菜单一级举报入口\n可改公开范围或删除", "超时升级人工队列"),
        ("6", "评价", "判断社区是否值得再来", "真实回复触发站内通知\n不靠运营推送打扰", "初期集中少量作品"),
        ("7", "复购", "持续回访或可选订阅", "继续免费浏览/参与；\n会员不卖「发言权」", "不靠粉丝与私信绑架"),
    ]

    # Track A container
    ay = 188
    parts.append(card(44, ay, 1832, 290, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.6, rx=16, shadow=False))
    pa_svg, _ = pill(64, ay + 14, "路径 A · 个人收藏室（Personal Vault）", TOKENS["indigo"], "#FFFFFF", size=13, px=14, h=28)
    parts.append(pa_svg)
    parts.append(text_el(364, ay + 33, "示例角色：小林（合成）｜仅保存与日后回找即可完成完整个人价值闭环", size=13.5, fill=TOKENS["ink_soft"], weight="500"))
    parts.append(icon_lock(1838, ay + 28, TOKENS["indigo"], 1.05))
    parts.append(text_el(1822, ay + 33, "个人记录默认私密", size=13, fill=TOKENS["indigo"], weight="700", anchor="end"))

    cw = 234
    gap = 24
    start_x = 64
    card_y = ay + 54
    card_h = 216

    for idx, (num, name, goal, detail, note) in enumerate(stages_a):
        cx = start_x + idx * (cw + gap)
        is_core = num == "4"
        st_col = TOKENS["indigo"] if is_core else TOKENS["border_strong"]
        st_w = 2.4 if is_core else 1.4
        parts.append(card(cx, card_y, cw, card_h, fill="#FFFFFF", stroke=st_col, stroke_w=st_w, rx=12, shadow=True))
        hdr_fill = TOKENS["indigo"] if is_core else TOKENS["indigo_bg"]
        hdr_fg = "#FFFFFF" if is_core else TOKENS["indigo"]
        parts.append(f'<rect x="{cx+1}" y="{card_y+1}" width="{cw-2}" height="38" rx="11" fill="{hdr_fill}" />')
        parts.append(f'<rect x="{cx+1}" y="{card_y+26}" width="{cw-2}" height="13" fill="{hdr_fill}" />')
        parts.append(text_el(cx + 14, card_y + 26, f"0{num}  {name}", size=16, fill=hdr_fg, weight="700", font="serif"))
        g_svg, _ = wrapped_text(cx + 14, card_y + 62, goal, cw - 28, size=13.5, line_h=19, fill=TOKENS["ink"], weight="700", max_lines=2)
        parts.append(g_svg)
        d_svg, _ = wrapped_text(cx + 14, card_y + 108, detail, cw - 28, size=12.5, line_h=18.5, fill=TOKENS["ink_soft"], weight="400", max_lines=3)
        parts.append(d_svg)
        parts.append(f'<line x1="{cx+14}" y1="{card_y+174}" x2="{cx+cw-14}" y2="{card_y+174}" stroke="{TOKENS["border"]}" stroke-width="1" />')
        parts.append(text_el(cx + 14, card_y + 198, note, size=12, fill=TOKENS["indigo"] if is_core else TOKENS["ink_muted"], weight="600"))
        if idx < 6:
            ax1 = cx + cw + 3
            ax2 = cx + cw + gap - 4
            ay_mid = card_y + card_h / 2
            parts.append(f'<line x1="{ax1}" y1="{ay_mid}" x2="{ax2}" y2="{ay_mid}" stroke="{TOKENS["indigo"]}" stroke-width="2.4" marker-end="url(#arr-indigo)" />')

    # Middle Optional Cross-Space Band (between Track A and Track B, anchored at Stage 4)
    mid_y = 492
    a4_cx = start_x + 3 * (cw + gap) + cw / 2
    parts.append(card(44, mid_y, 1832, 92, fill=TOKENS["purple_soft"], stroke=TOKENS["purple"], stroke_w=1.4, rx=12, shadow=False, dash="7,5"))

    parts.append(text_el(72, mid_y + 38, "独立闭环保障", size=14.5, fill=TOKENS["ink"], weight="700"))
    n1, _ = wrapped_text(72, mid_y + 60, "路径 A 与路径 B 在「认知/评估/购买」完全独立，\n不强制先收藏再讨论，也不在保存后弹窗催分享。", 540, size=12.5, line_h=18, fill=TOKENS["ink_soft"])
    parts.append(n1)

    arr_left_x = a4_cx - 64
    arr_right_x = a4_cx + 64
    parts.append(f'<path d="M {arr_left_x:.1f} {ay+274:.1f} L {arr_left_x:.1f} {mid_y+106:.1f}" fill="none" stroke="{TOKENS["purple"]}" stroke-width="2.8" stroke-dasharray="6,4" marker-end="url(#arr-purple)" />')
    parts.append(f'<path d="M {arr_right_x:.1f} {mid_y+106:.1f} L {arr_right_x:.1f} {ay+274:.1f}" fill="none" stroke="{TOKENS["purple"]}" stroke-width="2.8" stroke-dasharray="6,4" marker-end="url(#arr-purple)" />')

    p_ab, _ = pill(arr_left_x - 246, mid_y + 20, "A → B 自愿分享（S4）", TOKENS["purple"], "#FFFFFF", size=12, px=11, h=24)
    parts.append(p_ab)
    parts.append(text_el(arr_left_x - 16, mid_y + 64, "默认关闭 · 当次显式选公开范围", size=12.5, fill=TOKENS["purple"], weight="600", anchor="end"))

    p_ba, _ = pill(arr_right_x + 16, mid_y + 20, "B → A 自愿收藏讨论（S5）", TOKENS["purple"], "#FFFFFF", size=12, px=11, h=24)
    parts.append(p_ba)
    parts.append(text_el(arr_right_x + 16, mid_y + 64, "P0 既定设计能力 · 使用意愿待验证（HYPOTHESIS）", size=12.2, fill=TOKENS["purple"], weight="600"))

    parts.append(text_el(1420, mid_y + 38, "无强制跨空间转化漏斗", size=14.5, fill=TOKENS["ink"], weight="700"))
    n2, _ = wrapped_text(1420, mid_y + 60, "只存不聊、只看不发均属有效完成状态；\n付费会员仅为可跳过节点，不阻断基础体验。", 430, size=12.5, line_h=18, fill=TOKENS["ink_soft"])
    parts.append(n2)

    # Track B container
    by = 600
    parts.append(card(44, by, 1832, 290, fill=TOKENS["teal_soft"], stroke=TOKENS["teal"], stroke_w=1.6, rx=16, shadow=False))
    pb_svg, _ = pill(64, by + 14, "路径 B · 内容社区（Content Community）", TOKENS["teal"], "#FFFFFF", size=13, px=14, h=28)
    parts.append(pb_svg)
    parts.append(text_el(388, by + 33, "示例角色：小苏（合成）｜打开链接即读片段讨论，只看不发亦可完成社区体验", size=13.5, fill=TOKENS["ink_soft"], weight="500"))
    parts.append(text_el(1848, by + 33, "E-219：54.6% 读评论 / 19.4% 发评论（可重叠，不推算纯浏览比例）", size=12.5, fill=TOKENS["teal"], weight="700", anchor="end"))

    card_y_b = by + 54
    for idx, (num, name, goal, detail, note) in enumerate(stages_b):
        cx = start_x + idx * (cw + gap)
        is_core = num == "4"
        st_col = TOKENS["teal"] if is_core else TOKENS["border_strong"]
        st_w = 2.4 if is_core else 1.4
        parts.append(card(cx, card_y_b, cw, card_h, fill="#FFFFFF", stroke=st_col, stroke_w=st_w, rx=12, shadow=True))
        hdr_fill = TOKENS["teal"] if is_core else TOKENS["teal_bg"]
        hdr_fg = "#FFFFFF" if is_core else TOKENS["teal"]
        parts.append(f'<rect x="{cx+1}" y="{card_y_b+1}" width="{cw-2}" height="38" rx="11" fill="{hdr_fill}" />')
        parts.append(f'<rect x="{cx+1}" y="{card_y_b+26}" width="{cw-2}" height="13" fill="{hdr_fill}" />')
        parts.append(text_el(cx + 14, card_y_b + 26, f"0{num}  {name}", size=16, fill=hdr_fg, weight="700", font="serif"))
        g_svg, _ = wrapped_text(cx + 14, card_y_b + 62, goal, cw - 28, size=13.5, line_h=19, fill=TOKENS["ink"], weight="700", max_lines=2)
        parts.append(g_svg)
        d_svg, _ = wrapped_text(cx + 14, card_y_b + 108, detail, cw - 28, size=12.5, line_h=18.5, fill=TOKENS["ink_soft"], weight="400", max_lines=3)
        parts.append(d_svg)
        parts.append(f'<line x1="{cx+14}" y1="{card_y_b+174}" x2="{cx+cw-14}" y2="{card_y_b+174}" stroke="{TOKENS["border"]}" stroke-width="1" />')
        parts.append(text_el(cx + 14, card_y_b + 198, note, size=12, fill=TOKENS["teal"] if is_core else TOKENS["ink_muted"], weight="600"))
        if idx < 6:
            ax1 = cx + cw + 3
            ax2 = cx + cw + gap - 4
            by_mid = card_y_b + card_h / 2
            parts.append(f'<line x1="{ax1}" y1="{by_mid}" x2="{ax2}" y2="{by_mid}" stroke="{TOKENS["teal"]}" stroke-width="2.4" marker-end="url(#arr-teal)" />')

    # Bottom Failure / Fallback Safeguards Strip
    fy = 908
    parts.append(card(44, fy, 1832, 110, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=1.4, rx=12, shadow=False))
    parts.append(icon_warning(72, fy + 34, TOKENS["coral"], 1.1))
    parts.append(text_el(90, fy + 40, "三条关键失败路径与降级保护（避免只画理想顺利路径）", size=15, fill=TOKENS["coral"], weight="700"))

    fails = [
        ("1. 锚点拿不到 / 链接失效", "降级为「标题 + 原链接 + 手工定位」，卡片显式标明「待补」或「链接可能失效」，保留本地快照，不假装精确定位。"),
        ("2. 社区冷启动（区分 0 条与 1—2 条）", "0 条讨论显示「暂无公开讨论」并给「看看其他片段 / 写下第一条」；1—2 条正常展示已有内容；均不公开私人收藏数或虚构热度。"),
        ("3. 用户只想存、不想聊", "路径 A 全程不插入社区强弹窗，分享按钮置于次要位置；原讨论被删除后收藏室停止展示原文，仅留用户批注与失效态。"),
    ]
    fw = 576
    for i, (ft, fd) in enumerate(fails):
        fx = 68 + i * (fw + 26)
        parts.append(text_el(fx, fy + 66, ft, size=13.5, fill=TOKENS["ink"], weight="700"))
        fs, _ = wrapped_text(fx, fy + 86, fd, fw, size=12, line_h=16.5, fill=TOKENS["ink_soft"], max_lines=2)
        parts.append(fs)

    parts.append(footer)
    return "\n".join(parts)


def build_journey_matrix(
    badge: str,
    title: str,
    subtitle: str,
    footer_left: str,
    accent: str,
    accent_bg: str,
    accent_soft: str,
    columns: list[dict],
    key_insight_title: str,
    key_insight_body: str,
) -> str:
    w, h = 1920, 1240
    header, footer = page_chrome(
        w,
        h,
        badge=badge,
        title=title,
        subtitle=subtitle,
        footer_left=footer_left,
        badge_bg=accent_bg,
        badge_fg=accent,
    )
    parts = [header]

    left_label_w = 152
    table_x = 44
    table_y = 126
    col_w = 240
    header_h = 56
    row_specs = [
        ("用户目标", "goal", 118, "#FFFFFF"),
        ("关键行为", "behavior", 148, TOKENS["bg"]),
        ("核心触点", "touchpoint", 136, "#FFFFFF"),
        ("主要阻碍", "friction", 140, TOKENS["coral_soft"]),
        ("产品响应\n与兜底", "response", 184, accent_soft),
        ("待验证指标\n(HYPOTHESIS)", "metrics", 138, "#FFFFFF"),
    ]
    total_h = header_h + sum(r[2] for r in row_specs)

    parts.append(card(table_x, table_y, left_label_w + 7 * col_w, total_h, fill="#FFFFFF", stroke=TOKENS["ink"], stroke_w=1.8, rx=14, shadow=True))

    parts.append(f'<rect x="{table_x+1}" y="{table_y+1}" width="{left_label_w}" height="{header_h}" rx="12" fill="{TOKENS["ink"]}" />')
    parts.append(f'<rect x="{table_x+1}" y="{table_y+header_h-14}" width="{left_label_w}" height="15" fill="{TOKENS["ink"]}" />')
    parts.append(f'<rect x="{table_x+left_label_w-14}" y="{table_y+1}" width="15" height="{header_h}" fill="{TOKENS["ink"]}" />')
    parts.append(text_el(table_x + left_label_w / 2, table_y + 34, "旅程维度", size=15, fill="#FFFFFF", weight="700", anchor="middle"))

    for idx, col in enumerate(columns):
        cx = table_x + left_label_w + idx * col_w
        is_core = idx == 3
        bg = accent if is_core else accent_bg
        fg = "#FFFFFF" if is_core else accent
        parts.append(f'<rect x="{cx}" y="{table_y+1}" width="{col_w}" height="{header_h}" fill="{bg}" />')
        parts.append(f'<line x1="{cx}" y1="{table_y}" x2="{cx}" y2="{table_y+total_h}" stroke="{TOKENS["border_strong"]}" stroke-width="1.2" />')
        parts.append(text_el(cx + 16, table_y + 26, f"0{idx+1}  {col['stage']}", size=16.5, fill=fg, weight="700", font="serif"))
        parts.append(text_el(cx + 16, table_y + 46, col["bmc"], size=11.5, fill=fg, weight="600", font="mono", opacity=0.9))

    cur_y = table_y + header_h
    for r_label, r_key, r_h, r_bg in row_specs:
        parts.append(f'<rect x="{table_x+1}" y="{cur_y}" width="{left_label_w}" height="{r_h}" fill="{TOKENS["bg_warm"]}" />')
        parts.append(f'<line x1="{table_x}" y1="{cur_y}" x2="{table_x+left_label_w+7*col_w}" y2="{cur_y}" stroke="{TOKENS["border_strong"]}" stroke-width="1.2" />')

        lbl_lines = r_label.split("\n")
        start_ly = cur_y + r_h / 2 - (len(lbl_lines) - 1) * 10 + 5
        for li, ll in enumerate(lbl_lines):
            parts.append(
                text_el(
                    table_x + left_label_w / 2,
                    start_ly + li * 21,
                    ll,
                    size=14 if li == 0 else 11.5,
                    fill=TOKENS["coral"] if r_key == "friction" else (accent if r_key == "response" else TOKENS["ink"]),
                    weight="700" if li == 0 else "600",
                    anchor="middle",
                    font="mono" if "HYPOTHESIS" in ll else "sans",
                )
            )

        for idx, col in enumerate(columns):
            cx = table_x + left_label_w + idx * col_w
            parts.append(f'<rect x="{cx+1}" y="{cur_y+1}" width="{col_w-2}" height="{r_h-2}" fill="{r_bg}" />')
            txt = col[r_key]
            txt_color = TOKENS["coral"] if r_key == "friction" else (TOKENS["ink"] if r_key != "metrics" else TOKENS["ink_soft"])
            wt = "600" if r_key in ("goal", "metrics") else "400"
            t_svg, _ = wrapped_text(
                cx + 14,
                cur_y + 28,
                txt,
                col_w - 28,
                size=13,
                line_h=20,
                fill=txt_color,
                weight=wt,
                max_lines=max(3, int((r_h - 24) // 20)),
            )
            parts.append(t_svg)
        cur_y += r_h

    parts.append(
        f'<rect x="{table_x}" y="{table_y}" width="{left_label_w + 7 * col_w}" height="{total_h}" '
        f'rx="14" fill="none" stroke="{TOKENS["ink"]}" stroke-width="1.8" />'
    )

    iy = table_y + total_h + 22
    parts.append(card(44, iy, 1832, 108, fill=accent_soft, stroke=accent, stroke_w=1.5, rx=12, shadow=False))
    p_svg, _ = pill(66, iy + 18, key_insight_title, accent, "#FFFFFF", size=12.5, px=12, h=26)
    parts.append(p_svg)
    b_svg, _ = wrapped_text(66, iy + 64, key_insight_body, 1786, size=13.5, line_h=21, fill=TOKENS["ink"], max_lines=2)
    parts.append(b_svg)

    parts.append(footer)
    return "\n".join(parts)


def build_journey_personal() -> str:
    cols = [
        {
            "stage": "认知",
            "bmc": "CH / CR",
            "goal": "意识到「这段内容值得留下来」",
            "behavior": "听播客、读书或读长文时产生想法，希望顺手记一句",
            "touchpoint": "原平台（播客 App、阅读 App、浏览器）系统分享菜单或粘贴链接",
            "friction": "想法一闪而过；切换备忘录或截图容易打断灵感（U05/U07线索）",
            "response": "在系统分享菜单提供 Echo 入口；支持浏览器插件或直接粘贴链接，不离开原播放界面",
            "metrics": "分享入口曝光量、首次点击率（无目标值）",
        },
        {
            "stage": "评估",
            "bmc": "VP / CH",
            "goal": "判断多走这一步值不值得",
            "behavior": "首次尝试分享，观察能否自动带入出处与时间点",
            "touchpoint": "Echo 轻量收藏卡（标题、时间点、原链接、随记框）",
            "friction": "若要求填过多字段、先注册或强选分类，首次尝试即会流失",
            "response": "自动带入可得元数据；随记与标签均设为可选；拿不到时间点显式标「待补」",
            "metrics": "首次保存完成率、中途放弃点（无目标值）",
        },
        {
            "stage": "购买",
            "bmc": "RS / CH",
            "goal": "免费拿到使用资格（会员可跳过）",
            "behavior": "免费获取基础保存能力（可先本地保存后建账号）；会员为可选升级",
            "touchpoint": "首次保存后的账号创建引导、个人会员权益说明页",
            "friction": "保存前强制注册打断流程；免费基础功能已够用、付费意愿未验证",
            "response": "基础收藏、基本检索与导出免费；不阻断保存；会员仅在跨设备同步等功能边界轻提示",
            "metrics": "保存后账号创建率、会员页访问率（M1审阅定稿口径）",
        },
        {
            "stage": "使用（含回找）",
            "bmc": "VP / KA / KR",
            "goal": "存下片段与想法，几天后凭记忆找回",
            "behavior": "保存片段+随记（可直接结束）；数日后搜「民俗」找回并点回原内容；可选分享",
            "touchpoint": "收藏卡、收藏室列表、搜索框、来源外部跳转（不内置播放器）",
            "friction": "出处抓不到；忘了当初写什么；原平台链接失效或跳回顶部（E-340）",
            "response": "无出处也能保存；同时检索标题/正文/随记；跳回失败保留原链接与本地来源快照",
            "metrics": "保存完成率、无出处保存比例、7日内回找率、回找成功率",
        },
        {
            "stage": "售后",
            "bmc": "CR / KA",
            "goal": "妥善处理链接失效、数据导出与删除",
            "behavior": "重新绑定失效链接、一键导出 Markdown/HTML、删除记录或改公开范围",
            "touchpoint": "记录详情页失效状态条、设置页导出与隐私管理",
            "friction": "不知如何导出或担心数据被绑架；链接失效后无从下手；误删联动风险",
            "response": "显式失效提示+重新绑定；基础导出免费一键完成；删除二次确认且不默认联动删社区帖",
            "metrics": "导出使用率、失效处理完成率（无目标值）",
        },
        {
            "stage": "评价",
            "bmc": "CR / VP",
            "goal": "对比截图、备忘录，判断值不值得留用",
            "behavior": "在真实回找后做自我比较，衡量「找回来了」是否省事",
            "touchpoint": "用户内心对比与日常回顾体验（不设强制评分界面）",
            "friction": "一次保存成功不等于长期有用；现有工具够用（U02/U06反例）",
            "response": "不做评分弹窗打扰；通过稳定的检索与回跳体验让价值自然显现",
            "metrics": "第二次保存间隔、30 日留存（无目标值）",
        },
        {
            "stage": "复购",
            "bmc": "RS / CR",
            "goal": "决定长期免费续用，或按需升级会员",
            "behavior": "继续免费使用基础收藏室；高频跨来源用户可选订阅个人会员",
            "touchpoint": "个人会员页（高级跨来源检索、增强跨设备同步、批量导出、更大空间）",
            "friction": "免费功能已满足大多数日常任务，会员权益感知弱、暂无付费证据",
            "response": "会员仅在功能边界处按需呈现，不做使用中强推；不编造定价与转化率",
            "metrics": "会员页访问率、试用转化（待验证，无目标值）",
        },
    ]
    return build_journey_matrix(
        badge="TASK 1 · PATH A MATRIX",
        title="路径 A：个人收藏室七阶段详细旅程矩阵",
        subtitle="示例情景：小林（28岁·产品运营，合成角色）｜EP.18 · 24:15「民俗与庙会」",
        footer_left="依据：M4 customer-journey.md（经 M1 审阅修订）与九模块画布 v1.0｜设计预期路径，非真实用户实测；示例数据不代表真实节目或运营指标",
        accent=TOKENS["indigo"],
        accent_bg=TOKENS["indigo_bg"],
        accent_soft=TOKENS["indigo_soft"],
        columns=cols,
        key_insight_title="路径 A 核心设计判断",
        key_insight_body="1) 评估阶段的操作成本决定去留（INFERENCE，源自 U05/U08 线索）：随记与标签一律可选，出处抓不到即降级为链接+待补。2) 回找属于「使用」核心闭环，不拆进售后；「购买」阶段指标严格采用 M1 审阅口径「保存后账号创建率」，不假设会员付费一定发生。",
    )


def build_journey_community() -> str:
    cols = [
        {
            "stage": "认知",
            "bmc": "CH / CR",
            "goal": "看到别人在聊自己关心的作品或片段",
            "behavior": "在读书会群、创作者主页或朋友转发中看到一条 Echo 讨论链接",
            "touchpoint": "微信、兴趣社群、创作者主页转发的作品/片段链接",
            "friction": "警惕「又是一个要下载注册的新社区」，缺乏进入理由",
            "response": "链接自带作品与片段上下文预览，直接传达讨论焦点，不必先装 App",
            "metrics": "链接打开率（未登录）、来源分布（无目标值）",
        },
        {
            "stage": "评估",
            "bmc": "VP / CH",
            "goal": "快速判断这条讨论有没有信息量",
            "behavior": "在浏览器打开作品页，浏览按时间点排列的片段与回复",
            "touchpoint": "社区作品页（无 App、免登录即可直接阅读）",
            "friction": "页面冷清、讨论太少，或脱离原文看不懂别人在聊哪一段",
            "response": "按作品/章节/时间点组织讨论；0 条显示「暂无公开讨论」，1—2 条正常展示已有内容，不展示私人收藏数",
            "metrics": "首屏跳出率、滚动深度、片段点击率（无目标值）",
        },
        {
            "stage": "购买",
            "bmc": "RS / CH",
            "goal": "零门槛获得浏览与参与资格",
            "behavior": "多数场景直接免费浏览；仅当要回复或收藏讨论时按需登录；会员可选",
            "touchpoint": "作品页底部轻量按需登录提示、可选会员入口",
            "friction": "一进页面就弹全屏注册墙，把只想看讨论的读者挡在门外",
            "response": "浏览不设账号门槛，首屏不做「注册解锁更多」漏斗；基础回复与收藏均不收费",
            "metrics": "注册墙触发率、因注册流失比例（无目标值）",
        },
        {
            "stage": "使用（含可选互动）",
            "bmc": "VP / KA / KR",
            "goal": "看懂不同人的理解；愿意时再补充或带走",
            "behavior": "阅读片段讨论、点看上下文；看完可直接离开，或自愿回复/收藏回收藏室",
            "touchpoint": "作品页、片段讨论串、上下文锚点、收藏讨论按钮",
            "friction": "讨论与原文对不上；怕说错不敢发；发了没人回应",
            "response": "每条讨论绑定片段锚点与上下文；真实回复触发通知；允许只看不发，也允许先收藏不发言",
            "metrics": "片段锚点点击率、浏览到回复转化率（回复÷浏览）、讨论收藏率",
        },
        {
            "stage": "售后",
            "bmc": "CR / KA",
            "goal": "及时处理不适内容与个人隐私撤回",
            "behavior": "举报违规讨论、删除自己发过的内容、修改公开范围或关闭通知",
            "touchpoint": "每条内容的一级菜单（举报/删除）、隐私设置、通知中心",
            "friction": "找不到举报入口；不知如何撤回已发内容；被删帖后残留风险",
            "response": "举报置于一级菜单并通过站内通知反馈；删除后他人收藏室停止展示原文，仅留批注与失效态",
            "metrics": "举报处理时长、撤回操作完成率（不虚构 SLA 承诺）",
        },
        {
            "stage": "评价",
            "bmc": "CR / VP",
            "goal": "判断这个社区值不值得再次回来",
            "behavior": "观察是否有真诚回应、是否持续出现有质量的片段讨论",
            "touchpoint": "真实回复通知、作品页新讨论更新",
            "friction": "社区冷清、缺乏新讨论供给，导致看完一次不再回访",
            "response": "初期集中运营少量作品保障密度；仅在收到真实回复时提醒，不发营销推送",
            "metrics": "7 日回访率、二次打开来源（无目标值）",
        },
        {
            "stage": "复购",
            "bmc": "RS / CR",
            "goal": "形成持续回访习惯，或按需订阅会员",
            "behavior": "持续免费回访阅读与交流；个人管理需求强时可选订阅会员",
            "touchpoint": "作品页、社区规范页、可选个人会员入口",
            "friction": "社区氛围恶化、出现广告或争吵；担心付费破坏社区公平",
            "response": "社区规范与治理机制前置；会员仅提供个人管理增值，不售卖「发言权」或流量加权",
            "metrics": "月度回访率、举报复发率（无目标值）",
        },
    ]
    return build_journey_matrix(
        badge="TASK 1 · PATH B MATRIX",
        title="路径 B：内容社区七阶段详细旅程矩阵",
        subtitle="示例情景：小苏（24岁·研究生，合成角色）｜通过读书会群链接进入 EP.18 作品页",
        footer_left="依据：M4 customer-journey.md（经 M1 审阅修订）与 E-219｜设计预期路径，非真实社区实测；EP.18 / 12 条回复均为情景示例",
        accent=TOKENS["teal"],
        accent_bg=TOKENS["teal_bg"],
        accent_soft=TOKENS["teal_soft"],
        columns=cols,
        key_insight_title="路径 B 核心设计判断与 E-219 口径",
        key_insight_body="1) 多数场景下「购买」是 0 元且无账号的：把阅读当成一等公民，不设注册墙。2) 2024 年调查显示 54.6% 受访者阅读评论、19.4% 发表评论（E-219），两项可能重叠，不推算「80%纯浏览占比」；使用阶段指标采用 M1 定稿口径「浏览到回复转化率（回复人数÷浏览人数）」。",
    )


def build_dual_space_flow() -> str:
    w, h = 1920, 1080
    header, footer = page_chrome(
        w,
        h,
        badge="TASK 2 · DUAL-SPACE FLOW",
        title="Echo 双空间核心交互流向图",
        subtitle="两条独立闭环（保存即止 / 读完即走）+ 两条跨空间自愿连接（虚线）+ 治理按需触发",
        footer_left="设计基线示意：个人记录默认私密、公开需显式选择、不托管完整音频、不设关注流与私信｜依据：画布 v1.0 与 M4 场景设计",
        badge_bg=TOKENS["purple_bg"],
        badge_fg=TOKENS["purple"],
    )
    parts = [header]

    # Top Legend Bar
    ly = 122
    parts.append(card(44, ly, 1832, 44, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(f'<line x1="68" y1="{ly+22}" x2="108" y2="{ly+22}" stroke="{TOKENS["indigo"]}" stroke-width="3" marker-end="url(#arr-indigo)" />')
    parts.append(text_el(118, ly + 27, "流向 A（实线）：个人收藏室主流程", size=13, fill=TOKENS["ink"], weight="600"))

    parts.append(f'<line x1="390" y1="{ly+22}" x2="430" y2="{ly+22}" stroke="{TOKENS["teal"]}" stroke-width="3" marker-end="url(#arr-teal)" />')
    parts.append(text_el(440, ly + 27, "流向 B（实线）：内容社区主流程", size=13, fill=TOKENS["ink"], weight="600"))

    parts.append(f'<line x1="704" y1="{ly+22}" x2="744" y2="{ly+22}" stroke="{TOKENS["purple"]}" stroke-width="2.6" stroke-dasharray="6,4" marker-end="url(#arr-purple)" />')
    parts.append(text_el(754, ly + 27, "流向 C / D（紫虚线）：跨空间自愿连接", size=13, fill=TOKENS["purple"], weight="600"))

    parts.append(f'<line x1="1064" y1="{ly+22}" x2="1104" y2="{ly+22}" stroke="{TOKENS["coral"]}" stroke-width="2.4" stroke-dasharray="5,4" marker-end="url(#arr-coral)" />')
    parts.append(text_el(1114, ly + 27, "按需触发分支（治理/举报/撤回，非必经）", size=13, fill=TOKENS["coral"], weight="600"))

    parts.append(f'<rect x="1428" y="{ly+13}" width="18" height="18" rx="9" fill="{TOKENS["gold_bg"]}" stroke="{TOKENS["gold"]}" stroke-width="1.6" />')
    parts.append(text_el(1454, ly + 27, "独立退出点：无需跨越另一空间即可结束任务", size=13, fill=TOKENS["gold"], weight="600"))

    # Left External Source Box
    src_x, src_y, src_w, src_h = 44, 232, 224, 594
    parts.append(card(src_x, src_y, src_w, src_h, fill=TOKENS["bg_warm"], stroke=TOKENS["ink"], stroke_w=1.8, rx=16, shadow=True))
    ps_svg, _ = pill(src_x + 18, src_y + 20, "EXTERNAL SOURCE", TOKENS["ink"], "#FFFFFF", size=11, px=10, h=22, font="mono")
    parts.append(ps_svg)
    parts.append(text_el(src_x + 18, src_y + 72, "外部深度内容源", size=20, fill=TOKENS["ink"], weight="700", font="serif"))
    s_txt, _ = wrapped_text(src_x + 18, src_y + 104, "完整音频、电子书与长文始终留在原平台，Echo 仅存片段引用、出处定位与用户思考。", src_w - 36, size=13, line_h=20, fill=TOKENS["ink_soft"])
    parts.append(s_txt)

    sources = [
        ("播客 App", "单集 + 时间点（如 EP.18 · 24:15）"),
        ("阅读器 / 电子书", "书名 + 章节 / 摘录"),
        ("公众号 / 网页长文", "标题 + 原链接"),
        ("社群 / 朋友转发", "Echo 作品或讨论直达链接"),
    ]
    for i, (st, sd) in enumerate(sources):
        sy = src_y + 208 + i * 78
        parts.append(card(src_x + 16, sy, src_w - 32, 64, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
        parts.append(text_el(src_x + 28, sy + 25, st, size=13.5, fill=TOKENS["ink"], weight="700"))
        parts.append(text_el(src_x + 28, sy + 47, sd, size=11.5, fill=TOKENS["ink_muted"]))

    parts.append(text_el(src_x + 18, src_y + 556, "边界：不自建播放器", size=12.5, fill=TOKENS["coral"], weight="700"))
    parts.append(text_el(src_x + 18, src_y + 576, "不托管完整音频或全文", size=12.5, fill=TOKENS["coral"], weight="700"))

    # Upper Swimlane: Space A (Personal Vault)
    la_x, la_y, la_w, la_h = 318, 184, 1558, 266
    parts.append(card(la_x, la_y, la_w, la_h, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.8, rx=16, shadow=False))
    pa, _ = pill(la_x + 20, la_y + 14, "流向 A · 个人收藏室（独立空间 · 默认私密）", TOKENS["indigo"], "#FFFFFF", size=13, px=14, h=26)
    parts.append(pa)
    parts.append(icon_lock(la_x + la_w - 30, la_y + 27, TOKENS["indigo"], 1.0))
    parts.append(text_el(la_x + la_w - 46, la_y + 32, "基础收藏/检索/导出免费", size=13, fill=TOKENS["indigo"], weight="700", anchor="end"))

    # Direct Exit bypass arc from A2 -> Independent Exit A (top corridor)
    # A2 top center = 748, Exit A top center = 1712
    parts.append(
        f'<path d="M 748 {la_y+82} L 748 {la_y+56} L 1712 {la_y+56} L 1712 {la_y+78}" '
        f'fill="none" stroke="{TOKENS["gold"]}" stroke-width="2.4" marker-end="url(#arr-gold)" />'
    )
    p_bypass, _ = pill(1056, la_y + 44, "保存后即可直接结束本次任务（无需立即检索或公开）", TOKENS["gold_bg"], TOKENS["gold"], size=11.8, px=12, h=24, stroke=TOKENS["gold"])
    parts.append(p_bypass)

    # Space A nodes
    na_y = la_y + 84
    na_h = 148
    nodes_a = [
        (344, na_y, 224, na_h, "A1 捕捉入口", "系统分享 / 粘贴链接\n或手工记录", "无时间点时降级「待补」\n无账号可先本地存", TOKENS["indigo"]),
        (618, na_y, 260, na_h, "A2 个人收藏室", "片段 + 出处 + 一句随记\n默认「仅自己可见」", "保存成功不弹分享提示\n不强制标签与分类", TOKENS["indigo"]),
        (968, na_y, 252, na_h, "A3 检索与回顾", "日后凭关键词（如「民俗」）\n同时匹配正文/标题/作品", "按保存时间排序\n无结果给时间/来源浏览", TOKENS["indigo"]),
        (1268, na_y, 256, na_h, "A4 返回原内容", "点击锚点跳回原平台\n（如播客 App 24:15）", "跳回失败降级原链接\n+ 本地来源快照/重绑", TOKENS["indigo"]),
        (1572, na_y, 280, na_h, "独立退出点 A", "保存即止，或日后回找完成\n全程无需公开或进社区", "✓ 个人价值独立闭环", TOKENS["gold"]),
    ]

    for idx, (nx, ny, nw, nh, nt, nb, nf, col) in enumerate(nodes_a):
        is_exit = idx == 4
        bg = TOKENS["gold_bg"] if is_exit else "#FFFFFF"
        parts.append(card(nx, ny, nw, nh, fill=bg, stroke=col, stroke_w=2.0 if idx in (1, 4) else 1.5, rx=12, shadow=True))
        parts.append(text_el(nx + 14, ny + 28, nt, size=15.5, fill=col, weight="700", font="serif"))
        b_s, _ = wrapped_text(nx + 14, ny + 54, nb, nw - 28, size=12.8, line_h=19, fill=TOKENS["ink"], weight="600")
        parts.append(b_s)
        parts.append(f'<line x1="{nx+14}" y1="{ny+100}" x2="{nx+nw-14}" y2="{ny+100}" stroke="{TOKENS["border"]}" stroke-width="1" />')
        f_s, _ = wrapped_text(nx + 14, ny + 118, nf, nw - 28, size=11.6, line_h=16, fill=TOKENS["ink_soft"])
        parts.append(f_s)
        if idx < 4:
            nx_next = nodes_a[idx + 1][0]
            ym = ny + nh / 2
            if idx == 1:
                # A2 -> A3: deferred / independent future revisit
                parts.append(f'<line x1="{nx+nw+3}" y1="{ym}" x2="{nx_next-5}" y2="{ym}" stroke="{TOKENS["indigo"]}" stroke-width="2.4" stroke-dasharray="6,4" marker-end="url(#arr-indigo)" />')
                parts.append(text_el((nx + nw + nx_next) / 2, ym - 12, "日后独立", size=11.5, fill=TOKENS["indigo"], weight="700", anchor="middle"))
                parts.append(text_el((nx + nw + nx_next) / 2, ym + 20, "按需发生", size=11.5, fill=TOKENS["indigo"], weight="700", anchor="middle"))
            else:
                parts.append(f'<line x1="{nx+nw+3}" y1="{ym}" x2="{nx_next-5}" y2="{ym}" stroke="{TOKENS["indigo"]}" stroke-width="2.6" marker-end="url(#arr-indigo)" />')

    # Entry arrow from External Source to A1
    parts.append(f'<path d="M {src_x+src_w} 342 L 340 342" fill="none" stroke="{TOKENS["indigo"]}" stroke-width="2.8" marker-end="url(#arr-indigo)" />')

    # Lower Swimlane: Space B (Content Community)
    lb_x, lb_y, lb_w, lb_h = 318, 632, 1558, 256
    parts.append(card(lb_x, lb_y, lb_w, lb_h, fill=TOKENS["teal_soft"], stroke=TOKENS["teal"], stroke_w=1.8, rx=16, shadow=False))
    pb, _ = pill(lb_x + 20, lb_y + 14, "流向 B · 内容社区（独立空间 · 免登录可读）", TOKENS["teal"], "#FFFFFF", size=13, px=14, h=26)
    parts.append(pb)
    parts.append(text_el(lb_x + lb_w - 22, lb_y + 32, "浏览免费无注册墙 · 回复/收藏时按需登录 · 治理为按需分支", size=13, fill=TOKENS["teal"], weight="700", anchor="end"))

    nb_y = lb_y + 68
    nb_h = 158
    # Main flow: B1 -> B2 -> B3 -> Independent Exit B (direct!). Governance is an optional dashed branch from B3!
    nodes_b_main = [
        (344, nb_y, 224, nb_h, "B1 直达入口", "作品链接 / 片段讨论链接\n（来自群聊、主播、朋友）", "不强制安装 App\n不强制先收藏再看", TOKENS["teal"]),
        (618, nb_y, 260, nb_h, "B2 社区作品页", "按章节/时间点排列片段\n展示讨论条数与最后回复", "0 条示「暂无公开讨论」\n1—2 条正常展示已有内容", TOKENS["teal"]),
        (928, nb_y, 266, nb_h, "B3 片段讨论串", "围绕具体片段阅读观点\n每条带锚点与回看上下文", "可按需登录回复或\n直接发起作品讨论", TOKENS["teal"]),
        (1248, nb_y, 268, nb_h, "独立退出点 B", "阅读后直接离开或再次回访\n只看不发即完成社区体验", "✓ 社区价值独立闭环", TOKENS["gold"]),
    ]

    for idx, (nx, ny, nw, nh, nt, nb, nf, col) in enumerate(nodes_b_main):
        is_exit = idx == 3
        bg = TOKENS["gold_bg"] if is_exit else "#FFFFFF"
        parts.append(card(nx, ny, nw, nh, fill=bg, stroke=col, stroke_w=2.0 if idx in (2, 3) else 1.5, rx=12, shadow=True))
        parts.append(text_el(nx + 14, ny + 28, nt, size=15.5, fill=col, weight="700", font="serif"))
        b_s, _ = wrapped_text(nx + 14, ny + 56, nb, nw - 28, size=12.8, line_h=19.5, fill=TOKENS["ink"], weight="600")
        parts.append(b_s)
        parts.append(f'<line x1="{nx+14}" y1="{ny+106}" x2="{nx+nw-14}" y2="{ny+106}" stroke="{TOKENS["border"]}" stroke-width="1" />')
        f_s, _ = wrapped_text(nx + 14, ny + 124, nf, nw - 28, size=11.6, line_h=16.5, fill=TOKENS["ink_soft"])
        parts.append(f_s)
        if idx < 3:
            nx_next = nodes_b_main[idx + 1][0]
            ym = ny + nh / 2
            parts.append(f'<line x1="{nx+nw+3}" y1="{ym}" x2="{nx_next-5}" y2="{ym}" stroke="{TOKENS["teal"]}" stroke-width="2.6" marker-end="url(#arr-teal)" />')

    # Label direct reading exit on B3 -> Exit B
    parts.append(text_el(1221, nb_y + nb_h / 2 - 14, "读完即走", size=11.2, fill=TOKENS["gold"], weight="700", anchor="middle"))

    # Optional Governance Branch card (B-opt, NOT between B3 and Exit B)
    gx, gy_b, gw_b, gh_b = 1572, nb_y, 280, nb_h
    parts.append(card(gx, gy_b, gw_b, gh_b, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=1.6, rx=12, shadow=False, dash="6,4"))
    pg_opt, _ = pill(gx + 14, gy_b + 12, "按需分支 · 非必经", TOKENS["coral"], "#FFFFFF", size=11, px=9, h=20)
    parts.append(pg_opt)
    parts.append(text_el(gx + 14, gy_b + 54, "举报 / 治理与撤回", size=15, fill=TOKENS["coral"], weight="700", font="serif"))
    g_body, _ = wrapped_text(gx + 14, gy_b + 78, "仅在遇到不适内容或需撤回/改公开范围时触发（一级举报、删帖、关通知）", gw_b - 28, size=12, line_h=17.5, fill=TOKENS["ink_soft"])
    parts.append(g_body)
    parts.append(text_el(gx + 14, gy_b + 144, "不阻断正常阅读与直接离开", size=11.5, fill=TOKENS["coral"], weight="700"))

    # Dashed coral branch arrow from B3 bottom -> under Exit B -> Governance card bottom
    parts.append(
        f'<path d="M 1061 {nb_y+nb_h+2} L 1061 {lb_y+lb_h-10} L 1712 {lb_y+lb_h-10} L 1712 {nb_y+nb_h+5}" '
        f'fill="none" stroke="{TOKENS["coral"]}" stroke-width="2.2" stroke-dasharray="5,4" marker-end="url(#arr-coral)" />'
    )
    parts.append(text_el(1386, lb_y + lb_h - 16, "仅遇到不适内容或需撤回时按需触发 →", size=11.5, fill=TOKENS["coral"], weight="700", anchor="middle"))

    # Entry arrow from External Source to B1
    parts.append(f'<path d="M {src_x+src_w} 779 L 340 779" fill="none" stroke="{TOKENS["teal"]}" stroke-width="2.8" marker-end="url(#arr-teal)" />')

    # Middle Bidirectional Dashed Connections (Flow C: A->B, Flow D: B->A)
    mid_y = 472
    # Flow C box (left-center, A2 -> B2/B3)
    fc_x, fc_y, fc_w, fc_h = 540, mid_y, 504, 138
    parts.append(card(fc_x, fc_y, fc_w, fc_h, fill=TOKENS["purple_soft"], stroke=TOKENS["purple"], stroke_w=1.8, rx=14, shadow=False, dash="7,5"))
    pc_svg, _ = pill(fc_x + 16, fc_y + 14, "流向 C · 自愿分享（A → B · 对应 S4）", TOKENS["purple"], "#FFFFFF", size=12, px=11, h=24)
    parts.append(pc_svg)
    c_body, _ = wrapped_text(
        fc_x + 16,
        fc_y + 56,
        "个人收藏室 → 主动点击「带到社区」→ 选择挂载作品/片段 → 发布预览 + 公开范围显式确认（默认不预选，仅链接可见 / 所有可浏览者）→ 社区讨论",
        fc_w - 32,
        size=12.8,
        line_h=19.5,
        fill=TOKENS["ink"],
    )
    parts.append(c_body)
    parts.append(text_el(fc_x + 16, fc_y + 124, "约束：取消即回到私密，不默认公开", size=12, fill=TOKENS["coral"], weight="700"))

    parts.append(f'<line x1="748" y1="418" x2="748" y2="{fc_y-4}" stroke="{TOKENS["purple"]}" stroke-width="2.8" stroke-dasharray="6,4" marker-end="url(#arr-purple)" />')
    parts.append(f'<line x1="748" y1="{fc_y+fc_h+2}" x2="748" y2="696" stroke="{TOKENS["purple"]}" stroke-width="2.8" stroke-dasharray="6,4" marker-end="url(#arr-purple)" />')

    # Flow D box (right-center, B3 -> A3)
    fd_x, fd_y, fd_w, fd_h = 1096, mid_y, 520, 138
    parts.append(card(fd_x, fd_y, fd_w, fd_h, fill=TOKENS["purple_soft"], stroke=TOKENS["purple"], stroke_w=1.8, rx=14, shadow=False, dash="7,5"))
    pd_svg, _ = pill(fd_x + 16, fd_y + 14, "流向 D · 自愿收藏讨论（B → A · 对应 S5）", TOKENS["purple"], "#FFFFFF", size=12, px=11, h=24)
    parts.append(pd_svg)
    d_body, _ = wrapped_text(
        fd_x + 16,
        fd_y + 56,
        "社区片段讨论 → 主动点击「收藏讨论」→ 按需登录 → 保存作者、作品/片段与原链接 + 可选批注 → 存入收藏室（类型标为「讨论」与片段区分）",
        fd_w - 32,
        size=12.8,
        line_h=19.5,
        fill=TOKENS["ink"],
    )
    parts.append(d_body)
    parts.append(text_el(fd_x + 16, fd_y + 124, "约束：原讨论删除/隐藏后停止展示原文，仅留用户批注与失效态", size=12, fill=TOKENS["coral"], weight="700"))

    parts.append(f'<line x1="1126" y1="696" x2="1126" y2="{fd_y+fd_h+5}" stroke="{TOKENS["purple"]}" stroke-width="2.8" stroke-dasharray="6,4" marker-end="url(#arr-purple)" />')
    parts.append(f'<line x1="1126" y1="{fd_y-2}" x2="1126" y2="420" stroke="{TOKENS["purple"]}" stroke-width="2.8" stroke-dasharray="6,4" marker-end="url(#arr-purple)" />')

    # Bottom Guardrails Strip
    gy = 908
    parts.append(card(44, gy, 1832, 108, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.5, rx=12, shadow=False))
    parts.append(text_el(68, gy + 34, "双空间架构四条硬边界（贯穿 S1–S6 全流程）", size=15, fill=TOKENS["ink"], weight="700"))
    guards = [
        ("01 两个入口互不前置", "保存无需公开，浏览无需先保存；保存后可直接结束，读完可直接离开。"),
        ("02 默认私密与显式公开", "个人记录默认「仅自己」；每次分享须当次选择范围，不默认预选公开。"),
        ("03 锚点可缺与不托管全文", "拿不到精确位置时降级为链接+手工定位；不自建播放器，不搬运完整音频。"),
        ("04 拒绝泛娱乐与强绑定", "不做关注流、粉丝数、私信、推荐信息流；基础导出免费，不绑架用户数据。"),
    ]
    gw = 426
    for i, (gt, gd) in enumerate(guards):
        gx = 68 + i * (gw + 24)
        parts.append(text_el(gx, gy + 62, gt, size=13, fill=TOKENS["indigo"] if i % 2 == 0 else TOKENS["teal"], weight="700"))
        gs, _ = wrapped_text(gx, gy + 82, gd, gw, size=11.8, line_h=16.5, fill=TOKENS["ink_soft"], max_lines=2)
        parts.append(gs)

    parts.append(footer)
    return "\n".join(parts)


def main() -> None:
    save_svg_and_png("customer-journey-overview", build_journey_overview(), 1920)
    save_svg_and_png("customer-journey-personal", build_journey_personal(), 1920)
    save_svg_and_png("customer-journey-community", build_journey_community(), 1920)
    save_svg_and_png("dual-space-flow", build_dual_space_flow(), 1920)


if __name__ == "__main__":
    main()
