# ML-Final-Assets
机器人模仿学习课程项目 | Lift, PushT and Expansion assets

<!--gallery-->
## [在线查看实验结果与 16 段仿真录像](https://ivyyy1117.github.io/ML-Final-Assets/)

[方块抓取](https://ivyyy1117.github.io/ML-Final-Assets/#lift) · [三维推 T](https://ivyyy1117.github.io/ML-Final-Assets/#pusht) · [绕障、交接与多物体推送](https://ivyyy1117.github.io/ML-Final-Assets/#expansion)

| 任务 | 主要结果 | 数据来源 |
|---|---|---|
| Lift | 20 条与 50 条示范训练的 ACT 均成功 30/30 | [基础实验](docs/lift.csv) · [数据增强](docs/augmentation.csv) |
| PushT | 三维直训 ACT 64%，迁移 ACT 68%，Diffusion-CNN 74% | [三种策略共 150 场](docs/pusht.csv) |
| 绕障推 T | 未对齐 4%，对齐 10%，微调与滤波 40% | [三组共 150 场](docs/obstacle.csv) |
| 传方块与多物体 | 双臂交接 47/50，多物体保持达标 30/30 | 课堂展示汇总 |

[![Lift 仿真回放](docs/media/demo01.jpg)](https://ivyyy1117.github.io/ML-Final-Assets/#lift)

离线查看可下载仓库 ZIP，解压后打开 `docs/index.html`。视频、图表和表格均使用相对路径。
