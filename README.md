# 机器人模仿学习实验材料 v1.0

[发布页](https://github.com/Ivyyy1117/ML-Final-Assets/releases/tag/v1.0) · [下载一键恢复工具](https://github.com/Ivyyy1117/ML-Final-Assets/releases/download/v1.0/Download_Tools.zip) · [在线实验结果](https://ivyyy1117.github.io/ML-Final-Assets/)

课程提交包中保留源码、实验配置、逐场记录和视频。GitHub 提供模型和示范数据。仓库的 Source code 压缩包不含模型。

## 一键恢复

Windows 用户解压课程包后，进入“代码”目录，双击“下载实验材料.bat”。也可在该目录使用 Python 3.11 执行以下命令。脚本只依赖标准库，无需 Git。旧版下载器请用最新工具包中的脚本和清单一起更新。

    python download_assets.py
    python download_assets.py --verify

完整下载约 3.43 GB，建议预留 8 GB 空间。断网后重新运行，支持续传的服务器会从断点继续。ZIP 保存在 .asset-cache。校验通过的文件会跳过，遇到同名但内容不同的文件会提示先备份。解压路径建议尽量短。

## 按实验下载

|命令中的 --module 值|手动下载|内容|
|---|---|---|
|lift|[01_Lift.zip](https://github.com/Ivyyy1117/ML-Final-Assets/releases/download/v1.0/01_Lift.zip) · 1249.6 MB|Lift 基础、增强模型和渲染后的训练数据|
|pusht|[02_PushT.zip](https://github.com/Ivyyy1117/ML-Final-Assets/releases/download/v1.0/02_PushT.zip) · 98.0 MB|700A 权重及 750 条示范|
|obstacle|[03_Expansion.zip](https://github.com/Ivyyy1117/ML-Final-Assets/releases/download/v1.0/03_Expansion.zip) · 1391.5 MB|绕障三阶段模型、500 条示范及 05 模块共享的 ACT 200k|
|transfer|[04_Transfer_Cube.zip](https://github.com/Ivyyy1117/ML-Final-Assets/releases/download/v1.0/04_Transfer_Cube.zip) · 336.1 MB|双臂传方块，含模型和归一化统计量|
|multi|[05_Multi_Object.zip](https://github.com/Ivyyy1117/ML-Final-Assets/releases/download/v1.0/05_Multi_Object.zip) · 336.7 MB|三物体指令推送，含统一模型、配置与预处理及后处理文件|

只复现双臂传方块时用第一条，只复现三物体推送时用第二条。第三条一次恢复绕障、传方块和三物体推送。

    python download_assets.py --module transfer
    python download_assets.py --module multi
    python download_assets.py --module expansion

单独复现 05 模块的二维转三维 ACT 时下载 obstacle。Lift 还需要 [官方低维示范 low_dim_v15.hdf5](https://huggingface.co/datasets/robomimic/robomimic_datasets/resolve/b192ae5/v1.5/lift/ph/low_dim_v15.hdf5)，在线脚本会自动获取。Diffusion-CNN 另按 PushT/06_Diffusion_PushT/README.md 取得原作者权重。

## 手动下载与离线导入

将所需 ZIP 和 Lift 所需的 HDF5 放在同一目录，保留原文件名。把示例路径改成实际下载位置，按需加 --module 选项。

    python download_assets.py --offline "D:/Downloads"
    python download_assets.py --offline "D:/Downloads" --module expansion

也可将 ZIP 直接解压到“代码”目录，低维示范放到 `Lift/02_Lift_Augmentation/01_代码与README/data/lift_ph/low_dim_v15.hdf5`。随后可用 --verify 校验文件。请仅使用可信来源的权重和序列化统计量。

## 材料来源

- Lift 数据来自 [robomimic Lift PH](https://huggingface.co/datasets/robomimic/robomimic_datasets/tree/b192ae5/v1.5/lift/ph)，渲染数据附 MIT 许可。
- 700A 和绕障示范为小组仿真采集。二维推送策略使用 [LeRobot](https://github.com/huggingface/lerobot) 和公开 PushT 数据训练。
- 双臂传方块基于 [ACT](https://github.com/tonyzhaozh/act)，训练示范可由课程代码中的 run_act.py data 生成。多物体拓展使用组内统一模型和 [robosuite](https://github.com/ARISE-Initiative/robosuite)。传方块的 ckpt 和多物体的 safetensors 分别用于 08 和 09 模块。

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
