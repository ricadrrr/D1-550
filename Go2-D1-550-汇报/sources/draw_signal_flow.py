#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""信号流图 v2：下行两条链（本体 / 臂），上行走两条侧边通道；无雷达。"""

import os

MODE = os.environ.get("FIG_MODE", "standalone")
OUT = os.environ.get("FIG_OUT", "temp/figs")
FONT = ("PingFang SC, Hiragino Sans GB, Noto Sans SC, Source Han Sans SC, "
        "Microsoft YaHei, WenQuanYi Micro Hei, sans-serif")

W, H = 1520, 1000
BODY, ARM, UP, NEUT = "#2c5c8a", "#b06a1f", "#2f7d63", "#3d4854"
INK, INK2, INK3 = "#16202b", "#55616e", "#8b95a1"

problems = []


def tw(text, size):
    """粗略文字宽度：CJK 1.0em，其它 0.56em"""
    return sum(size if ord(ch) > 0x2E80 else size * 0.56 for ch in text)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def node(x, y, w, h, title, subs=(), color=NEUT, dashed=False, tsize=16.5):
    dash = ' stroke-dasharray="6 4"' if dashed else ''
    if tw(title, tsize) > w - 30:
        problems.append(f"node title overflow: {title} ({tw(title, tsize):.0f} > {w - 30})")
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#ffffff" stroke="{color}" '
         f'stroke-width="1.9"{dash}/>',
         f'<text x="{x + 16}" y="{y + 28}" font-family="{FONT}" font-size="{tsize}" font-weight="600" '
         f'fill="{color}">{esc(title)}</text>']
    for i, line in enumerate(subs):
        if tw(line, 12.5) > w - 28:
            problems.append(f"node sub overflow: {line}")
        o.append(f'<text x="{x + 16}" y="{y + 50 + i * 19}" font-family="{FONT}" font-size="12.5" '
                 f'fill="{INK2}">{esc(line)}</text>')
    return o


def arrow(pts, color, width=2.3):
    d = " ".join(("M" if i == 0 else "L") + f" {p[0]} {p[1]}" for i, p in enumerate(pts))
    return [f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'marker-end="url(#a{color[1:]})" stroke-linejoin="round" stroke-linecap="round"/>']


def seg(pts, color, width=2.3):
    d = " ".join(("M" if i == 0 else "L") + f" {p[0]} {p[1]}" for i, p in enumerate(pts))
    return [f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round"/>']


def lab(x, y, lines, color, anchor="start", size=12, limit=None, weight="500"):
    o = []
    for i, line in enumerate(lines):
        if limit is not None and tw(line, size) > limit:
            problems.append(f"label overflow: {line} ({tw(line, size):.0f} > {limit})")
        o.append(f'<text x="{x}" y="{y + i * 19}" font-family="{FONT}" font-size="{size}" fill="{color}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{esc(line)}</text>')
    return o


s = []
if MODE == "html":
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" '
             f'preserveAspectRatio="xMidYMid meet" role="img" aria-label="控制信号流图" '
             f'style="display:block;height:auto;font-family:{FONT}">')
else:
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
             f'style="font-family:{FONT}">')
s.append('<title>控制信号流：本体与机械臂下行链 + 状态上行</title>')
s.append('<desc>控制器下发本体与机械臂指令，关节状态与相机图像沿两侧上行通道返回控制器</desc>')
s.append('<defs>' + "".join(
    f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" '
    f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{c}"/></marker>'
    for c in (BODY, ARM, UP)) + '</defs>')
if MODE != "html":
    s.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')

# ---------------- 标题
s.append(f'<text x="40" y="50" font-family="{FONT}" font-size="26" font-weight="700" fill="{INK}">'
         '控制信号流 · 本体与机械臂</text>')
s.append(f'<text x="40" y="80" font-family="{FONT}" font-size="14.5" fill="{INK2}">'
         '中间两条下行链（蓝 = 本体，橙 = 机械臂），两侧为上行观测通道（绿）　·　箭头旁标注 = 信号形式 / 频率 / DDS 话题</text>')

