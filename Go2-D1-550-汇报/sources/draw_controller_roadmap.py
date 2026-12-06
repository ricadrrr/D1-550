#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""控制器三步走路线图：三张同构图，突出每步改进点。只画控制器。"""

import os

MODE = os.environ.get("FIG_MODE", "standalone")
OUT = os.environ.get("FIG_OUT", "temp/figs")
FONT = ("PingFang SC, Hiragino Sans GB, Noto Sans SC, Source Han Sans SC, "
        "Microsoft YaHei, WenQuanYi Micro Hei, sans-serif")

W, H = 1560, 1010
BODY, ARM, UP, NEUT = "#2c5c8a", "#b06a1f", "#2f7d63", "#3d4854"
NEW = "#7c3aed"          # 改进标记
INK, INK2, INK3 = "#16202b", "#55616e", "#8b95a1"
PANEL = "#f7f9fc"

problems = []


def tw(t, size):
    return sum(size if ord(c) > 0x2E80 else size * 0.56 for c in t)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def box(x, y, w, h, title, subs=(), color=NEUT, dashed=False, tsize=15.5, fill="#ffffff"):
    dash = ' stroke-dasharray="6 4"' if dashed else ''
    if tw(title, tsize) > w - 28:
        problems.append(f"title overflow [{title}] {tw(title,tsize):.0f}>{w-28}")
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{color}" '
         f'stroke-width="1.8"{dash}/>',
         f'<text x="{x + 14}" y="{y + 26}" font-family="{FONT}" font-size="{tsize}" font-weight="600" '
         f'fill="{color}">{esc(title)}</text>']
    for i, line in enumerate(subs):
        if tw(line, 12) > w - 26:
            problems.append(f"sub overflow [{line}] {tw(line,12):.0f}>{w-26}")
        o.append(f'<text x="{x + 14}" y="{y + 48 + i * 18}" font-family="{FONT}" font-size="12" '
                 f'fill="{INK2}">{esc(line)}</text>')
    return o


def arrow(pts, color, width=2.2, dash=False):
    d = " ".join(("M" if i == 0 else "L") + f" {p[0]} {p[1]}" for i, p in enumerate(pts))
    da = ' stroke-dasharray="7 5"' if dash else ''
    return [f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{da} '
            f'marker-end="url(#a{color[1:]})" stroke-linejoin="round" stroke-linecap="round"/>']


def seg(pts, color, width=2.2):
    d = " ".join(("M" if i == 0 else "L") + f" {p[0]} {p[1]}" for i, p in enumerate(pts))
    return [f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round"/>']


def lab(x, y, lines, color, anchor="start", size=12, limit=None, weight="500"):
    o = []
    for i, line in enumerate(lines):
        if limit and tw(line, size) > limit:
            problems.append(f"label overflow [{line}] {tw(line,size):.0f}>{limit}")
        o.append(f'<text x="{x}" y="{y + i * 18}" font-family="{FONT}" font-size="{size}" fill="{color}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{esc(line)}</text>')
    return o


def chip(x, y, w, h, text, color=NEUT, size=12.5, num=None, fill="#ffffff"):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" stroke="{color}" '
         f'stroke-width="1.6"/>']
    cx = x + w / 2
    label = f"{num} {text}" if num else text
    if tw(label, size) > w - 18:
        problems.append(f"chip overflow [{label}]")
    o.append(f'<text x="{cx}" y="{y + h/2 + 4.5}" font-family="{FONT}" font-size="{size}" fill="{color}" '
             f'text-anchor="middle" font-weight="600">{esc(label)}</text>')
    return o


def head(title, sub):
    o = []
    if MODE == "html":
        o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" '
                 f'preserveAspectRatio="xMidYMid meet" role="img" aria-label="{esc(title)}" '
                 f'style="display:block;height:auto;font-family:{FONT}">')
    else:
        o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
                 f'viewBox="0 0 {W} {H}" style="font-family:{FONT}">')
    o.append(f'<title>{esc(title)}</title>')
    o.append('<defs>' + "".join(
        f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" '
        f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{c}"/></marker>'
        for c in (BODY, ARM, UP, NEUT, NEW)) + '</defs>')
    if MODE != "html":
        o.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    o.append(f'<text x="40" y="46" font-family="{FONT}" font-size="25" font-weight="700" fill="{INK}">{esc(title)}</text>')
    o.append(f'<text x="40" y="76" font-family="{FONT}" font-size="14" fill="{INK2}">{esc(sub)}</text>')
    return o


def badge(x, y, text="本步改进"):
    o = [f'<rect x="{x}" y="{y}" width="{tw(text,12)+22}" height="24" rx="12" fill="{NEW}"/>']
    o.append(f'<text x="{x + (tw(text,12)+22)/2}" y="{y + 16.5}" font-family="{FONT}" font-size="12" '
             f'fill="#ffffff" text-anchor="middle" font-weight="700">{esc(text)}</text>')
    return o


