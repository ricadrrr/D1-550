# d1550 — Go2 + D1-550 机械臂传统控制

当前阶段：**先脱离狗的行走，只做 D1-550 机械臂**（运动学 / 动力学校核 / 仿真）。

- `Go2-D1-550-汇报/`：硬件与协议过程文档
- `vendor/`：官方 URDF、`d1_sdk`、Go2 description（只读资料）

真机控制走 DDS JSON（`rt/arm_Command`），本阶段不依赖 ROS 2。