# ---------------- 控制器
s.append(f'<rect x="40" y="104" width="1400" height="82" rx="12" fill="#f4f6f9" stroke="{NEUT}" stroke-width="2"/>')
s.append(f'<text x="64" y="138" font-family="{FONT}" font-size="19" font-weight="700" fill="{INK}">'
         '控制器 · 我们的程序（跑在 Orin NX 16GB 上）</text>')
s.append(f'<text x="64" y="165" font-family="{FONT}" font-size="13.5" fill="{INK2}">'
         '所有观测在此汇聚、所有指令由此下发；控制器内部结构本节不展开</text>')

# ---------------- 本体下行
BX, BW, BXC = 280, 400, 370
s.append(f'<text x="280" y="228" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{BODY}">本体 · 下行</text>')
rows_b = [(252, "规划算法（本体轨迹）", ["全局路径 / 速度指令 · Nav 或自写"]),
          (388, "轨迹跟踪控制", ["把期望轨迹转成当前时刻的跟踪目标"]),
          (524, "RL 策略（walk-these-ways）", ["策略网络 · dt = 0.02 s，即 50 Hz"]),
          (660, "DCU 运动控制板", ["关节级闭环：q/dq/τ 目标 → 驱动电流"]),
          (796, "12× 关节电机", ["4 腿 × 3 · 每腿 CAN 从站"])]
for y, t, sub in rows_b:
    s += node(BX, y, BW, 76, t, sub, BODY)

s += arrow([(BXC, 186), (BXC, 252)], BODY)
s += lab(BXC + 16, 224, ["任务目标（事件触发）"], BODY, limit=294)
for (y0, _, _), (y1, _, _) in zip(rows_b, rows_b[1:]):
    s += arrow([(BXC, y0 + 76), (BXC, y1)], BODY)
s += lab(BXC + 16, 356, ["期望轨迹：位置 / 速度 / 偏航"], BODY, limit=294)
s += lab(BXC + 16, 492, ["跟踪指令 · 50 Hz"], BODY, limit=294)
s += lab(BXC + 16, 622, ["rt/lowcmd · 500 Hz（实测 496 Hz）"], BODY, limit=294)
s += lab(BXC + 16, 643, ["q, dq, τ, kp, kd + mode/level"], BODY, limit=294, size=11.5)
s += lab(BXC + 16, 758, ["CAN 帧 · 500 Hz"], BODY, limit=294)
s += lab(BXC + 16, 779, ["关节电流 / 位置闭环"], BODY, limit=294, size=11.5)

# ---------------- 臂下行
AX, AW, AXC = 740, 400, 830
s.append(f'<text x="740" y="228" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{ARM}">机械臂 · 下行</text>')
rows_a = [(252, "机械臂轨迹规划", ["抓取位姿 / 接近-抓取-撤离"]),
          (388, "IK 逆运动学", ["末端位姿 → 7 个关节角"]),
          (524, "臂控制器（Amlogic S905X3）", ["marm_communication · 只认 JSON"]),
          (660, "7× 总线舵机（J0–J6）", ["FashionStar · USART 115200"])]
for y, t, sub in rows_a:
    s += node(AX, y, AW, 76, t, sub, ARM)

s += arrow([(AXC, 186), (AXC, 252)], ARM)
s += lab(AXC + 16, 224, ["抓取目标（事件触发）"], ARM, limit=294)
for (y0, _, _), (y1, _, _) in zip(rows_a, rows_a[1:]):
    s += arrow([(AXC, y0 + 76), (AXC, y1)], ARM)
s += lab(AXC + 16, 356, ["末端轨迹（笛卡尔）· 50 Hz"], ARM, limit=294)
s += lab(AXC + 16, 492, ["rt/arm_Command · ≤10 Hz"], ARM, limit=294)
s += lab(AXC + 16, 513, ["JSON：funcode + angle0..6"], ARM, limit=294, size=11.5)
s += lab(AXC + 16, 622, ["USART 帧 · 10 Hz"], ARM, limit=294)
s += lab(AXC + 16, 643, ["位置指令 + 舵机侧插值"], ARM, limit=294, size=11.5)