SKILLS = ["导航到物体", "趴下", "臂视觉定位", "夹取", "放置", "站起", "RL 接管"]


def figure(step):
    if step == 1:
        title = "控制器 · 第 1 步：搭框架"
        sub = "现成盲狗 RL（只管本体）+ 全状态机 + 独立臂控制 · 通信全走 DDS"
        rl_title = "RL 策略 · 现成盲狗模型"
        rl_subs = ["输入：本体状态（无视觉）", "输出：12 关节目标（50 Hz）", "现成权重，先跑通闭环"]
        rl_tag = None
        vis_to_rl = False
        amp = False
        badge_target = "frame"
    elif step == 2:
        title = "控制器 · 第 2 步：换背负视觉模型"
        sub = "RL 换成「本体 + 背负机械臂 + 前视视觉」（感知 RL）；状态机与臂控制不变"
        rl_title = "RL 策略 · 本体 + 背负 + 视觉"
        rl_subs = ["输入：本体状态 + 视觉特征", "训练：负载补偿 + 视觉感知", "参考：感知 RL（2309.14341）"]
        rl_tag = "本步改进"
        vis_to_rl = True
        amp = False
        badge_target = "rl"
    else:
        title = "控制器 · 第 3 步：加 AMP 动作先验"
        sub = "在「本体 + 背负 + 视觉」上叠加 AMP；臂仍然独立，状态机不变"
        rl_title = "RL 策略 · 背负 + 视觉 + AMP"
        rl_subs = ["输入：本体状态 + 视觉特征", "训练：任务奖励 + AMP 风格判别", "目标：动态能力 + 鲁棒性"]
        rl_tag = "本步改进"
        vis_to_rl = True
        amp = True
        badge_target = "rl"

    s = head(title, sub)

    # ---------- 输入（DDS）
    s.append(f'<text x="40" y="112" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK3}">输入 · DDS 观测</text>')
    inp = [(60, 340, "本体观测", ["rt/lowstate 500 Hz", "rt/sportmodestate 299 Hz"], BODY),
           (440, 420, "前视相机", ["1080p JPEG · ~14 fps", "videohub 拉取式"], UP),
           (900, 340, "臂端相机", ["UVC · 待接线", "供臂视觉定位"], UP),
           (1280, 220, "臂反馈", ["current_servo_angle", "10 Hz"], ARM)]
    for x, w, t, subs, c in inp:
        s += box(x, 128, w, 84, t, subs, c, dashed=(t == "臂端相机"))

    # ---------- 控制器
    s.append(f'<rect x="36" y="246" width="1488" height="564" rx="16" fill="{PANEL}" stroke="#c9d4e0" stroke-width="1.6"/>')
    s.append(f'<text x="56" y="272" font-family="{FONT}" font-size="14" font-weight="700" fill="{NEUT}">'
             '控制器 · 我们的程序</text>')

    # 感知层
    s += box(60, 288, 340, 82, "本体状态摄入", ["解析 lowstate / sportmodestate", "给状态机与 RL 的观测向量"], BODY)
    s += box(440, 288, 420, 82, "视觉感知 · 物体位姿", ["检测 + 定位（前视相机）", "输出物体在机体系的位姿"], UP)
    s += box(900, 288, 340, 82, "臂视觉 · 末端定位", ["末端相机 → 物体坐标", "抓取前的一次性定位"], UP)
    s += box(1280, 288, 220, 82, "安全监督", ["限幅 / 超时 / 急停"], NEUT)

    # 状态机
    s.append(f'<rect x="60" y="404" width="1440" height="150" rx="12" fill="#ffffff" stroke="{NEUT}" stroke-width="1.8"/>')
    s.append(f'<text x="76" y="430" font-family="{FONT}" font-size="15.5" font-weight="600" fill="{NEUT}">'
             '技能状态机（参考 Unitree_controller 的多状态设计）</text>')
    s.append(f'<text x="622" y="430" font-family="{FONT}" font-size="12" fill="{INK2}">'
             '状态迁移由感知结果 / 反馈事件触发；任何一步失败回到上一稳定状态</text>')
    x = 84
    for i, name in enumerate(SKILLS):
        w = tw(f"{i+1} {name}", 12.5) + 26
        s += chip(x, 452, w, 30, name, NEUT, num=i + 1)
        if i < len(SKILLS) - 1:
            s.append(f'<path d="M {x + w + 4} 467 L {x + w + 18} 467" stroke="{INK3}" stroke-width="1.6" '
                     f'marker-end="url(#a{INK3[1:]})"/>')
        x += w + 22
    s.append(f'<text x="84" y="516" font-family="{FONT}" font-size="12" fill="{INK2}">'
             '趴下/站起由状态机显式编排，不塞进 RL 模型（没必要，也不安全）；臂的每个动作都由状态机触发</text>')

    # 控制层
    body_w = 840 if amp else 720
    s.append(f'<rect x="60" y="584" width="{body_w}" height="204" rx="12" fill="#ffffff" stroke="{BODY}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    s.append(f'<text x="76" y="608" font-family="{FONT}" font-size="13" font-weight="700" fill="{BODY}">本体控制</text>')

    rl_w = 584 if amp else 688
    rl_y = 620
    if rl_tag:
        s.append(f'<rect x="76" y="{rl_y}" width="{rl_w}" height="118" rx="9" fill="#faf7ff" '
                 f'stroke="{NEW}" stroke-width="2.4" stroke-dasharray="7 5"/>')
    else:
        s.append(f'<rect x="76" y="{rl_y}" width="{rl_w}" height="118" rx="9" fill="#ffffff" stroke="{BODY}" stroke-width="1.8"/>')
    s.append(f'<text x="92" y="{rl_y + 30}" font-family="{FONT}" font-size="16" font-weight="600" fill="{BODY}">{esc(rl_title)}</text>')
    for i, line in enumerate(rl_subs):
        s.append(f'<text x="92" y="{rl_y + 54 + i * 19}" font-family="{FONT}" font-size="12" fill="{INK2}">{esc(line)}</text>')
    if rl_tag:
        s += badge(60 + body_w - 120, rl_y - 32)

    # AMP 模块（第 3 步）
    if amp:
        s += box(676, 620, 208, 118, "AMP 判别器", ["参考动作库", "→ 风格奖励"], NEW, dashed=True, tsize=14)
        s += arrow([(676, 679), (660, 679)], NEW)

    arm_x = 940 if amp else 820
    arm_w = 300 if amp else 420
    s.append(f'<rect x="{arm_x}" y="584" width="{arm_w}" height="204" rx="12" fill="#ffffff" stroke="{ARM}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    s.append(f'<text x="{arm_x + 16}" y="608" font-family="{FONT}" font-size="13" font-weight="700" fill="{ARM}">机械臂控制（独立）</text>')
    s += box(arm_x + 16, 620, arm_w - 32, 76, "臂轨迹规划 + IK", ["抓取位姿 → 7 关节角", "状态机触发，JSON 下发"], ARM)
    s += box(arm_x + 16, 706, arm_w - 32, 66, "臂内插值（15°/s）", ["臂控制器自己按匀速走完"], ARM)

    # 备注
    s += box(1264, 584, 236, 204, "为什么臂不进 RL", ["10 Hz 指令 · 10 Hz 反馈", "无力矩反馈 · 舵机力矩小",
                                                   "无法 2Real", "", "后续可选：Agent 框架", "（Cop-X），仍独立"],
             INK3, dashed=True, tsize=13)

    # ---------- 层间连线
    s += arrow([(230, 212), (230, 288)], BODY)
    s += arrow([(650, 212), (650, 288)], UP)
    s += arrow([(1070, 212), (1070, 288)], UP)
    s += arrow([(1390, 212), (1390, 288)], ARM)

    for x in (230, 650, 1070):
        s += arrow([(x, 370), (x, 404)], NEUT)
    s += arrow([(1390, 370), (1390, 404)], NEUT)

    s += arrow([(300, 554), (300, 620)], BODY)
    s += arrow([(arm_x + 220, 554), (arm_x + 220, 620)], ARM)
    s += lab(316, 606, ["技能目标 / 速度指令"], BODY, limit=300, size=11.5)

    # 视觉 → RL（第 2 步起）
    if vis_to_rl:
        s += arrow([(500, 554), (500, 620)], NEW, dash=True)
        s += lab(514, 600, ["视觉特征（本步新增）"], NEW, size=11.5, weight="600")

    # ---------- 输出（DDS）
    s.append(f'<text x="40" y="856" font-family="{FONT}" font-size="13" font-weight="700" fill="{INK3}">输出 · DDS 指令</text>')
    s += box(60, 872, 700, 84, "rt/lowcmd · 500 Hz", ["12 关节 q/dq/τ + kp/kd + mode/level", "由 RL 50 Hz 上采样到 500 Hz"], BODY)
    s += box(arm_x, 872, 436 if not amp else 300, 84, "rt/arm_Command · ≤10 Hz", ["JSON：funcode + angle0..6", "状态机触发，一次一条"], ARM)

    s += arrow([(410, 738), (410, 872)], BODY)
    s += arrow([(arm_x + 100, 772), (arm_x + 100, 872)], ARM)

    # 第一步：框架徽标
    if badge_target == "frame":
        s += badge(1290, 412, "本步：新建框架")

    s.append('</svg>')
    return s


os.makedirs(OUT, exist_ok=True)
for st in (1, 2, 3):
    svg = figure(st)
    open(f"{OUT}/controller_s{st}.svg", "w", encoding="utf-8").write("\n".join(svg))
for p in problems:
    print("[warn]", p)
print("ok")
