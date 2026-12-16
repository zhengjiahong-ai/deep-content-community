#!/usr/bin/env python3
"""Generate the 6 key interaction scenario SVGs (S1-S6) + HD PNG previews."""

from pathlib import Path
import cairosvg

from svg_kit import (
    TOKENS,
    card,
    icon_bookmark,
    icon_lock,
    icon_search,
    icon_share,
    icon_warning,
    page_chrome,
    phone_frame,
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


def right_spec_box(x: float, y: float, w: float, h: float, title: str, accent: str, accent_bg: str) -> str:
    s = card(x, y, w, h, fill="#FFFFFF", stroke=accent, stroke_w=1.6, rx=14, shadow=True)
    p, _ = pill(x + 16, y + 16, title, accent_bg, accent, size=12.5, px=12, h=26)
    return s + "\n" + p


def build_s01() -> str:
    w, h = 1920, 1080
    header, footer = page_chrome(
        w,
        h,
        badge="S1 · PATH A ENTRY",
        title="S1 关键交互场景：保存一个播客片段（路径 A 入口）",
        subtitle="设计目标：3 步内在内容现场完成保存（HYPOTHESIS，非实测）｜默认私密，不弹分享",
        footer_left="设计方案示意（非已上线产品）｜示例：小林（合成）、EP.18、24:15、「民俗其实是被需要才留下来的」均为情景示例",
        badge_bg=TOKENS["indigo_bg"],
        badge_fg=TOKENS["indigo"],
    )
    parts = [header]

    pw, ph = 390, 816
    py = 148
    p1x, p2x, p3x = 44, 484, 924
    rx = 1368
    rw = 508

    # Phone 1: External Podcast App + System Share Sheet
    parts.append(phone_frame(p1x, py, pw, ph, "STEP 1", "原播客现场点分享", TOKENS["indigo"], TOKENS["indigo_bg"], app_bar="外部播客 App（完整音频留在原平台）"))
    y0 = py + 96
    # Podcast artwork + title
    parts.append(card(p1x + 22, y0, pw - 44, 210, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=12, shadow=False))
    parts.append(card(p1x + 38, y0 + 18, 72, 72, fill=TOKENS["gold_bg"], stroke=TOKENS["gold"], stroke_w=1.4, rx=10, shadow=False))
    parts.append(text_el(p1x + 74, y0 + 50, "EP.18", size=15, fill=TOKENS["gold"], weight="700", font="mono", anchor="middle"))
    parts.append(text_el(p1x + 74, y0 + 70, "示例", size=11, fill=TOKENS["ink_muted"], anchor="middle"))
    parts.append(text_el(p1x + 126, y0 + 40, "日常民俗与当代生活 [示例]", size=15, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p1x + 126, y0 + 64, "某文化播客 · 单集 52:10", size=12.5, fill=TOKENS["ink_muted"]))
    parts.append(text_el(p1x + 126, y0 + 86, "当前位置：24:15", size=12.5, fill=TOKENS["indigo"], weight="700", font="mono"))
    # Subtitle quote box
    parts.append(card(p1x + 38, y0 + 106, pw - 76, 54, fill="#FFFFFF", stroke=TOKENS["border"], stroke_w=1, rx=8, shadow=False))
    q1, _ = wrapped_text(p1x + 50, y0 + 128, "“民俗其实是被需要才留下来的” [示例台词]", pw - 100, size=12.5, line_h=17, fill=TOKENS["ink_soft"])
    parts.append(q1)
    # Progress bar
    parts.append(f'<rect x="{p1x+38}" y="{y0+176}" width="{pw-76}" height="6" rx="3" fill="{TOKENS["border_strong"]}" />')
    parts.append(f'<rect x="{p1x+38}" y="{y0+176}" width="142" height="6" rx="3" fill="{TOKENS["indigo"]}" />')
    parts.append(f'<circle cx="{p1x+180}" cy="{y0+179}" r="6" fill="{TOKENS["indigo"]}" />')
    parts.append(text_el(p1x + 38, y0 + 198, "24:15", size=11, fill=TOKENS["ink_muted"], font="mono"))
    parts.append(text_el(p1x + pw - 38, y0 + 198, "52:10", size=11, fill=TOKENS["ink_muted"], anchor="end", font="mono"))

    # System share sheet overlay
    sy = y0 + 236
    parts.append(card(p1x + 16, sy, pw - 32, 444, fill="#FFFFFF", stroke=TOKENS["ink"], stroke_w=1.6, rx=18, shadow=True))
    parts.append(f'<rect x="{p1x+pw/2-22}" y="{sy+12}" width="44" height="4" rx="2" fill="{TOKENS["border_strong"]}" />')
    parts.append(text_el(p1x + 34, sy + 44, "系统分享菜单", size=15, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p1x + 34, sy + 66, "不离开播客播放界面，直接选择 Echo", size=12.5, fill=TOKENS["ink_muted"]))
    # App icons row
    apps = [("微信", TOKENS["bg_warm"], TOKENS["ink_soft"], False), ("Echo", TOKENS["indigo_bg"], TOKENS["indigo"], True), ("备忘录", TOKENS["bg_warm"], TOKENS["ink_soft"], False), ("复制链接", TOKENS["bg_warm"], TOKENS["ink_soft"], False)]
    for i, (aname, abg, afg, active) in enumerate(apps):
        ax = p1x + 34 + i * 82
        ay_i = sy + 92
        parts.append(card(ax, ay_i, 66, 66, fill=abg, stroke=TOKENS["indigo"] if active else TOKENS["border_strong"], stroke_w=2.4 if active else 1.2, rx=16, shadow=False))
        parts.append(text_el(ax + 33, ay_i + 39, aname if aname == "Echo" else (aname[:2] if len(aname) > 3 else aname), size=14 if active else 13, fill=afg, weight="700" if active else "500", anchor="middle"))
        parts.append(text_el(ax + 33, ay_i + 86, aname, size=12, fill=TOKENS["indigo"] if active else TOKENS["ink_soft"], weight="700" if active else "400", anchor="middle"))
    # Highlight callout inside share sheet
    parts.append(card(p1x + 34, sy + 206, pw - 68, 108, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.3, rx=10, shadow=False))
    parts.append(text_el(p1x + 48, sy + 232, "为什么走系统分享入口？", size=13, fill=TOKENS["indigo"], weight="700"))
    h1, _ = wrapped_text(p1x + 48, sy + 254, "U05 反映「切去备忘录灵感就断了」，U07 反映「截图省事但丢出处」。系统分享尝试在内容现场带入单集与时间点参数。", pw - 96, size=12, line_h=17.5, fill=TOKENS["ink_soft"])
    parts.append(h1)

    parts.append(card(p1x + 34, sy + 334, pw - 68, 86, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1, rx=10, shadow=False))
    parts.append(text_el(p1x + 48, sy + 358, "前置说明（CH 渠道通路）", size=12.5, fill=TOKENS["ink"], weight="700"))
    h2, _ = wrapped_text(p1x + 48, sy + 378, "支持已装 App 分享、浏览器插件或直接粘贴链接；无账号时允许先本地保存，不阻断。", pw - 96, size=11.8, line_h=16.5, fill=TOKENS["ink_soft"])
    parts.append(h2)

    # Arrow 1 -> 2
    parts.append(f'<line x1="{p1x+pw+6}" y1="{py+420}" x2="{p2x-8}" y2="{py+420}" stroke="{TOKENS["indigo"]}" stroke-width="2.8" marker-end="url(#arr-indigo)" />')

    # Phone 2: Echo Lightweight Capture Card (Step 2-3)
    parts.append(phone_frame(p2x, py, pw, ph, "STEP 2–3", "弹出收藏卡 · 写一句即存", TOKENS["indigo"], TOKENS["indigo_bg"], app_bar="Echo · 轻量收藏卡"))
    y0 = py + 96
    # Auto-filled source card
    parts.append(card(p2x + 22, y0, pw - 44, 152, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.4, rx=12, shadow=False))
    p_auto, _ = pill(p2x + 36, y0 + 14, "已自动带入出处与链接", TOKENS["indigo"], "#FFFFFF", size=11.5, px=10, h=22)
    parts.append(p_auto)
    parts.append(text_el(p2x + 36, y0 + 58, "EP.18 日常民俗与当代生活 [示例]", size=14.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p2x + 36, y0 + 82, "时间点：24:15   |   原链接已关联", size=12.5, fill=TOKENS["indigo"], weight="600", font="mono"))
    # Secondary small buttons
    p_t1, w1 = pill(p2x + 36, y0 + 104, "补时间点", "#FFFFFF", TOKENS["ink_soft"], size=11.5, px=10, h=26, stroke=TOKENS["border_strong"])
    p_t2, _ = pill(p2x + 46 + w1, y0 + 104, "换封面", "#FFFFFF", TOKENS["ink_soft"], size=11.5, px=10, h=26, stroke=TOKENS["border_strong"])
    parts.append(p_t1)
    parts.append(p_t2)
    parts.append(text_el(p2x + pw - 34, y0 + 122, "次要操作不展开成表单", size=11, fill=TOKENS["ink_muted"], anchor="end"))

    # Note input box
    ny = y0 + 174
    parts.append(text_el(p2x + 24, ny, "写点什么（可选，光标默认停留此处）", size=12.5, fill=TOKENS["ink_soft"], weight="600"))
    parts.append(card(p2x + 22, ny + 12, pw - 44, 148, fill="#FFFFFF", stroke=TOKENS["indigo"], stroke_w=1.8, rx=12, shadow=False))
    n_txt, _ = wrapped_text(p2x + 38, ny + 42, "庙会不是传统，是有人还需要它。", pw - 76, size=15, line_h=22, fill=TOKENS["ink"], weight="500")
    parts.append(n_txt)
    parts.append(f'<line x1="{p2x+278}" y1="{ny+26}" x2="{p2x+278}" y2="{ny+46}" stroke="{TOKENS["indigo"]}" stroke-width="2" />')
    parts.append(text_el(p2x + 38, ny + 138, "可直接跳过随记；不强制选分类、不强制打标签", size=11.5, fill=TOKENS["ink_muted"]))

    # Privacy indicator
    pry = ny + 182
    parts.append(card(p2x + 22, pry, pw - 44, 62, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(icon_lock(p2x + 46, pry + 31, TOKENS["indigo"], 1.05))
    parts.append(text_el(p2x + 68, pry + 28, "可见范围：仅自己可见（默认私密）", size=13, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p2x + 68, pry + 48, "保存默认私密，不默认勾选「同步到社区」", size=11.5, fill=TOKENS["ink_muted"]))

    # Primary CTA button
    btny = pry + 86
    parts.append(card(p2x + 22, btny, pw - 44, 52, fill=TOKENS["indigo"], stroke=TOKENS["indigo"], stroke_w=1.5, rx=12, shadow=True))
    parts.append(text_el(p2x + pw / 2, btny + 32, "保存到个人收藏室", size=16, fill="#FFFFFF", weight="700", anchor="middle"))

    # Keyboard placeholder subtle box
    parts.append(card(p2x + 22, btny + 72, pw - 44, 108, fill=TOKENS["bg_warm"], stroke=TOKENS["border"], stroke_w=1, rx=10, shadow=False))
    parts.append(text_el(p2x + pw / 2, btny + 114, "系统输入法区域（地铁通勤单手可点）", size=12.5, fill=TOKENS["ink_muted"], anchor="middle"))
    parts.append(text_el(p2x + pw / 2, btny + 138, "目标：在地铁进站前 3 步内完成（HYPOTHESIS）", size=11.5, fill=TOKENS["indigo"], weight="600", anchor="middle"))

    # Arrow 2 -> 3
    parts.append(f'<line x1="{p2x+pw+6}" y1="{py+420}" x2="{p3x-8}" y2="{py+420}" stroke="{TOKENS["indigo"]}" stroke-width="2.8" marker-end="url(#arr-indigo)" />')

    # Phone 3: Saved Confirmation (No Share Nagging)
    parts.append(phone_frame(p3x, py, pw, ph, "DONE", "轻提示完成 · 不弹分享", TOKENS["indigo"], TOKENS["indigo_bg"], app_bar="Echo · 个人收藏室"))
    y0 = py + 96
    # Light toast
    parts.append(card(p3x + 22, y0, pw - 44, 58, fill=TOKENS["teal_soft"], stroke=TOKENS["teal"], stroke_w=1.5, rx=12, shadow=False))
    parts.append(text_el(p3x + 40, y0 + 26, "✓ 已保存至个人收藏室（仅自己可见）", size=13.5, fill=TOKENS["teal"], weight="700"))
    parts.append(text_el(p3x + 40, y0 + 46, "可返回播客继续收听", size=11.5, fill=TOKENS["ink_soft"]))

    # Saved item preview in vault
    cy = y0 + 82
    parts.append(card(p3x + 22, cy, pw - 44, 214, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.4, rx=12, shadow=True))
    p_tag, _ = pill(p3x + 36, cy + 16, "片段 · 仅自己", TOKENS["indigo_bg"], TOKENS["indigo"], size=11.5, px=10, h=22)
    parts.append(p_tag)
    parts.append(text_el(p3x + pw - 36, cy + 32, "刚刚 · 24:15", size=11.5, fill=TOKENS["ink_muted"], anchor="end", font="mono"))
    parts.append(text_el(p3x + 36, cy + 64, "庙会不是传统，是有人还需要它。", size=15, fill=TOKENS["ink"], weight="700"))
    parts.append(card(p3x + 36, cy + 84, pw - 72, 66, fill=TOKENS["bg_warm"], stroke=TOKENS["border"], stroke_w=1, rx=8, shadow=False))
    parts.append(text_el(p3x + 48, cy + 108, "出处：EP.18 日常民俗与当代生活 [示例]", size=12.5, fill=TOKENS["ink_soft"], weight="600"))
    parts.append(text_el(p3x + 48, cy + 132, "原链接已存 · 锚点 24:15", size=11.8, fill=TOKENS["indigo"], font="mono"))
    parts.append(text_el(p3x + 36, cy + 184, "仅保存即完成个人价值闭环", size=12, fill=TOKENS["ink_muted"]))

    # Anti-pattern box: What we do NOT show
    ay_no = cy + 238
    parts.append(card(p3x + 22, ay_no, pw - 44, 152, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=1.4, rx=12, shadow=False, dash="6,4"))
    parts.append(text_el(p3x + 38, ay_no + 28, "× 严禁出现的打扰弹窗", size=13.5, fill=TOKENS["coral"], weight="700"))
    no_txt, _ = wrapped_text(
        p3x + 38,
        ay_no + 52,
        "• 不弹「要不要顺便分享到社区？」\n• 不弹「先注册账号才能保存」\n• 不要求先选文件夹或打满标签\n分享入口靠后收纳于详情页（S4）",
        pw - 76,
        size=12.5,
        line_h=21,
        fill=TOKENS["ink_soft"],
    )
    parts.append(no_txt)

    # Local save first note
    ly_no = ay_no + 174
    parts.append(card(p3x + 22, ly_no, pw - 44, 108, fill=TOKENS["gold_bg"], stroke=TOKENS["gold"], stroke_w=1.3, rx=12, shadow=False))
    parts.append(text_el(p3x + 38, ly_no + 28, "无账号用户处理（对应购买阶段）", size=13, fill=TOKENS["gold"], weight="700"))
    loc_t, _ = wrapped_text(p3x + 38, ly_no + 52, "未登录时先完成本地保存，随后轻提示「创建账号以跨设备同步」，对应指标「保存后账号创建率」。", pw - 76, size=12, line_h=18, fill=TOKENS["ink_soft"])
    parts.append(loc_t)

    # Right Panel: Fallback States & Evidence Discipline
    parts.append(right_spec_box(rx, py + 36, rw, 250, "降级态 A · 拿不到时间点参数", TOKENS["coral"], TOKENS["coral_bg"]))
    parts.append(card(rx + 20, py + 94, rw - 40, 114, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(rx + 36, py + 120, "EP.18 日常民俗与当代生活 [示例]", size=14, fill=TOKENS["ink"], weight="700"))
    p_miss, _ = pill(rx + 36, py + 134, "时间点：待补（可手工填 24:15）", TOKENS["coral_bg"], TOKENS["coral"], size=11.5, px=10, h=24)
    parts.append(p_miss)
    parts.append(text_el(rx + 36, py + 186, "原链接已保留 · 不填写时间点保存照样成立", size=12, fill=TOKENS["ink_soft"]))
    f_a, _ = wrapped_text(rx + 20, py + 230, "原因：第三方播客 App 是否传递时间点参数需逐平台实测，系统不假装精确定位。", rw - 40, size=12.5, line_h=18, fill=TOKENS["ink_soft"])
    parts.append(f_a)

    parts.append(right_spec_box(rx, py + 308, rw, 224, "降级态 B · 拿不到任何元数据", TOKENS["coral"], TOKENS["coral_bg"]))
    parts.append(card(rx + 20, py + 366, rw - 40, 96, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    p_none, _ = pill(rx + 36, py + 382, "出处：未记录（可稍后补链接）", TOKENS["coral_bg"], TOKENS["coral"], size=11.5, px=10, h=24)
    parts.append(p_none)
    parts.append(text_el(rx + 36, py + 434, "允许仅保存一段随记文字，不因解析失败阻断灵感", size=12.5, fill=TOKENS["ink"]))
    f_b, _ = wrapped_text(rx + 20, py + 486, "支持随时回到记录详情页补充标题、作品归属或外部来源链接。", rw - 40, size=12.5, line_h=18, fill=TOKENS["ink_soft"])
    parts.append(f_b)

    parts.append(right_spec_box(rx, py + 554, rw, 262, "画布映射与假设边界", TOKENS["gold"], TOKENS["gold_bg"]))
    s_m, _ = wrapped_text(
        rx + 20,
        py + 616,
        "• 对应模块：CH（分享入口）、VP（片段+出处+随记）、KA（解析定位）、KR（来源信息）。\n\n• 真实访谈线索：U05（切工具灵感断）、U07（截图丢出处）。\n\n• 待验证假设（HYPOTHESIS）：\n  1) 「3 步内完成」是设计目标，需原型任务实测；\n  2) 各播客平台分享参数覆盖率待逐一测试。",
        rw - 40,
        size=12.8,
        line_h=20,
        fill=TOKENS["ink"],
    )
    parts.append(s_m)

    parts.append(footer)
    return "\n".join(parts)


def build_s02() -> str:
    w, h = 1920, 1080
    header, footer = page_chrome(
        w,
        h,
        badge="S2 · SEARCH & REVISIT",
        title="S2 关键交互场景：凭记忆找回记录并返回来源（路径 A 核心回流）",
        subtitle="同时匹配随记/标题/作品｜按保存时间排序｜跳回失败降级为原链接+本地快照｜不内置播放器",
        footer_left="设计方案示意（非已上线产品）｜示例：搜索「民俗」、EP.18 · 24:15 均为情景示例；跳转失败降级参考 Cubox 实测（E-340）",
        badge_bg=TOKENS["indigo_bg"],
        badge_fg=TOKENS["indigo"],
    )
    parts = [header]

    pw, ph = 390, 816
    py = 148
    p1x, p2x, p3x = 44, 484, 924
    rx, rw = 1368, 508

    # Phone 1: Search Results
    parts.append(phone_frame(p1x, py, pw, ph, "STEP 1–2", "凭模糊记忆检索（三种匹配）", TOKENS["indigo"], TOKENS["indigo_bg"], app_bar="Echo · 个人收藏室检索"))
    y0 = py + 96
    # Search bar
    parts.append(card(p1x + 22, y0, pw - 44, 46, fill="#FFFFFF", stroke=TOKENS["indigo"], stroke_w=1.8, rx=23, shadow=False))
    parts.append(icon_search(p1x + 48, y0 + 23, TOKENS["indigo"], 1.0))
    parts.append(text_el(p1x + 68, y0 + 29, "民俗", size=15.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p1x + pw - 38, y0 + 28, "3 条结果", size=12, fill=TOKENS["indigo"], anchor="end", font="mono"))

    # Sort note
    parts.append(text_el(p1x + 26, y0 + 70, "默认按保存时间倒序（不做黑箱相关度排序）", size=12, fill=TOKENS["ink_muted"], weight="600"))

    # 3 result cards showing 3 match types
    results = [
        ("匹配：来源标题", "有锚点 24:15", TOKENS["indigo_bg"], TOKENS["indigo"], "庙会不是传统，是有人还需要它。", "EP.18 日常民俗与当代生活 [示例] · 周二保存"),
        ("匹配：记录正文", "仅链接", TOKENS["gold_bg"], TOKENS["gold"], "地方民俗在县城春节里反而更有生命力…", "长文摘录：乡土节日观察 [示例] · 上周保存"),
        ("匹配：所属作品", "有锚点 11:08", TOKENS["indigo_bg"], TOKENS["indigo"], "这期讲到节庆仪式的代际传承很扎实。", "播客《民俗田野志》[示例] · 上月保存"),
    ]
    for i, (mtype, status, sbg, sfg, quote, meta) in enumerate(results):
        ry = y0 + 86 + i * 168
        parts.append(card(p1x + 22, ry, pw - 44, 150, fill="#FFFFFF", stroke=TOKENS["indigo"] if i == 0 else TOKENS["border_strong"], stroke_w=2.0 if i == 0 else 1.2, rx=12, shadow=True))
        p_m, mw = pill(p1x + 36, ry + 14, mtype, TOKENS["bg_warm"], TOKENS["ink_soft"], size=11, px=9, h=22)
        p_s, _ = pill(p1x + 44 + mw, ry + 14, status, sbg, sfg, size=11, px=9, h=22)
        parts.append(p_m)
        parts.append(p_s)
        qt, _ = wrapped_text(p1x + 36, ry + 60, quote, pw - 72, size=14, line_h=20, fill=TOKENS["ink"], weight="700", max_lines=2)
        parts.append(qt)
        parts.append(f'<line x1="{p1x+36}" y1="{ry+110}" x2="{p1x+pw-36}" y2="{ry+110}" stroke="{TOKENS["border"]}" stroke-width="1" />')
        parts.append(text_el(p1x + 36, ry + 132, meta, size=11.5, fill=TOKENS["ink_muted"]))

    parts.append(card(p1x + 22, y0 + 598, pw - 44, 78, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p1x + 36, y0 + 624, "为什么同时匹配三种字段？", size=12.5, fill=TOKENS["indigo"], weight="700"))
    r_n, _ = wrapped_text(p1x + 36, y0 + 644, "用户往往只记得「民俗」这类模糊词（U03/U06 线索），同时检索随记、标题、作品提升找回率。", pw - 72, size=11.5, line_h=16, fill=TOKENS["ink_soft"])
    parts.append(r_n)

    # Arrow 1 -> 2
    parts.append(f'<line x1="{p1x+pw+6}" y1="{py+420}" x2="{p2x-8}" y2="{py+420}" stroke="{TOKENS["indigo"]}" stroke-width="2.8" marker-end="url(#arr-indigo)" />')

    # Phone 2: Record Detail + External Jump Back
    parts.append(phone_frame(p2x, py, pw, ph, "STEP 3–4", "详情页回看 · 跳回原平台", TOKENS["indigo"], TOKENS["indigo_bg"], app_bar="Echo · 收藏记录详情"))
    y0 = py + 96
    # Top Source Card
    parts.append(card(p2x + 22, y0, pw - 44, 186, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.6, rx=12, shadow=False))
    p_src, _ = pill(p2x + 36, y0 + 16, "内容出处（外部来源）", TOKENS["indigo"], "#FFFFFF", size=11.5, px=10, h=22)
    parts.append(p_src)
    parts.append(text_el(p2x + 36, y0 + 60, "EP.18 日常民俗与当代生活 [示例]", size=14.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p2x + 36, y0 + 84, "锚点位置：24:15   |   原链接有效", size=12.5, fill=TOKENS["indigo"], font="mono", weight="600"))
    # External jump CTA
    parts.append(card(p2x + 36, y0 + 104, pw - 72, 42, fill=TOKENS["indigo"], stroke=TOKENS["indigo"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p2x + pw / 2, y0 + 130, "跳回原播客 App 24:15  →", size=13.5, fill="#FFFFFF", weight="700", anchor="middle"))
    parts.append(text_el(p2x + 36, y0 + 170, "Echo 不内置音频播放器，完整播放留在原平台", size=11.5, fill=TOKENS["coral"], weight="600"))

    # User's own note
    ny = y0 + 210
    parts.append(card(p2x + 22, ny, pw - 44, 214, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.4, rx=12, shadow=True))
    parts.append(icon_lock(p2x + 44, ny + 28, TOKENS["indigo"], 0.95))
    parts.append(text_el(p2x + 62, ny + 33, "我的随记 · 仅自己可见", size=13, fill=TOKENS["indigo"], weight="700"))
    parts.append(text_el(p2x + pw - 36, ny + 33, "周二 08:24", size=11.5, fill=TOKENS["ink_muted"], anchor="end", font="mono"))
    nt, _ = wrapped_text(p2x + 36, ny + 70, "庙会不是传统，是有人还需要它。", pw - 72, size=16.5, line_h=24, fill=TOKENS["ink"], weight="700")
    parts.append(nt)
    parts.append(card(p2x + 36, ny + 114, pw - 72, 74, fill=TOKENS["bg_warm"], stroke=TOKENS["border"], stroke_w=1, rx=8, shadow=False))
    parts.append(text_el(p2x + 48, ny + 138, "关联片段摘录（本地记录，非全文复制）", size=11.5, fill=TOKENS["ink_muted"], weight="600"))
    parts.append(text_el(p2x + 48, ny + 164, "“民俗其实是被需要才留下来的” [示例]", size=12.5, fill=TOKENS["ink_soft"]))

    # Subtle bottom actions
    ay = ny + 238
    parts.append(text_el(p2x + 26, ay + 10, "次要可选操作（不强制公开）", size=12, fill=TOKENS["ink_muted"], weight="600"))
    parts.append(card(p2x + 22, ay + 24, 166, 44, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.3, rx=10, shadow=False))
    parts.append(text_el(p2x + 105, ay + 51, "导出 / 隐私设置", size=13, fill=TOKENS["ink_soft"], weight="600", anchor="middle"))
    parts.append(card(p2x + 202, ay + 24, 166, 44, fill=TOKENS["purple_soft"], stroke=TOKENS["purple"], stroke_w=1.3, rx=10, shadow=False, dash="5,3"))
    parts.append(text_el(p2x + 285, ay + 51, "带到社区（可选）", size=13, fill=TOKENS["purple"], weight="600", anchor="middle"))

    parts.append(card(p2x + 22, ay + 88, pw - 44, 72, fill=TOKENS["gold_bg"], stroke=TOKENS["gold"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p2x + 36, ay + 112, "独立闭环说明", size=12.5, fill=TOKENS["gold"], weight="700"))
    parts.append(text_el(p2x + 36, ay + 136, "小林本次找回后直接关闭即可，全程无需公开。", size=12, fill=TOKENS["ink_soft"]))

    # Arrow 2 -> 3 (Coral dashed for fallback)
    parts.append(f'<line x1="{p2x+pw+6}" y1="{py+420}" x2="{p3x-8}" y2="{py+420}" stroke="{TOKENS["coral"]}" stroke-width="2.6" stroke-dasharray="6,4" marker-end="url(#arr-coral)" />')

    # Phone 3: Fallback State — Broken Link / Jump Failed
    parts.append(phone_frame(p3x, py, pw, ph, "FALLBACK", "跳转失败 / 链接失效降级", TOKENS["coral"], TOKENS["coral_bg"], app_bar="Echo · 失效兜底态"))
    y0 = py + 96
    # Coral alert banner
    parts.append(card(p3x + 22, y0, pw - 44, 92, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=1.6, rx=12, shadow=False))
    parts.append(icon_warning(p3x + 48, y0 + 34, TOKENS["coral"], 1.1))
    parts.append(text_el(p3x + 68, y0 + 38, "链接可能已失效 / 无法直达 24:15", size=13.5, fill=TOKENS["coral"], weight="700"))
    w_t, _ = wrapped_text(p3x + 36, y0 + 60, "原平台改版或内容下架时，不假装跳转成功，提供降级路径。", pw - 72, size=11.8, line_h=16, fill=TOKENS["ink_soft"])
    parts.append(w_t)

    # Local Snapshot Card
    sy = y0 + 114
    parts.append(card(p3x + 22, sy, pw - 44, 244, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.5, rx=12, shadow=True))
    p_snap, _ = pill(p3x + 36, sy + 16, "本地来源快照（非原文）", TOKENS["gold_bg"], TOKENS["gold"], size=11.5, px=10, h=22)
    parts.append(p_snap)
    parts.append(text_el(p3x + 36, sy + 60, "标题：EP.18 日常民俗与当代生活 [示例]", size=13.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p3x + 36, sy + 84, "手工记录位置：24:15", size=12.5, fill=TOKENS["ink_soft"], font="mono"))
    parts.append(card(p3x + 36, sy + 104, pw - 72, 74, fill=TOKENS["bg_warm"], stroke=TOKENS["border"], stroke_w=1, rx=8, shadow=False))
    parts.append(text_el(p3x + 48, sy + 128, "我的随记完整保留：", size=12, fill=TOKENS["ink_muted"], weight="600"))
    parts.append(text_el(p3x + 48, sy + 154, "庙会不是传统，是有人还需要它。", size=13.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p3x + 36, sy + 208, "显式说明：此为本地来源快照，不是复制原文", size=11.5, fill=TOKENS["coral"], weight="600"))

    # Two recovery buttons
    by1 = sy + 266
    parts.append(card(p3x + 22, by1, pw - 44, 48, fill="#FFFFFF", stroke=TOKENS["indigo"], stroke_w=1.6, rx=10, shadow=False))
    parts.append(text_el(p3x + pw / 2, by1 + 30, "尝试打开原网页链接", size=14, fill=TOKENS["indigo"], weight="700", anchor="middle"))

    parts.append(card(p3x + 22, by1 + 64, pw - 44, 48, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=1.6, rx=10, shadow=False))
    parts.append(text_el(p3x + pw / 2, by1 + 94, "重新绑定新链接 / 手工修改时间点", size=14, fill=TOKENS["coral"], weight="700", anchor="middle"))

    parts.append(text_el(p3x + 26, by1 + 146, "数据归属约束：原来源失效时仍保留用户个人随记与本地快照。", size=11.8, fill=TOKENS["ink_muted"]))

    # Right Panel: Empty Search Fallback + Evidence
    parts.append(right_spec_box(rx, py + 36, rw, 310, "降级态 · 检索无结果不给死胡同", TOKENS["indigo"], TOKENS["indigo_bg"]))
    parts.append(card(rx + 20, py + 94, rw - 40, 174, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(rx + 36, py + 124, "未找到包含「某某词」的记录", size=14.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(rx + 36, py + 150, "不留空白死胡同，提供两条备选回找路径：", size=12.5, fill=TOKENS["ink_soft"]))
    parts.append(card(rx + 36, py + 172, 200, 44, fill="#FFFFFF", stroke=TOKENS["indigo"], stroke_w=1.4, rx=8, shadow=False))
    parts.append(text_el(rx + 136, py + 199, "按保存时间浏览", size=13, fill=TOKENS["indigo"], weight="700", anchor="middle"))
    parts.append(card(rx + 252, py + 172, 200, 44, fill="#FFFFFF", stroke=TOKENS["indigo"], stroke_w=1.4, rx=8, shadow=False))
    parts.append(text_el(rx + 352, py + 199, "按来源/作品浏览", size=13, fill=TOKENS["indigo"], weight="700", anchor="middle"))
    parts.append(text_el(rx + 36, py + 246, "缓解「忘了当时写了什么词」的回找挫败感", size=12, fill=TOKENS["ink_muted"]))

    parts.append(right_spec_box(rx, py + 368, rw, 448, "竞品证据与画布映射", TOKENS["gold"], TOKENS["gold_bg"]))
    s2_m, _ = wrapped_text(
        rx + 20,
        py + 430,
        "• 现实证据（E-340）：团队对 Cubox 的实测显示，跳回微信原网页时往往只能回到页面顶部而非精确位置，证明「锚点跳回失败必须设计降级方案」有扎实依据。\n\n• 访谈线索：U03 靠翻聊天记录找旧内容；U06 反馈旧笔记搜索不便。\n\n• 画布映射：KR（个人记录与检索索引）、KA（回跳与失效链接维护）、VP（日后能够检索并回到来源）。\n\n• 阶段归属（M1审阅确认）：回找属于路径 A「使用」阶段的核心价值闭环，链接重新绑定归属「售后」。\n\n• 产品边界：不自建音频播放器，不托管完整音频文件。",
        rw - 40,
        size=13,
        line_h=21,
        fill=TOKENS["ink"],
    )
    parts.append(s2_m)

    parts.append(footer)
    return "\n".join(parts)


def build_s03() -> str:
    w, h = 1920, 1080
    header, footer = page_chrome(
        w,
        h,
        badge="S3 · PATH B ENTRY",
        title="S3 关键交互场景：直接进入社区浏览讨论（路径 B 入口）",
        subtitle="不装 App 免登录可读｜只看不发即完成体验｜冷启动区分 0 条与 1—2 条讨论，不展示私人收藏数",
        footer_left="设计方案示意（非已上线产品）｜示例：小苏（合成）、EP.18、24:15、12 条回复均为情景示例，非真实社区运营数据",
        badge_bg=TOKENS["teal_bg"],
        badge_fg=TOKENS["teal"],
    )
    parts = [header]

    pw, ph = 390, 816
    py = 148
    p1x, p2x, p3x = 44, 484, 924
    rx, rw = 1368, 508

    # Phone 1: Work Page (Guest Mode, No Login Wall)
    parts.append(phone_frame(p1x, py, pw, ph, "STEP 1–2", "作品页直达（免登录可读）", TOKENS["teal"], TOKENS["teal_bg"], app_bar="浏览器 · echo.../work/ep18"))
    y0 = py + 96
    # Guest mode pill
    p_guest, _ = pill(p1x + 22, y0, "✓ 游客免登录模式 · 无注册墙 · 不强制装 App", TOKENS["teal_bg"], TOKENS["teal"], size=11.5, px=11, h=26)
    parts.append(p_guest)

    # Work header
    parts.append(card(p1x + 22, y0 + 38, pw - 44, 114, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=12, shadow=False))
    parts.append(text_el(p1x + 38, y0 + 66, "EP.18 日常民俗与当代生活 [示例]", size=15.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p1x + 38, y0 + 90, "播客单集作品页 · 完整音频请至原平台收听", size=12, fill=TOKENS["ink_muted"]))
    parts.append(text_el(p1x + 38, y0 + 114, "按片段 / 时间点组织讨论（非热榜信息流）", size=12, fill=TOKENS["teal"], weight="600"))
    parts.append(text_el(p1x + 38, y0 + 136, "下方条数为情景示例，非真实运营数据", size=11, fill=TOKENS["ink_muted"]))

    # Fragment list
    frags = [
        ("12:40", "4 条讨论 [示例]", "关于城市更新与老街区记忆", "2 小时前回复", False),
        ("24:15", "12 条回复 [示例]", "“民俗其实是被需要才留下来的”", "15 分钟前回复 · 点击展开", True),
        ("38:05", "3 条讨论 [示例]", "节庆仪式在年轻人中的演变", "昨天回复", False),
    ]
    for i, (ts, cnt, ftitle, last, active) in enumerate(frags):
        fy = y0 + 170 + i * 136
        parts.append(card(p1x + 22, fy, pw - 44, 120, fill=TOKENS["teal_soft"] if active else "#FFFFFF", stroke=TOKENS["teal"] if active else TOKENS["border_strong"], stroke_w=2.0 if active else 1.2, rx=12, shadow=True))
        pts, tw = pill(p1x + 36, fy + 14, ts, TOKENS["teal"] if active else TOKENS["teal_bg"], "#FFFFFF" if active else TOKENS["teal"], size=12, px=10, h=24, font="mono")
        parts.append(pts)
        parts.append(text_el(p1x + 48 + tw, fy + 31, cnt, size=12.5, fill=TOKENS["teal"] if active else TOKENS["ink_soft"], weight="700"))
        parts.append(text_el(p1x + 36, fy + 66, ftitle, size=13.5, fill=TOKENS["ink"], weight="700"))
        parts.append(text_el(p1x + 36, fy + 98, last, size=11.5, fill=TOKENS["ink_muted"]))

    # Bottom bar reminder
    parts.append(card(p1x + 22, y0 + 590, pw - 44, 84, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p1x + 36, y0 + 616, "首屏克制原则", size=12.5, fill=TOKENS["teal"], weight="700"))
    s3_n, _ = wrapped_text(p1x + 36, y0 + 636, "首屏不放「登录解锁全部评论」或全屏下载遮罩，把阅读当作一等公民。", pw - 72, size=11.8, line_h=16.5, fill=TOKENS["ink_soft"])
    parts.append(s3_n)

    # Arrow 1 -> 2
    parts.append(f'<line x1="{p1x+pw+6}" y1="{py+420}" x2="{p2x-8}" y2="{py+420}" stroke="{TOKENS["teal"]}" stroke-width="2.8" marker-end="url(#arr-teal)" />')

    # Phone 2: Fragment Thread + On-demand Login
    parts.append(phone_frame(p2x, py, pw, ph, "STEP 3–4", "片段讨论串 · 看完即可离开", TOKENS["teal"], TOKENS["teal_bg"], app_bar="Echo · 24:15 片段讨论"))
    y0 = py + 96
    # Fragment context header
    parts.append(card(p2x + 22, y0, pw - 44, 110, fill=TOKENS["teal_soft"], stroke=TOKENS["teal"], stroke_w=1.4, rx=12, shadow=False))
    parts.append(text_el(p2x + 36, y0 + 28, "引用片段 · EP.18 · 24:15 [示例]", size=12.5, fill=TOKENS["teal"], weight="700", font="mono"))
    parts.append(text_el(p2x + 36, y0 + 54, "“民俗其实是被需要才留下来的”", size=14, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p2x + 36, y0 + 86, "↗ 回看原文上下文（避免脱离原片段争论）", size=12, fill=TOKENS["teal"], weight="600"))

    # Discussion cards
    d1y = y0 + 128
    parts.append(card(p2x + 22, d1y, pw - 44, 152, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.3, rx=12, shadow=True))
    parts.append(text_el(p2x + 36, d1y + 28, "小林 [示例] · 分享自个人随记", size=12.5, fill=TOKENS["ink_soft"], weight="700"))
    parts.append(text_el(p2x + pw - 36, d1y + 28, "··· 举报", size=11.5, fill=TOKENS["ink_muted"], anchor="end"))
    d1t, _ = wrapped_text(p2x + 36, d1y + 56, "庙会不是传统，是有人还需要它。很多看似老旧的仪式其实承担了邻里互助。", pw - 72, size=13.2, line_h=19.5, fill=TOKENS["ink"])
    parts.append(d1t)
    parts.append(text_el(p2x + 36, d1y + 132, "回复（需登录）    |    收藏讨论（需登录）", size=11.8, fill=TOKENS["teal"], weight="600"))

    d2y = d1y + 168
    parts.append(card(p2x + 22, d2y, pw - 44, 152, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.3, rx=12, shadow=True))
    parts.append(text_el(p2x + 36, d2y + 28, "小苏 [示例] · 社区回复", size=12.5, fill=TOKENS["ink_soft"], weight="700"))
    parts.append(text_el(p2x + pw - 36, d2y + 28, "··· 举报", size=11.5, fill=TOKENS["ink_muted"], anchor="end"))
    d2t, _ = wrapped_text(p2x + 36, d2y + 56, "我们那边的庙会是反过来，平时没人去，过年返乡才想起，情绪价值大于日常实用。", pw - 72, size=13.2, line_h=19.5, fill=TOKENS["ink"])
    parts.append(d2t)
    parts.append(text_el(p2x + 36, d2y + 132, "回复（需登录）    |    收藏讨论（需登录）", size=11.8, fill=TOKENS["teal"], weight="600"))

    # Bottom action bar: Exit vs On-demand Login
    by2 = d2y + 172
    parts.append(card(p2x + 22, by2, pw - 44, 152, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.3, rx=12, shadow=False))
    parts.append(text_el(p2x + 36, by2 + 28, "看完后的两种平等选择：", size=13, fill=TOKENS["ink"], weight="700"))
    parts.append(card(p2x + 36, by2 + 44, pw - 72, 42, fill=TOKENS["gold_bg"], stroke=TOKENS["gold"], stroke_w=1.2, rx=8, shadow=False))
    parts.append(text_el(p2x + pw / 2, by2 + 70, "✓ 什么都不做直接离开（已完成本次浏览）", size=12.5, fill=TOKENS["gold"], weight="700", anchor="middle"))
    parts.append(card(p2x + 36, by2 + 96, pw - 72, 42, fill="#FFFFFF", stroke=TOKENS["teal"], stroke_w=1.4, rx=8, shadow=False))
    parts.append(text_el(p2x + pw / 2, by2 + 122, "想回复或收藏时 → 再触发按需登录", size=12.5, fill=TOKENS["teal"], weight="700", anchor="middle"))

    # Arrow 2 -> 3 (Coral dashed for cold start)
    parts.append(f'<line x1="{p2x+pw+6}" y1="{py+420}" x2="{p3x-8}" y2="{py+420}" stroke="{TOKENS["coral"]}" stroke-width="2.6" stroke-dasharray="6,4" marker-end="url(#arr-coral)" />')

    # Phone 3: Cold-Start Zero Discussion Empty State
    parts.append(phone_frame(p3x, py, pw, ph, "COLD START", "冷启动态（0 条 vs 1—2 条）", TOKENS["coral"], TOKENS["coral_bg"], app_bar="Echo · 31:20 片段（0讨论）"))
    y0 = py + 96
    parts.append(card(p3x + 22, y0, pw - 44, 88, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=12, shadow=False))
    parts.append(text_el(p3x + 36, y0 + 28, "EP.18 · 31:20 片段 [示例]", size=13, fill=TOKENS["ink"], weight="700", font="mono"))
    parts.append(text_el(p3x + 36, y0 + 56, "当前该片段暂无公开讨论", size=12.5, fill=TOKENS["ink_muted"]))

    # Calm empty state card
    ey = y0 + 112
    parts.append(card(p3x + 22, ey, pw - 44, 260, fill="#FFFFFF", stroke=TOKENS["teal"], stroke_w=1.5, rx=14, shadow=True))
    parts.append(text_el(p3x + pw / 2, ey + 56, "暂无公开讨论", size=16.5, fill=TOKENS["ink"], weight="700", font="serif", anchor="middle"))
    et, _ = wrapped_text(p3x + 42, ey + 90, "0 条讨论时不放空评论框，给两个低压力入口（1—2 条时正常展示已有讨论）：", pw - 84, size=12.5, line_h=18, fill=TOKENS["ink_soft"])
    parts.append(et)
    parts.append(card(p3x + 42, ey + 144, pw - 84, 44, fill=TOKENS["teal_soft"], stroke=TOKENS["teal"], stroke_w=1.4, rx=10, shadow=False))
    parts.append(text_el(p3x + pw / 2, ey + 171, "看看其他已有讨论的片段", size=13.5, fill=TOKENS["teal"], weight="700", anchor="middle"))
    parts.append(card(p3x + 42, ey + 200, pw - 84, 44, fill=TOKENS["teal"], stroke=TOKENS["teal"], stroke_w=1.4, rx=10, shadow=False))
    parts.append(text_el(p3x + pw / 2, ey + 227, "写下第一条公开讨论（需登录）", size=13.5, fill="#FFFFFF", weight="700", anchor="middle"))

    # Privacy red line box
    ry_no = ey + 284
    parts.append(card(p3x + 22, ry_no, pw - 44, 184, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=1.6, rx=12, shadow=False, dash="6,4"))
    parts.append(icon_warning(p3x + 48, ry_no + 32, TOKENS["coral"], 1.1))
    parts.append(text_el(p3x + 68, ry_no + 37, "冷启动展示边界（M1 审阅）", size=13.5, fill=TOKENS["coral"], weight="700"))
    r_no, _ = wrapped_text(
        p3x + 36,
        ry_no + 66,
        "• 0 条讨论：显示「暂无公开讨论」\n• 1—2 条讨论：正常展示已有公开内容\n× 不展示私人收藏数量或未公开互动\n× 不虚构热度数值或模拟水军评论",
        pw - 72,
        size=12.5,
        line_h=22,
        fill=TOKENS["ink"],
    )
    parts.append(r_no)

    # Right Panel: Evidence & Design Constraints
    parts.append(right_spec_box(rx, py + 36, rw, 356, "E-219 证据口径与指标定义", TOKENS["teal"], TOKENS["teal_bg"]))
    e_t, _ = wrapped_text(
        rx + 20,
        py + 96,
        "• 2024 年播客调查（E-219）：54.6% 的受访者会阅读评论，19.4% 会发表评论。\n\n• 严禁误读：两项行为存在重叠，不能据此推算「80% 是纯浏览用户」。它说明阅读与表达都是真实参与方式，社区设计须让「只看」也独立成立。\n\n• 复旦报告（E-109）：23.7% 的单集评论区出现多轮对话。\n\n• 使用阶段指标（M1 审阅定稿）：\n  「浏览到回复转化率」= 回复人数 ÷ 浏览人数（回复者亦计入浏览人数）。",
        rw - 40,
        size=13,
        line_h=21,
        fill=TOKENS["ink"],
    )
    parts.append(e_t)

    parts.append(right_spec_box(rx, py + 416, rw, 400, "路径 B 架构边界与待验证假设", TOKENS["gold"], TOKENS["gold_bg"]))
    b_t, _ = wrapped_text(
        rx + 20,
        py + 476,
        "• 对应画布模块：CH（链接直达）、VP（浏览是一等公民）、CR（允许只看不发，初期集中运营少量作品）。\n\n• 为什么不做粉丝/推荐流？\n  避免流量焦虑与站队争吵，让所有讨论锚定在具体作品与片段上下文上。\n\n• 待验证假设（HYPOTHESIS）：\n  1) 「不装 App、免登录可读」是设计决定，是否影响回复转化需原型观察；\n  2) 冷启动期「只看不发」用户的 7 日回访率需真实内容供给检验。",
        rw - 40,
        size=13,
        line_h=21,
        fill=TOKENS["ink"],
    )
    parts.append(b_t)

    parts.append(footer)
    return "\n".join(parts)


def build_s04() -> str:
    w, h = 1920, 1080
    header, footer = page_chrome(
        w,
        h,
        badge="S4 · A → B OPTIONAL",
        title="S4 关键交互场景：从收藏室主动分享到社区（A → B 自愿连接）",
        subtitle="默认关闭、入口靠后｜发布前必须当次显式选择公开范围（默认不预选）｜取消即回到私密",
        footer_left="设计方案示意（非已上线产品）｜隐私约束：不默认预选「所有可浏览者」，不自动同步，不进入泛娱乐信息流",
        badge_bg=TOKENS["purple_bg"],
        badge_fg=TOKENS["purple"],
    )
    parts = [header]

    pw, ph = 390, 816
    py = 148
    p1x, p2x, p3x = 44, 484, 924
    rx, rw = 1368, 508

    # Phone 1: Mount Position Selection
    parts.append(phone_frame(p1x, py, pw, ph, "STEP 1–2", "主动点「带到社区」选挂载", TOKENS["purple"], TOKENS["purple_bg"], app_bar="Echo · 选择挂载位置"))
    y0 = py + 96
    parts.append(card(p1x + 22, y0, pw - 44, 146, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.3, rx=12, shadow=False))
    parts.append(icon_lock(p1x + 44, y0 + 26, TOKENS["indigo"], 0.95))
    parts.append(text_el(p1x + 62, y0 + 31, "当前个人记录（仅自己可见）", size=12.5, fill=TOKENS["indigo"], weight="700"))
    parts.append(text_el(p1x + 36, y0 + 64, "庙会不是传统，是有人还需要它。", size=14.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p1x + 36, y0 + 92, "来源：EP.18 · 24:15 [示例]", size=12, fill=TOKENS["ink_soft"], font="mono"))
    parts.append(text_el(p1x + 36, y0 + 122, "用户从详情页次要入口主动点击「带到社区」", size=11.5, fill=TOKENS["purple"], weight="600"))

    my = y0 + 168
    parts.append(text_el(p1x + 24, my, "选择要挂载到的社区位置：", size=14, fill=TOKENS["ink"], weight="700"))
    # Option 1 selected
    parts.append(card(p1x + 22, my + 16, pw - 44, 114, fill=TOKENS["purple_soft"], stroke=TOKENS["purple"], stroke_w=2.0, rx=12, shadow=True))
    parts.append(f'<circle cx="{p1x+46}" cy="{my+48}" r="9" fill="#FFFFFF" stroke="{TOKENS["purple"]}" stroke-width="2" />')
    parts.append(f'<circle cx="{p1x+46}" cy="{my+48}" r="4.5" fill="{TOKENS["purple"]}" />')
    parts.append(text_el(p1x + 66, my + 53, "挂载到具体片段（推荐）", size=14, fill=TOKENS["purple"], weight="700"))
    m1t, _ = wrapped_text(p1x + 66, my + 76, "EP.18 · 24:15 时间点讨论串，让读者直接看到对应片段上下文。", pw - 96, size=12, line_h=17, fill=TOKENS["ink_soft"])
    parts.append(m1t)

    # Option 2
    parts.append(card(p1x + 22, my + 146, pw - 44, 104, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.3, rx=12, shadow=False))
    parts.append(f'<circle cx="{p1x+46}" cy="{my+178}" r="9" fill="#FFFFFF" stroke="{TOKENS["border_strong"]}" stroke-width="2" />')
    parts.append(text_el(p1x + 66, my + 183, "挂载到作品级（EP.18 整集）", size=14, fill=TOKENS["ink"], weight="600"))
    m2t, _ = wrapped_text(p1x + 66, my + 206, "适合谈论整期节目或跨段落的整体感受。", pw - 96, size=12, line_h=17, fill=TOKENS["ink_muted"])
    parts.append(m2t)

    parts.append(card(p1x + 22, my + 276, pw - 44, 48, fill=TOKENS["purple"], stroke=TOKENS["purple"], stroke_w=1.4, rx=10, shadow=False))
    parts.append(text_el(p1x + pw / 2, my + 306, "下一步：进入发布预览", size=14.5, fill="#FFFFFF", weight="700", anchor="middle"))

    parts.append(card(p1x + 22, my + 344, pw - 44, 88, fill=TOKENS["bg_warm"], stroke=TOKENS["border"], stroke_w=1, rx=10, shadow=False))
    parts.append(text_el(p1x + 36, my + 370, "独立发问备选（社区侧入口）", size=12.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p1x + 36, my + 394, "只想问一句时，允许不带收藏记录直接在社区发帖。", size=11.8, fill=TOKENS["ink_soft"]))

    # Arrow 1 -> 2
    parts.append(f'<line x1="{p1x+pw+6}" y1="{py+420}" x2="{p2x-8}" y2="{py+420}" stroke="{TOKENS["purple"]}" stroke-width="2.8" marker-end="url(#arr-purple)" />')

    # Phone 2: Preview + Mandatory Explicit Visibility Choice (NO PRE-CHECKED OPTION)
    parts.append(phone_frame(p2x, py, pw, ph, "STEP 3", "发布预览 · 显式选公开范围", TOKENS["coral"], TOKENS["coral_bg"], app_bar="Echo · 发布预览与范围确认"))
    y0 = py + 96
    # Separated Original Quote vs User Note
    parts.append(card(p2x + 22, y0, pw - 44, 88, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p2x + 36, y0 + 24, "1. 引用片段与出处（独立区分）", size=11.5, fill=TOKENS["ink_muted"], weight="700"))
    parts.append(text_el(p2x + 36, y0 + 48, "EP.18 · 24:15 [示例]", size=13, fill=TOKENS["teal"], weight="700", font="mono"))
    parts.append(text_el(p2x + 36, y0 + 70, "“民俗其实是被需要才留下来的”", size=12.5, fill=TOKENS["ink_soft"]))

    parts.append(card(p2x + 22, y0 + 100, pw - 44, 114, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p2x + 36, y0 + 124, "2. 我的随记（可改标题 · 可选是否显示昵称）", size=11.5, fill=TOKENS["ink_muted"], weight="700"))
    parts.append(text_el(p2x + 36, y0 + 152, "庙会不是传统，是有人还需要它。", size=14.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p2x + 36, y0 + 186, "[✓] 显示昵称（小林）    |    编辑标题", size=11.8, fill=TOKENS["ink_soft"]))

    # CRITICAL VISIBILITY SELECTOR (BOTH UNCHECKED)
    vy = y0 + 230
    parts.append(card(p2x + 22, vy, pw - 44, 214, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=2.0, rx=12, shadow=True))
    p_req, _ = pill(p2x + 36, vy + 14, "必填 · 默认不预选任何公开选项", TOKENS["coral"], "#FFFFFF", size=11.5, px=10, h=22)
    parts.append(p_req)
    parts.append(text_el(p2x + 36, vy + 58, "3. 请选择本次公开范围：", size=14, fill=TOKENS["ink"], weight="700"))

    # Unchecked radio 1
    parts.append(card(p2x + 36, vy + 72, pw - 72, 56, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.4, rx=8, shadow=False))
    parts.append(f'<circle cx="{p2x+58}" cy="{vy+100}" r="8.5" fill="#FFFFFF" stroke="{TOKENS["coral"]}" stroke-width="2" />')
    parts.append(text_el(p2x + 76, vy + 96, "仅链接可见", size=13.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p2x + 76, vy + 116, "仅拿到此链接的朋友可阅读", size=11.5, fill=TOKENS["ink_muted"]))

    # Unchecked radio 2
    parts.append(card(p2x + 36, vy + 138, pw - 72, 58, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.4, rx=8, shadow=False))
    parts.append(f'<circle cx="{p2x+58}" cy="{vy+167}" r="8.5" fill="#FFFFFF" stroke="{TOKENS["coral"]}" stroke-width="2" />')
    parts.append(text_el(p2x + 76, vy + 163, "所有可浏览该作品的人", size=13.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p2x + 76, vy + 183, "挂载于作品页公开片段讨论区", size=11.5, fill=TOKENS["ink_muted"]))

    # Action buttons (Publish gated until selected + Cancel returns to private)
    by3 = vy + 234
    parts.append(card(p2x + 22, by3, pw - 44, 48, fill=TOKENS["border_strong"], stroke=TOKENS["ink_muted"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p2x + pw / 2, by3 + 30, "请先选择公开范围后发布", size=14, fill=TOKENS["ink_soft"], weight="700", anchor="middle"))
    parts.append(text_el(p2x + pw / 2, by3 + 68, "选择结果显示在发布按钮旁，确认后方可点亮", size=11.5, fill=TOKENS["coral"], weight="600", anchor="middle"))

    parts.append(card(p2x + 22, by3 + 84, pw - 44, 42, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.3, rx=10, shadow=False))
    parts.append(text_el(p2x + pw / 2, by3 + 110, "取消分享（记录保持仅自己私密）", size=13, fill=TOKENS["ink_soft"], weight="600", anchor="middle"))

    # Arrow 2 -> 3
    parts.append(f'<line x1="{p2x+pw+6}" y1="{py+420}" x2="{p3x-8}" y2="{py+420}" stroke="{TOKENS["purple"]}" stroke-width="2.8" marker-end="url(#arr-purple)" />')

    # Phone 3: Published Result + Private Record Tag
    parts.append(phone_frame(p3x, py, pw, ph, "STEP 4", "发布落位 · 原记录标「已分享」", TOKENS["teal"], TOKENS["teal_bg"], app_bar="Echo · 发布完成"))
    y0 = py + 96
    parts.append(card(p3x + 22, y0, pw - 44, 54, fill=TOKENS["teal_soft"], stroke=TOKENS["teal"], stroke_w=1.4, rx=10, shadow=False))
    parts.append(text_el(p3x + 36, y0 + 33, "✓ 已挂载至 EP.18 · 24:15 片段讨论", size=13.5, fill=TOKENS["teal"], weight="700"))

    # Community post card
    parts.append(card(p3x + 22, y0 + 74, pw - 44, 174, fill="#FFFFFF", stroke=TOKENS["teal"], stroke_w=1.5, rx=12, shadow=True))
    p_vis, _ = pill(p3x + 36, y0 + 88, "本次选择：所有可浏览该作品的人", TOKENS["teal_bg"], TOKENS["teal"], size=11.2, px=10, h=22)
    parts.append(p_vis)
    parts.append(text_el(p3x + 36, y0 + 136, "庙会不是传统，是有人还需要它。", size=14.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p3x + 36, y0 + 164, "挂载位置：EP.18 · 24:15 [示例]", size=12, fill=TOKENS["ink_soft"], font="mono"))
    parts.append(text_el(p3x + 36, y0 + 194, "随时可修改公开范围或单独删除社区帖子", size=11.5, fill=TOKENS["ink_muted"]))
    parts.append(text_el(p3x + 36, y0 + 222, "有真实回复时才发站内通知（无营销推送）", size=11.5, fill=TOKENS["teal"], weight="600"))

    # Vault record updated tag
    vy3 = y0 + 272
    parts.append(text_el(p3x + 26, vy3, "个人收藏室原记录同步显示状态：", size=12.5, fill=TOKENS["ink_soft"], weight="700"))
    parts.append(card(p3x + 22, vy3 + 14, pw - 44, 128, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.3, rx=12, shadow=False))
    p_sh, _ = pill(p3x + 36, vy3 + 28, "已分享至社区", TOKENS["purple_bg"], TOKENS["purple"], size=11.5, px=10, h=22)
    parts.append(p_sh)
    parts.append(text_el(p3x + 36, vy3 + 74, "庙会不是传统，是有人还需要它。", size=13.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p3x + 36, vy3 + 102, "删除个人记录时默认不联动删除社区帖（见 S6）", size=11.5, fill=TOKENS["ink_soft"]))

    # Anti-pattern box
    parts.append(card(p3x + 22, vy3 + 164, pw - 44, 134, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=12, shadow=False))
    parts.append(text_el(p3x + 36, vy3 + 192, "发布后克制约束", size=13, fill=TOKENS["ink"], weight="700"))
    c4_t, _ = wrapped_text(p3x + 36, vy3 + 216, "• 不进入泛娱乐推荐信息流\n• 不强制关注作者、不加好友、不设私信\n• 下次分享仍须重新选择，不继承上次公开范围", pw - 72, size=12, line_h=20, fill=TOKENS["ink_soft"])
    parts.append(c4_t)

    # Right Panel: Fallback + Privacy Rules
    parts.append(right_spec_box(rx, py + 36, rw, 286, "异常降级 · 来源锚点失效时分享", TOKENS["coral"], TOKENS["coral_bg"]))
    parts.append(card(rx + 20, py + 94, rw - 40, 120, fill=TOKENS["bg_warm"], stroke=TOKENS["coral"], stroke_w=1.2, rx=10, shadow=False))
    p_fl, _ = pill(rx + 36, py + 110, "来源链接已失效（显式标注）", TOKENS["coral_bg"], TOKENS["coral"], size=11.5, px=10, h=22)
    parts.append(p_fl)
    parts.append(text_el(rx + 36, py + 156, "仍允许用户发布该条思考讨论", size=14, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(rx + 36, py + 182, "卡片上明示「来源链接失效」，避免读者误以为内容丢失", size=12, fill=TOKENS["ink_soft"]))
    parts.append(text_el(rx + 20, py + 244, "同时保留「不带收藏记录直接发问」的社区独立入口，", size=12.5, fill=TOKENS["ink_soft"]))
    parts.append(text_el(rx + 20, py + 266, "确保路径 B 发言不以路径 A 收藏为前置条件。", size=12.5, fill=TOKENS["ink_soft"]))

    parts.append(right_spec_box(rx, py + 346, rw, 470, "隐私红线与访谈依据", TOKENS["purple"], TOKENS["purple_bg"]))
    s4_m, _ = wrapped_text(
        rx + 20,
        py + 408,
        "• 访谈依据：U01、U04、U07 有交流与期待回应的动机线索；而 U05、U06 对公开讨论兴趣较弱。\n\n• 因此 S4 必须满足四项约束：\n  1) 默认关闭：保存完成后不主动弹分享；\n  2) 入口靠后：置于记录详情次要区域；\n  3) 显式选择：每次发布必须手动勾选「仅链接可见」或「所有可浏览该作品的人」，默认不预选；\n  4) 随时撤回：取消即回到私密，发布后仍可改范围或删除。\n\n• 对应画布模块：VP（分享是选项）、CR（公开范围自主）、KA（作品与片段讨论组织）。",
        rw - 40,
        size=13,
        line_h=21.5,
        fill=TOKENS["ink"],
    )
    parts.append(s4_m)

    parts.append(footer)
    return "\n".join(parts)


def build_s05() -> str:
    w, h = 1920, 1080
    header, footer = page_chrome(
        w,
        h,
        badge="S5 · B → A OPTIONAL",
        title="S5 关键交互场景：将有启发的讨论收藏回个人收藏室（B → A 自愿连接）",
        subtitle="区分「讨论」与「片段」类型｜按需登录｜原讨论删除/隐藏后不续展完整原文，仅留用户批注与失效态",
        footer_left="设计方案示意（非已上线产品）｜P0 已确定产品设计能力，实际使用意愿和价值仍是待验证的 HYPOTHESIS",
        badge_bg=TOKENS["purple_bg"],
        badge_fg=TOKENS["purple"],
    )
    parts = [header]

    pw, ph = 390, 816
    py = 148
    p1x, p2x, p3x = 44, 484, 924
    rx, rw = 1368, 508

    # Phone 1: Community Reply + On-demand Login Gate
    parts.append(phone_frame(p1x, py, pw, ph, "STEP 1", "在讨论串点击「收藏讨论」", TOKENS["teal"], TOKENS["teal_bg"], app_bar="Echo · EP.18 讨论串"))
    y0 = py + 96
    parts.append(card(p1x + 22, y0, pw - 44, 212, fill="#FFFFFF", stroke=TOKENS["teal"], stroke_w=1.8, rx=12, shadow=True))
    parts.append(text_el(p1x + 36, y0 + 28, "原作者：小苏 [示例] · 回复于 EP.18 · 24:15", size=12.5, fill=TOKENS["teal"], weight="700"))
    r1t, _ = wrapped_text(p1x + 36, y0 + 58, "我们那边的庙会是反过来，平时没人去，过年返乡才想起，情绪价值大于日常实用。", pw - 72, size=14, line_h=21, fill=TOKENS["ink"])
    parts.append(r1t)
    parts.append(f'<line x1="{p1x+36}" y1="{y0+142}" x2="{p1x+pw-36}" y2="{y0+142}" stroke="{TOKENS["border"]}" stroke-width="1" />')
    # Highlighted bookmark button
    parts.append(card(p1x + 196, y0 + 156, 156, 38, fill=TOKENS["purple_soft"], stroke=TOKENS["purple"], stroke_w=1.8, rx=8, shadow=False))
    parts.append(icon_bookmark(p1x + 216, y0 + 175, TOKENS["purple"], 0.9))
    parts.append(text_el(p1x + 232, y0 + 180, "收藏这条讨论", size=12.5, fill=TOKENS["purple"], weight="700"))
    parts.append(text_el(p1x + 36, y0 + 180, "回复", size=12.5, fill=TOKENS["ink_muted"]))

    # On-demand login sheet
    ly1 = y0 + 244
    parts.append(card(p1x + 22, ly1, pw - 44, 210, fill=TOKENS["bg_warm"], stroke=TOKENS["ink"], stroke_w=1.5, rx=14, shadow=True))
    p_lg, _ = pill(p1x + 36, ly1 + 16, "按需登录触发点（仅收藏/回复时）", TOKENS["gold_bg"], TOKENS["gold"], size=11.5, px=10, h=22)
    parts.append(p_lg)
    parts.append(text_el(p1x + 36, ly1 + 62, "登录后可将讨论存入个人收藏室", size=14.5, fill=TOKENS["ink"], weight="700"))
    lg_t, _ = wrapped_text(p1x + 36, ly1 + 88, "游客浏览无需登录；点击收藏涉及写入个人库，此时轻量引导登录，登录完成后直接回到收藏卡。", pw - 72, size=12, line_h=18, fill=TOKENS["ink_soft"])
    parts.append(lg_t)
    parts.append(card(p1x + 36, ly1 + 148, pw - 72, 42, fill=TOKENS["ink"], stroke=TOKENS["ink"], stroke_w=1.2, rx=8, shadow=False))
    parts.append(text_el(p1x + pw / 2, ly1 + 174, "一键登录并继续收藏", size=13.5, fill="#FFFFFF", weight="700", anchor="middle"))

    parts.append(card(p1x + 22, ly1 + 234, pw - 44, 100, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p1x + 36, ly1 + 260, "示例情景回放（故事三：小林收藏小苏回复）", size=12.5, fill=TOKENS["teal"], weight="700"))
    s5_n, _ = wrapped_text(p1x + 36, ly1 + 282, "小林收到小苏回复通知后点开阅读，主动将其收藏回个人收藏室；若未登录则在此处按需触发登录。", pw - 72, size=11.8, line_h=17, fill=TOKENS["ink_soft"])
    parts.append(s5_n)

    # Arrow 1 -> 2
    parts.append(f'<line x1="{p1x+pw+6}" y1="{py+420}" x2="{p2x-8}" y2="{py+420}" stroke="{TOKENS["purple"]}" stroke-width="2.8" marker-end="url(#arr-purple)" />')

    # Phone 2: Discussion Bookmark Card
    parts.append(phone_frame(p2x, py, pw, ph, "STEP 2–3", "讨论收藏卡 · 保留来源关联", TOKENS["purple"], TOKENS["purple_bg"], app_bar="Echo · 收藏讨论卡"))
    y0 = py + 96
    parts.append(card(p2x + 22, y0, pw - 44, 244, fill=TOKENS["purple_soft"], stroke=TOKENS["purple"], stroke_w=1.5, rx=12, shadow=False))
    p_tp, _ = pill(p2x + 36, y0 + 14, "类型：讨论（与普通片段区分）", TOKENS["purple"], "#FFFFFF", size=11.5, px=10, h=22)
    parts.append(p_tp)
    parts.append(text_el(p2x + 36, y0 + 58, "原作者：小苏 [示例]（可匿名）｜收藏者：小林", size=12.5, fill=TOKENS["ink_soft"], weight="600"))
    d_q, _ = wrapped_text(p2x + 36, y0 + 84, "“我们那边的庙会是反过来，平时没人去，过年返乡才想起，情绪价值大于日常实用。”", pw - 72, size=13.5, line_h=20, fill=TOKENS["ink"], weight="600")
    parts.append(d_q)
    parts.append(card(p2x + 36, y0 + 162, pw - 72, 62, fill="#FFFFFF", stroke=TOKENS["border"], stroke_w=1, rx=8, shadow=False))
    parts.append(text_el(p2x + 48, y0 + 186, "所属作品：EP.18 日常民俗与当代生活", size=12, fill=TOKENS["ink"], weight="600"))
    parts.append(text_el(p2x + 48, y0 + 208, "片段 24:15 · 保留原讨论入口链接", size=11.5, fill=TOKENS["purple"], font="mono"))

    # Optional personal annotation
    ny2 = y0 + 266
    parts.append(text_el(p2x + 24, ny2, "写一句「为什么存它」（可选批注）", size=12.5, fill=TOKENS["ink_soft"], weight="700"))
    parts.append(card(p2x + 22, ny2 + 14, pw - 44, 118, fill="#FFFFFF", stroke=TOKENS["purple"], stroke_w=1.8, rx=12, shadow=False))
    parts.append(text_el(p2x + 36, ny2 + 48, "不同地区对庙会的体验差异，补足我之前的观察。", size=14.5, fill=TOKENS["ink"], weight="600"))
    parts.append(text_el(p2x + 36, ny2 + 104, "批注仅自己可见，归属个人收藏室", size=11.5, fill=TOKENS["ink_muted"]))

    parts.append(card(p2x + 22, ny2 + 154, pw - 44, 50, fill=TOKENS["purple"], stroke=TOKENS["purple"], stroke_w=1.4, rx=12, shadow=True))
    parts.append(text_el(p2x + pw / 2, ny2 + 185, "存入个人收藏室（标记为「讨论」）", size=14.5, fill="#FFFFFF", weight="700", anchor="middle"))

    parts.append(card(p2x + 22, ny2 + 224, pw - 44, 88, fill=TOKENS["bg_warm"], stroke=TOKENS["border"], stroke_w=1, rx=10, shadow=False))
    parts.append(text_el(p2x + 36, ny2 + 250, "不抄录全文副本原则", size=12.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p2x + 36, ny2 + 274, "保存的是讨论来源关联与上下文入口，尊重原作者", size=11.8, fill=TOKENS["ink_soft"]))
    parts.append(text_el(p2x + 36, ny2 + 294, "后续的删除或隐藏权利。", size=11.8, fill=TOKENS["ink_soft"]))

    # Arrow 2 -> 3
    parts.append(f'<line x1="{p2x+pw+6}" y1="{py+420}" x2="{p3x-8}" y2="{py+420}" stroke="{TOKENS["purple"]}" stroke-width="2.8" marker-end="url(#arr-purple)" />')

    # Phone 3: Vault View (Distinguished Type + Deleted Original State)
    parts.append(phone_frame(p3x, py, pw, ph, "STEP 4 + 异常", "收藏室区分展示 & 原帖删除态", TOKENS["coral"], TOKENS["coral_bg"], app_bar="Echo · 收藏室（正常 vs 已删除）"))
    y0 = py + 96
    # Normal Discussion Item in Vault
    parts.append(text_el(p3x + 24, y0 + 12, "正常态：与「片段」类型清晰区分", size=12.5, fill=TOKENS["ink_soft"], weight="700"))
    parts.append(card(p3x + 22, y0 + 24, pw - 44, 178, fill="#FFFFFF", stroke=TOKENS["purple"], stroke_w=1.5, rx=12, shadow=True))
    p_d, dw = pill(p3x + 36, y0 + 38, "讨论", TOKENS["purple_bg"], TOKENS["purple"], size=11.5, px=10, h=22)
    p_vs, _ = pill(p3x + 46 + dw, y0 + 38, "区别于「片段」", TOKENS["bg_warm"], TOKENS["ink_muted"], size=11, px=9, h=22)
    parts.append(p_d)
    parts.append(p_vs)
    parts.append(text_el(p3x + 36, y0 + 84, "小林批注：不同地区对庙会的体验差异…", size=13.5, fill=TOKENS["ink"], weight="700"))
    parts.append(text_el(p3x + 36, y0 + 112, "原作者：小苏 · EP.18 · 24:15 [示例]", size=12, fill=TOKENS["ink_soft"]))
    parts.append(text_el(p3x + 36, y0 + 140, "“我们那边的庙会是反过来，平时没人去…”", size=12, fill=TOKENS["ink_muted"]))
    parts.append(text_el(p3x + 36, y0 + 176, "↗ 回到原讨论上下文", size=12, fill=TOKENS["purple"], weight="600"))

    # CRITICAL: Deleted / Hidden Original Discussion State
    dy3 = y0 + 226
    parts.append(text_el(p3x + 24, dy3 + 12, "异常态：原作者（小苏）删除或隐藏讨论后", size=12.5, fill=TOKENS["coral"], weight="700"))
    parts.append(card(p3x + 22, dy3 + 24, pw - 44, 274, fill="#FFFFFF", stroke=TOKENS["coral"], stroke_w=2.0, rx=12, shadow=True))
    p_del, _ = pill(p3x + 36, dy3 + 38, "讨论 · 来源已失效", TOKENS["coral_bg"], TOKENS["coral"], size=11.5, px=10, h=22)
    parts.append(p_del)

    # Grayed deleted box — NO ORIGINAL TEXT SHOWN
    parts.append(card(p3x + 36, dy3 + 74, pw - 72, 74, fill=TOKENS["bg_warm"], stroke=TOKENS["coral"], stroke_w=1.2, rx=8, shadow=False, dash="5,3"))
    parts.append(icon_warning(p3x + 56, dy3 + 104, TOKENS["coral"], 0.95))
    parts.append(text_el(p3x + 74, dy3 + 108, "原内容已删除", size=13.5, fill=TOKENS["coral"], weight="700"))
    parts.append(text_el(p3x + 50, dy3 + 132, "原讨论已被作者删除或隐藏，不再展示完整原文", size=11.5, fill=TOKENS["ink_muted"]))

    # Intact user note
    parts.append(card(p3x + 36, dy3 + 162, pw - 72, 66, fill=TOKENS["indigo_soft"], stroke=TOKENS["indigo"], stroke_w=1.1, rx=8, shadow=False))
    parts.append(text_el(p3x + 48, dy3 + 184, "保留收藏者（小林）的批注（不静默消失）：", size=11.5, fill=TOKENS["indigo"], weight="700"))
    parts.append(text_el(p3x + 48, dy3 + 208, "不同地区对庙会的体验差异，补足我之前的观察。", size=13, fill=TOKENS["ink"], weight="600"))

    parts.append(text_el(p3x + 36, dy3 + 260, "提供操作：编辑我的批注    |    删除这条收藏", size=12, fill=TOKENS["coral"], weight="600"))

    parts.append(card(p3x + 22, dy3 + 318, pw - 44, 62, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(p3x + 36, dy3 + 344, "M1 审阅硬约束", size=12, fill=TOKENS["coral"], weight="700"))
    parts.append(text_el(p3x + 36, dy3 + 366, "原讨论删除或隐藏后停止展示完整原文。", size=11.8, fill=TOKENS["ink"]))

    # Right Panel: Capability Boundary & Hypothesis
    parts.append(right_spec_box(rx, py + 36, rw, 356, "为什么原帖删除后不能续展原文？", TOKENS["coral"], TOKENS["coral_bg"]))
    s5_r1, _ = wrapped_text(
        rx + 20,
        py + 96,
        "• 隐私与撤回权对等：社区作者拥有撤回和删除自己发言的权利。如果他人收藏后仍保留完整原文副本，作者的删除权将被架空。\n\n• 正确处理方式（三件事同时做到）：\n  1) 不静默消失：明确告知「原内容已删除」；\n  2) 停止展示被删除的完整原文；\n  3) 完整保留收藏者自己写的批注与来源失效状态，并提供「删除这条收藏」入口。",
        rw - 40,
        size=13,
        line_h=21.5,
        fill=TOKENS["ink"],
    )
    parts.append(s5_r1)

    parts.append(right_spec_box(rx, py + 416, rw, 400, "画布映射与 P0 范围 / 假设定性", TOKENS["gold"], TOKENS["gold_bg"]))
    s5_r2, _ = wrapped_text(
        rx + 20,
        py + 476,
        "• 对应画布模块：VP（讨论回流）、CR（数据归属与边界）、\n  KR（讨论关联）、RS（收藏讨论属于基础免费功能）。\n\n• P0 冻结范围（依 phase-1-acceptance.md）：\n  「收藏讨论」属于 P0 已确定的产品设计能力。\n\n• 证据定性（HYPOTHESIS）：\n  M2 客户洞察尚无真实行为证据，其实际使用意愿与价值仍是待验证假设，需通过原型观察「讨论收藏率」。",
        rw - 40,
        size=13,
        line_h=21.5,
        fill=TOKENS["ink"],
    )
    parts.append(s5_r2)

    parts.append(footer)
    return "\n".join(parts)


def build_s06() -> str:
    w, h = 1920, 1080
    header, footer = page_chrome(
        w,
        h,
        badge="S6 · PRIVACY & SUPPORT",
        title="S6 关键交互场景：隐私控制、数据导出与售后处理（双空间保障）",
        subtitle="三档公开范围｜基础导出免费 vs 批量导出属会员候选｜删除不默认联动｜一级举报与失效重绑",
        footer_left="设计方案示意（非已上线产品）｜不虚构具体审核 SLA 时限、退款政策或会员价格；基础导出、隐私控制与举报均免费",
        badge_bg=TOKENS["coral_bg"],
        badge_fg=TOKENS["coral"],
    )
    parts = [header]

    # 2x2 crisp product governance grid + bottom summary bar
    gx1, gx2 = 44, 976
    gy1, gy2 = 132, 524
    gw, gh = 900, 372

    # Card 1: Visibility Management (Top-Left)
    parts.append(card(gx1, gy1, gw, gh, fill="#FFFFFF", stroke=TOKENS["indigo"], stroke_w=1.8, rx=16, shadow=True))
    p1, _ = pill(gx1 + 22, gy1 + 18, "01 · 三档公开范围管理（CR 客户关系）", TOKENS["indigo_bg"], TOKENS["indigo"], size=13, px=12, h=26)
    parts.append(p1)
    parts.append(icon_lock(gx1 + gw - 30, gy1 + 31, TOKENS["indigo"], 1.05))
    parts.append(text_el(gx1 + 22, gy1 + 74, "每条个人记录与每条社区讨论均独立可控，随时可调", size=14.5, fill=TOKENS["ink"], weight="700"))

    tiers = [
        ("仅自己可见（默认）", "所有新建收藏记录的默认状态；不公开、不入社区、不计入任何公开计数。", TOKENS["indigo_soft"], TOKENS["indigo"], True),
        ("仅链接可见", "仅持有专属链接的朋友或小群成员可阅读，不在作品页公开列表展示。", TOKENS["purple_soft"], TOKENS["purple"], False),
        ("所有可浏览该作品的人", "挂载至作品页与具体片段下；仅在用户当次显式勾选后生效。", TOKENS["teal_soft"], TOKENS["teal"], False),
    ]
    for i, (tt, td, tbg, tfg, is_def) in enumerate(tiers):
        ty = gy1 + 92 + i * 74
        parts.append(card(gx1 + 22, ty, gw - 44, 62, fill=tbg, stroke=tfg, stroke_w=1.6 if is_def else 1.2, rx=10, shadow=False))
        parts.append(text_el(gx1 + 40, ty + 26, tt, size=14, fill=tfg, weight="700"))
        parts.append(text_el(gx1 + 40, ty + 48, td, size=12, fill=TOKENS["ink_soft"]))
    parts.append(text_el(gx1 + 22, gy1 + 344, "硬规则：分享到社区时公开范围由用户当次显式选择，不预选、不继承历史设置。", size=12.5, fill=TOKENS["coral"], weight="700"))

    # Card 2: Export & Membership Boundary (Top-Right)
    parts.append(card(gx2, gy1, gw, gh, fill="#FFFFFF", stroke=TOKENS["teal"], stroke_w=1.8, rx=16, shadow=True))
    p2, _ = pill(gx2 + 22, gy1 + 18, "02 · 数据导出与免费/会员边界（RS 收入来源）", TOKENS["teal_bg"], TOKENS["teal"], size=13, px=12, h=26)
    parts.append(p2)
    parts.append(text_el(gx2 + 22, gy1 + 74, "不设门槛、不用数据绑架用户；清晰区分免费与候选会员权益", size=14.5, fill=TOKENS["ink"], weight="700"))

    # Left half: Free basic export
    parts.append(card(gx2 + 22, gy1 + 94, 416, 166, fill=TOKENS["teal_soft"], stroke=TOKENS["teal"], stroke_w=1.5, rx=12, shadow=False))
    pf, _ = pill(gx2 + 38, gy1 + 108, "基础导出 · 免费", TOKENS["teal"], "#FFFFFF", size=12, px=10, h=24)
    parts.append(pf)
    f_t, _ = wrapped_text(gx2 + 38, gy1 + 154, "• 一键导出 Markdown (.md) 或 HTML (.html)\n• 导出字段包含：个人随记正文、出处链接与锚点、保存时间\n• 随时可带走个人思考记录", 384, size=12.5, line_h=21, fill=TOKENS["ink"])
    parts.append(f_t)

    # Right half: Optional membership candidate
    parts.append(card(gx2 + 462, gy1 + 94, 416, 166, fill=TOKENS["gold_bg"], stroke=TOKENS["gold"], stroke_w=1.5, rx=12, shadow=False))
    pm, _ = pill(gx2 + 478, gy1 + 108, "批量导出 · 个人会员候选权益", TOKENS["gold"], "#FFFFFF", size=12, px=10, h=24)
    parts.append(pm)
    m_t, _ = wrapped_text(gx2 + 478, gy1 + 154, "• 适用场景：批量导出、增强跨设备同步、高级跨来源检索、更大归档空间\n• 边界声明：不预设会员价格、不编造转化率或\n  付费意愿（HYPOTHESIS）", 384, size=12.5, line_h=21, fill=TOKENS["ink"])
    parts.append(m_t)

    # Export failure fallback
    parts.append(card(gx2 + 22, gy1 + 276, gw - 44, 76, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=10, shadow=False))
    parts.append(text_el(gx2 + 38, gy1 + 302, "导出失败降级保护：", size=13, fill=TOKENS["coral"], weight="700"))
    parts.append(text_el(gx2 + 170, gy1 + 302, "提供「重试导出」与「分批导出」入口，导出失败时保留个人随记与出处。", size=12.5, fill=TOKENS["ink_soft"]))
    parts.append(text_el(gx2 + 38, gy1 + 330, "依据：U08 提到新工具必须比截图更省事，无障碍导出是用户建立信任的前提之一（INFERENCE）。", size=12, fill=TOKENS["ink_muted"]))

    # Card 3: Delete Confirmation (Bottom-Left)
    parts.append(card(gx1, gy2, gw, gh, fill="#FFFFFF", stroke=TOKENS["coral"], stroke_w=1.8, rx=16, shadow=True))
    p3, _ = pill(gx1 + 22, gy2 + 18, "03 · 删除二次确认与独立处理（CR 隐私保障）", TOKENS["coral_bg"], TOKENS["coral"], size=13, px=12, h=26)
    parts.append(p3)
    parts.append(text_el(gx1 + 22, gy2 + 74, "个人记录与社区公开发言默认分开处理，防止误删或隐蔽残留", size=14.5, fill=TOKENS["ink"], weight="700"))

    # Modal wireframe inside Card 3
    parts.append(card(gx1 + 28, gy2 + 94, 520, 254, fill=TOKENS["bg_warm"], stroke=TOKENS["ink"], stroke_w=1.6, rx=14, shadow=True))
    parts.append(text_el(gx1 + 48, gy2 + 128, "确认删除这条个人收藏记录？", size=15.5, fill=TOKENS["ink"], weight="700"))
    dt, _ = wrapped_text(gx1 + 48, gy2 + 156, "该记录曾被分享至 EP.18 · 24:15 社区讨论。默认仅删除个人收藏室中的记录，不自动联动删除社区已发布内容。", 480, size=12.5, line_h=19, fill=TOKENS["ink_soft"])
    parts.append(dt)
    # Unchecked checkbox
    parts.append(card(gx1 + 48, gy2 + 218, 480, 44, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.3, rx=8, shadow=False))
    parts.append(f'<rect x="{gx1+62}" y="{gy2+231}" width="18" height="18" rx="4" fill="#FFFFFF" stroke="{TOKENS["coral"]}" stroke-width="1.8" />')
    parts.append(text_el(gx1 + 90, gy2 + 245, "同时删除已分享到社区的帖子（默认未勾选）", size=12.5, fill=TOKENS["ink"], weight="600"))
    # Modal buttons
    parts.append(card(gx1 + 48, gy2 + 280, 228, 44, fill="#FFFFFF", stroke=TOKENS["border_strong"], stroke_w=1.3, rx=8, shadow=False))
    parts.append(text_el(gx1 + 162, gy2 + 307, "取消", size=13.5, fill=TOKENS["ink_soft"], weight="600", anchor="middle"))
    parts.append(card(gx1 + 296, gy2 + 280, 232, 44, fill=TOKENS["coral"], stroke=TOKENS["coral"], stroke_w=1.3, rx=8, shadow=False))
    parts.append(text_el(gx1 + 412, gy2 + 307, "确认删除个人记录", size=13.5, fill="#FFFFFF", weight="700", anchor="middle"))

    # Right explanation inside Card 3
    c3_r, _ = wrapped_text(
        gx1 + 572,
        gy2 + 114,
        "• 为什么默认分开处理？\n  避免用户清理本地记录时意外抹掉正在进行的社区对话，同时把选择权明确交还给用户。\n\n• 社区侧删除同步规则：\n  若用户勾选或单独删除社区帖子，原讨论删除后停止展示原文，他人收藏室显示「原内容已删除」（与 S5 闭环）。\n\n• 不虚构「30天回收站恢复」等未确认承诺。",
        304,
        size=12.5,
        line_h=20,
        fill=TOKENS["ink_soft"],
    )
    parts.append(c3_r)

    # Card 4: 1st-Level Report & Broken Link Rebind (Bottom-Right)
    parts.append(card(gx2, gy2, gw, gh, fill="#FFFFFF", stroke=TOKENS["gold"], stroke_w=1.8, rx=16, shadow=True))
    p4, _ = pill(gx2 + 22, gy2 + 18, "04 · 一级举报反馈与失效链接重绑（KA / C$ 售后与治理）", TOKENS["gold_bg"], TOKENS["gold"], size=13, px=12, h=26)
    parts.append(p4)

    # Top half: Report flow
    parts.append(card(gx2 + 22, gy2 + 64, gw - 44, 134, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.2, rx=12, shadow=False))
    parts.append(text_el(gx2 + 38, gy2 + 90, "社区举报与反馈流程（免费基础治理）", size=13.5, fill=TOKENS["ink"], weight="700"))
    steps_r = [
        ("1. 内容一级菜单", "每条讨论直接可见「举报」"),
        ("2. 提交原因", "广告 / 争吵 / 侵权等"),
        ("3. 站内通知反馈", "透明告知当前处理结果"),
        ("4. 超时人工升级", "无人处理时升级人工队列"),
    ]
    for i, (st, sd) in enumerate(steps_r):
        sx = gx2 + 38 + i * 208
        parts.append(card(sx, gy2 + 106, 190, 74, fill="#FFFFFF", stroke=TOKENS["gold"] if i == 3 else TOKENS["border_strong"], stroke_w=1.3, rx=8, shadow=False))
        parts.append(text_el(sx + 12, gy2 + 132, st, size=12.5, fill=TOKENS["ink"], weight="700"))
        parts.append(text_el(sx + 12, gy2 + 156, sd, size=11.5, fill=TOKENS["ink_muted"]))
        if i < 3:
            parts.append(f'<line x1="{sx+192}" y1="{gy2+143}" x2="{sx+205}" y2="{gy2+143}" stroke="{TOKENS["ink_muted"]}" stroke-width="1.8" marker-end="url(#arr-ink)" />')

    # Bottom half: Broken link maintenance
    parts.append(card(gx2 + 22, gy2 + 214, gw - 44, 134, fill=TOKENS["coral_soft"], stroke=TOKENS["coral"], stroke_w=1.3, rx=12, shadow=False))
    parts.append(icon_warning(gx2 + 46, gy2 + 244, TOKENS["coral"], 1.0))
    parts.append(text_el(gx2 + 64, gy2 + 249, "外部来源链接失效维护（路径 A 售后核心）", size=13.5, fill=TOKENS["coral"], weight="700"))
    parts.append(text_el(gx2 + 38, gy2 + 278, "记录详情显式标出「链接可能已失效」，提供两个低成本修复动作：", size=12.5, fill=TOKENS["ink_soft"]))
    parts.append(card(gx2 + 38, gy2 + 292, 220, 40, fill="#FFFFFF", stroke=TOKENS["coral"], stroke_w=1.4, rx=8, shadow=False))
    parts.append(text_el(gx2 + 148, gy2 + 317, "重新绑定有效原链接", size=12.5, fill=TOKENS["coral"], weight="700", anchor="middle"))
    parts.append(card(gx2 + 274, gy2 + 292, 220, 40, fill="#FFFFFF", stroke=TOKENS["ink_muted"], stroke_w=1.3, rx=8, shadow=False))
    parts.append(text_el(gx2 + 384, gy2 + 317, "保留本地来源快照", size=12.5, fill=TOKENS["ink_soft"], weight="600", anchor="middle"))
    parts.append(text_el(gx2 + 514, gy2 + 317, "审核与人工支持计入成本结构（C$），不虚构 SLA 时限", size=11.8, fill=TOKENS["ink_muted"]))

    # Bottom concise note bar
    parts.append(card(44, 916, 1832, 96, fill=TOKENS["bg_warm"], stroke=TOKENS["border_strong"], stroke_w=1.3, rx=12, shadow=False))
    parts.append(text_el(68, 946, "S6 证据边界与诚实声明", size=14.5, fill=TOKENS["ink"], weight="700"))
    b6, _ = wrapped_text(
        68,
        968,
        "1) 画布 v1.0 明确：基础检索、基本导出、隐私控制和举报均不收费；批量导出归属候选个人会员。2) 举报超时升级人工队列属于运营成本项（C$），本图不虚构「24小时必回」等未验证服务时限承诺，也不编造会员退款或数据恢复条款。",
        1784,
        size=12.8,
        line_h=19.5,
        fill=TOKENS["ink_soft"],
    )
    parts.append(b6)

    parts.append(footer)
    return "\n".join(parts)


def main() -> None:
    save_svg_and_png("s01-fragment-capture", build_s01(), 1920)
    save_svg_and_png("s02-search-and-revisit", build_s02(), 1920)
    save_svg_and_png("s03-community-browse", build_s03(), 1920)
    save_svg_and_png("s04-share-to-community", build_s04(), 1920)
    save_svg_and_png("s05-save-discussion", build_s05(), 1920)
    save_svg_and_png("s06-privacy-and-support", build_s06(), 1920)


if __name__ == "__main__":
    main()
