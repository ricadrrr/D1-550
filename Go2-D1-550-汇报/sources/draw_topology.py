#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""硬件拓扑图（单图：信号 + 电源），按「狗 / 臂」两大块组织"""

import os

MODE = os.environ.get("FIG_MODE", "standalone")      # standalone | html
OUT = os.environ.get("FIG_OUT", "temp/figs")
FONT = ("PingFang SC, Hiragino Sans GB, Noto Sans SC, Source Han Sans SC, "
        "Microsoft YaHei, WenQuanYi Micro Hei, sans-serif")

W, H = 1290, 734

DOG_FILL, DOG_LINE = "#f5f9fe", "#8fb0d6"
ARM_FILL, ARM_LINE = "#fffaf3", "#d8bb8f"
SIG, PWR = "#35597f", "#c85a17"
INK, INK2 = "#16202b", "#5d6a76"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def box(x, y, w, h, title, sub=None, stroke="#5b7fa6", tsize=17):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#ffffff" '
         f'stroke="{stroke}" stroke-width="1.9"/>',
         f'<text x="{x + w / 2}" y="{y + (h / 2 - 2 if sub else h / 2 + 6)}" font-family="{FONT}" '
         f'font-size="{tsize}" font-weight="600" fill="{INK}" text-anchor="middle">{esc(title)}</text>']
    if sub:
        o.append(f'<text x="{x + w / 2}" y="{y + h / 2 + 22}" font-family="{FONT}" font-size="14" '
                 f'fill="{INK2}" text-anchor="middle">{esc(sub)}</text>')
    return o


def link(pts, color, label=None, lpos=None, lsize=14, width=2.4, anchor="middle"):
    d = " ".join(("M" if i == 0 else "L") + f" {p[0]} {p[1]}" for i, p in enumerate(pts))
    o = [f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
         f'marker-end="url(#a{color[1:]})" stroke-linejoin="round" stroke-linecap="round"/>']
    if label:
        x, y = lpos
        o.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{lsize}" fill="{color}" '
                 f'text-anchor="{anchor}" font-weight="500">{esc(label)}</text>')
    return o


def head():
    if MODE == "html":
        root = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" '
                f'preserveAspectRatio="xMidYMid meet" role="img" aria-label="硬件拓扑图" '
                f'style="display:block;height:auto;font-family:{FONT}">')
    else:
        root = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
                f'style="font-family:{FONT}">')
    defs = ('<defs>'
            + "".join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" '
                      f'markerHeight="6.5" orient="auto-start-reverse">'
                      f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{c}"/></marker>' for c in (SIG, PWR))
            + '</defs>')
    body = [] if MODE == "html" else [f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    return ([root, '<title>Go2 EDU + D1-550 硬件拓扑</title>',
             '<desc>狗与臂两大硬件块之间的信号接口与供电关系</desc>', defs] + body)


s = head()
s.append(f'<text x="40" y="52" font-family="{FONT}" font-size="26" font-weight="700" fill="{INK}">'
         '硬件拓扑 · Go2 EDU + D1-550</text>')
s.append(f'<text x="40" y="82" font-family="{FONT}" font-size="15" fill="{INK2}">'
         '按硬件分两块：狗与臂。细线 = 信号（标注接口协议），粗橙线 = 电源</text>')

# ---------------- 两大块
s.append(f'<rect x="40" y="110" width="790" height="490" rx="18" fill="{DOG_FILL}" stroke="{DOG_LINE}" stroke-width="1.8"/>')
s.append(f'<text x="64" y="144" font-family="{FONT}" font-size="18" font-weight="700" fill="#2c5c8a">狗 · Go2 EDU</text>')
s.append(f'<rect x="950" y="110" width="300" height="490" rx="18" fill="{ARM_FILL}" stroke="{ARM_LINE}" stroke-width="1.8"/>')
s.append(f'<text x="974" y="144" font-family="{FONT}" font-size="18" font-weight="700" fill="#8a5f27">臂 · D1-550</text>')

# ---------------- 器件
s += box(60, 190, 180, 88, "前置相机", "传感器型号未公开", tsize=16)
s += box(320, 175, 220, 100, "狗控制器", "RK3588S · 8+64G")
s += box(600, 175, 220, 100, "算力板 + 扩展板", "Orin NX 16GB · 100 TOPS")
s += box(320, 430, 220, 100, "12× 关节电机", "4 腿 × 3")
s += box(620, 430, 180, 100, "Go2 电池", "15000 mAh · 28.8 V")

s += box(1000, 175, 200, 100, "臂控制器", "Amlogic S905X3 · 2G", stroke="#b08442")
s += box(1000, 300, 160, 100, "臂端相机", "型号待确认", stroke="#b08442", tsize=16)
s += box(1000, 450, 200, 100, "7× 总线舵机", "FashionStar · J0–J6", stroke="#b08442")

# ---------------- 狗内部
s += link([(240, 234), (320, 234)], SIG, "CSI", (280, 219))
s += link([(540, 225), (600, 225)], SIG, "以太网", (570, 211))
s += link([(430, 275), (430, 430)], SIG, "CAN", (443, 360), anchor="start")
s += link([(620, 470), (590, 470), (590, 320), (500, 320), (500, 275)], PWR, "电源", (578, 412), anchor="end")
s += link([(710, 430), (710, 280)], PWR, "电源", (698, 366), anchor="end")

# ---------------- 狗 ↔ 臂
s += link([(820, 210), (1000, 210)], SIG, "以太网", (910, 196))
s += link([(820, 250), (1000, 250)], PWR, "电源 24 V", (910, 276))

# ---------------- 臂内部
s += link([(1185, 275), (1185, 450)], SIG, "USART", (1190, 372), anchor="start")
s += link([(1000, 350), (740, 350), (740, 275)], SIG, "USB", (762, 340), anchor="start")

# ---------------- 图例 + 注释
s.append(f'<line x1="42" y1="620" x2="92" y2="620" stroke="{SIG}" stroke-width="2.4"/>')
s.append(f'<text x="102" y="625" font-family="{FONT}" font-size="14.5" fill="{INK2}">信号（接口协议）</text>')
s.append(f'<line x1="242" y1="620" x2="292" y2="620" stroke="{PWR}" stroke-width="4"/>')
s.append(f'<text x="302" y="625" font-family="{FONT}" font-size="14.5" fill="{INK2}">电源</text>')
for i, line in enumerate([
    "型号来源：RK3588S 见第三方拆解报告；Amlogic S905X3 由臂内 /proc/device-tree 实测；Orin NX 16GB 为官方扩展坞配置。",
    "前置相机传感器与 FashionStar 舵机型号官方未公开（臂内无头文件、拆解未拍到丝印）；CAN / CSI 为行业惯例推断。",
    "臂端相机尚未接线：Orin 与臂控制器两侧 USB 均只枚举到 root hub，无 /dev/video*。"]):
    s.append(f'<text x="40" y="{662 + i * 21}" font-family="{FONT}" font-size="12.5" fill="#8b95a1">{line}</text>')

s.append('</svg>')
os.makedirs(OUT, exist_ok=True)
open(f"{OUT}/topology.svg", "w", encoding="utf-8").write("\n".join(s))
print("ok")
