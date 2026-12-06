# vendor — 第三方/官方资料（只读参考）

本目录放官方与本地拷贝的模型/SDK，便于离线阅读与后续仿真。控制代码不要写在这里。

## 目录

| 路径 | 来源 | 用途 |
|---|---|---|
| `d1_550_description/` | Unitree 官方 CDN zip | D1-550 URDF + meshes |
| `d1_sdk/` | Unitree `d1_sdk.zip` | 真机 DDS JSON 示例源码 |
| `go2_description/` | 本地 `doggg/unitree_ros` 拷贝 | 以后「狗当固定底盘」拼装用 |
| `_download/` | 原始 zip + 校验和 | 可删，保留便于复现 |

## 下载地址与校验

- URDF: `https://oss-global-cdn.unitree.com/static/9b20252a26374d50aa369532657d0143.zip`
  - SHA256: `71abcc4cd6359bf09765b1fa9e87ed5369b6a688bf8c9432d5ccc2dd8e42faa5`
- SDK: `https://unitree-firmware.oss-cn-hangzhou.aliyuncs.com/tool/d1_sdk.zip`
  - SHA256: 见 `_download/SHA256SUMS.txt`
- 文档中心: `https://support.unitree.com/home/zh/developer/D1Arm_services`

## 关于「狗+臂」URDF

官方**没有**现成的「Go2 固定 + D1」一体包。常见做法：把 D1 用固定关节接到 Go2 `base`，再把 Go2 根连杆固定到 `world`（腿不驱动）。本仓库先保留两边模型；拼装文件以后再建。
