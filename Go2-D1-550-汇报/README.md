# Go2 + D1-550 协作控制方案 · 汇报材料

生成时间：2026-11-21
用途：汇报展示 + 技术资料留档。用浏览器打开 `汇报.html` 即可。

## 目录结构

```
Go2-D1-550-汇报/
├── 汇报.html                    展示页（两部分：硬件/通信/问题 → 解决方案）
├── README.md                    本文件
├── figures/                     五张图，每张三种格式
│   ├── topology.svg            图 1 硬件拓扑
│   ├── signal_flow.svg         图 2 控制信号流
│   ├── controller_s1.svg       图 3 第一步控制器
│   ├── controller_s2.svg       图 4 第二步控制器
│   ├── controller_s3.svg       图 5 第三步控制器
│   └── 同名 .pdf / @3x.png      打印用 PDF、位图用 3 倍 PNG
├── docs/                        技术过程文档（13 篇，按编号顺序读）
└── sources/                     出图脚本（改字改坐标只需改这里）
```

## 怎么用

**网页汇报**：双击 `汇报.html`，用 Chrome / Safari 打开。图为矢量，缩放不糊。页面已适配打印（Cmd+P → 存为 PDF）。

**插进 PPT / Word**：`figures/*.svg` 直接拖入，Office 2019 以上支持；不支持时用同名 `@3x.png`（3 倍分辨率，约 3800 px 宽）。

**单独发图**：`figures/*.pdf` 为矢量 PDF，字体已转形状，换机器也不会变形。

## 图与文档对应

| 图 | 内容 | 对应文档 |
|---|---|---|
| 图 1 topology | 硬件拓扑：狗与臂两块，接口类型 + 供电 | `docs/10-硬件拓扑图.md` |
| 图 2 signal_flow | 控制信号流：两条下行链路，两侧上行观测 | `docs/11-信号流图.md` |
| 图 3–5 controller_s1~s3 | 三步走的控制器内部结构 | `docs/07-首装验证记录.md`、`docs/09-控制频率实测.md` |

## 数据来源

- 机器实测：Orin（192.168.123.18）与臂控制器（192.168.123.100）现场采集，记录见 `docs/02`、`docs/07`、`docs/09`。
- 参数：Unitree 官方 D1 说明书、Go2 用户手册；型号（RK3588S、S905X3）分别来自第三方拆解与设备树实测，图中已标注推断项。
- 未使用雷达、未安装臂端相机，图中不画；这两点在文档里另有说明。

## 重新出图

```bash
# 需要 Python 3 与 rsvg-convert（brew install librsvg）
cd sources
FIG_MODE=html FIG_OUT=../figures python3 draw_topology.py
FIG_MODE=html FIG_OUT=../figures python3 draw_signal_flow.py
FIG_MODE=html FIG_OUT=../figures python3 draw_controller_roadmap.py
rsvg-convert -z 3 ../figures/topology.svg -o ../figures/topology@3x.png
rsvg-convert -f pdf ../figures/topology.svg -o ../figures/topology.pdf
```

脚本里坐标与文案都是显式写死的，改一个词只需要改一行；改文字后如有溢出，脚本会在终端打印 `[overflow]` / `[warn]` 提示。
