# 面向稀疏示教的对象解耦 3DGS 结构约束数据扩展

本仓库对应论文 **Closed-Loop Data Expansion with Object-Decoupled 3D Gaussian Splatting for Rigid and Single-Hinge Object Manipulation**，
提供论文相关的核心实现、复现配置和 GitHub Pages 项目主页。

[项目主页](docs/index.html) · [复现说明](docs/REPRODUCIBILITY.md) ·
[铰链制作流程与演示](docs/hinge-workflow.md) · [私有数据接口说明](docs/DATA.md) · [English README](README.md)

## 方法范围

完整闭环包含三个部分：

1. 由少量真实示教训练初始策略，并在训练阶段加入时序一致性与速度平滑正则；
2. 将对象与背景解耦，使用刚体位姿范围和铰链参数构造可交互 3DGS 场景；
3. 在结构随机化场景中运行策略。操作人员在虚拟环境录制时选择用于下一轮增量训练的片段，
   所选片段还须通过自动运动学与几何检查才能进入训练集，并非在自动通过后逐条人工复审。

末轮按候选轨迹样本计数：2,520 条中保留 2,390 条，未保留 130 条。
这是最终入选情况，不是人工或自动检查的独立通过率。各检查项的分组诊断率也不能相加得到剔除原因分布。

本文不提出新的 VLA 网络结构。训练正则不改变原模型结构、推理路径、
动作采样器和推理开销。当前结构范围仅包括刚体与铰链对象，不包括滑轨。

## 快速检查

```bash
python -m venv .venv
python -m pip install -e ".[dev,figures]"
python -m pytest
```

数据校验和绘图脚本仅接受显式指定的作者本地数据或独立采集数据路径。
公开仓库不包含逐试验机器人记录、虚拟推理日志、重建测量值或消融记录。

## 开源边界

仓库包含核心代码、配置、矢量论文图和压缩 GIF。记录级实验数据、原始实验
视频、模型权重、第三方完整源码、论文投稿文件、EndNote 库、PPT 工作文件
和修改过程文件不纳入公开仓库。依赖版本与许可见
[docs/UPSTREAMS.md](docs/UPSTREAMS.md)。