# ---------------- 上行通道（左：本体状态；右：机械臂状态）
LX, RX = 190, 1230
s += arrow([(LX, 880), (LX, 188)], UP, 3)
s += arrow([(RX, 880), (RX, 188)], UP, 3)
s.append(f'<text x="{LX - 10}" y="214" font-family="{FONT}" font-size="13" font-weight="700" fill="{UP}" '
         f'text-anchor="end">上行</text>')
s.append(f'<text x="{RX + 12}" y="214" font-family="{FONT}" font-size="13" font-weight="700" fill="{UP}">上行</text>')

# 关节电机 → 左通道
s += seg([(BX, 848), (LX, 848)], UP, 2.3)
s.append(f'<circle cx="{LX}" cy="848" r="4.2" fill="{UP}"/>')
s += lab(40, 806, ["rt/lowstate · 500 Hz", "关节 / IMU / 足端力"], UP, limit=140, size=11.5)

# 前视相机 → 左通道
s += node(40, 654, 132, 84, "前视相机", ["1080p · 14 fps", "拉取式"], UP, dashed=True, tsize=15)
s += seg([(172, 700), (LX, 700)], UP, 2.3)
s.append(f'<circle cx="{LX}" cy="700" r="4.2" fill="{UP}"/>')

# 舵机 → 右通道
s += seg([(AX + AW, 690), (RX, 690)], UP, 2.3)
s.append(f'<circle cx="{RX}" cy="690" r="4.2" fill="{UP}"/>')
s += lab(RX + 12, 648, ["current_servo_angle", "10 Hz · 7 舵机角度"], UP, limit=176, size=11.5)

# 臂端相机 → 右通道
s += node(1250, 720, 176, 84, "臂端相机", ["USB · 待接线"], UP, dashed=True, tsize=15)
s += seg([(1250, 762), (RX, 762)], UP, 2.3)
s.append(f'<circle cx="{RX}" cy="762" r="4.2" fill="{UP}"/>')

# ---------------- 图例
LY = 924
s.append(f'<line x1="60" y1="{LY}" x2="112" y2="{LY}" stroke="{BODY}" stroke-width="2.8"/>')
s.append(f'<text x="124" y="{LY + 5}" font-family="{FONT}" font-size="13.5" fill="{INK2}">本体控制（下行）</text>')
s.append(f'<line x1="300" y1="{LY}" x2="352" y2="{LY}" stroke="{ARM}" stroke-width="2.8"/>')
s.append(f'<text x="364" y="{LY + 5}" font-family="{FONT}" font-size="13.5" fill="{INK2}">机械臂控制（下行）</text>')
s.append(f'<line x1="540" y1="{LY}" x2="592" y2="{LY}" stroke="{UP}" stroke-width="3.2"/>')
s.append(f'<text x="604" y="{LY + 5}" font-family="{FONT}" font-size="13.5" fill="{INK2}">上行观测（硬件 → 控制器）</text>')
s.append(f'<rect x="806" y="{LY - 9}" width="18" height="18" rx="3" fill="none" stroke="{UP}" stroke-width="1.7" stroke-dasharray="5 3"/>')
s.append(f'<text x="834" y="{LY + 5}" font-family="{FONT}" font-size="13.5" fill="{INK2}">虚线框 = 拉取式 / 待接线</text>')
s.append(f'<text x="60" y="{LY + 46}" font-family="{FONT}" font-size="12.5" fill="{INK3}">'
         '频率均为实机实测（lowstate 500 Hz、sportmodestate 299 Hz、相机 ~14 fps、臂状态 10 Hz）；'
         'rt/lowcmd 为固件发布频率 500 Hz。DCU 与 CAN 为宇树内部实现，未拆机验证。</text>')

s.append('</svg>')
os.makedirs(OUT, exist_ok=True)
open(f"{OUT}/signal_flow.svg", "w", encoding="utf-8").write("\n".join(s))
for p in problems:
    print("[warn]", p)
print("ok")
