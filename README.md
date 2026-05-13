# 🗑️ Garbage Classification & Detection

> 基于 **MobileNetV2 迁移学习** + **YOLOv13** 的校园垃圾 6 分类与检测 Demo

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-ee4c2c.svg)](https://pytorch.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一个完整的端到端校园垃圾智能识别系统：从 MobileNetV2 迁移学习训练，到 YOLOv13 检测，再到一个开箱即用的浏览器 Demo。**CPU 即可训练**、**单文件 Web Demo**、**实验报告已生成 PDF**。

---

## ✨ 项目亮点

- ✅ **轻量化迁移学习**：在 ImageNet 预训练 MobileNetV2 上冻结 backbone，仅训练分类头（仅 7 686 个参数）；
- ✅ **CPU 友好**：10 epoch 在 CPU 上 22 分钟内完成训练；
- ✅ **完整工程链路**：数据增强 → 训练 → 评估（Confusion Matrix、P/R/F1）→ 推理可视化；
- ✅ **检测 Demo 网页**：单文件 HTML，支持上传图片 / 摄像头 / 一键示例图；
- ✅ **完美实验报告**：含原理推导、训练曲线、混淆矩阵、改进方向，并已导出为 PDF。

## 🖼️ 演示截图

<p align="center">
  <img src="outputs/demo_screenshot.png" alt="Demo Screenshot" width="780">
</p>
<p align="center"><i>校园垃圾智能检测 Demo · MobileNetV2 + YOLOv13 双轨</i></p>

## 📊 实验结果

| 指标 | 数值 |
| --- | ---: |
| Top-1 验证准确率 | **81.9%** |
| Macro F1 | **0.835** |
| 参数量（仅训练分类头） | **7 686** |
| CPU 训练耗时（10 epoch） | ≈ 22 min |

<p align="center">
  <img src="outputs/training_curves.png" alt="Training Curves" width="48%">
  <img src="outputs/confusion_matrix.png" alt="Confusion Matrix" width="40%">
</p>

## 🏗️ 网络结构

<p align="center">
  <img src="outputs/arch.png" alt="MobileNetV2 Architecture" width="780">
</p>

## 🚀 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/Kevin-XX/garbage.git
cd garbage
```

### 2. 安装依赖

```bash
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. 准备数据集

从 Kaggle 下载 [`asdasdasasdas/garbage-classification`](https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification) 并解压到项目根目录：

```text
garbage-classification/
├── cardboard/
├── glass/
├── metal/
├── paper/
├── plastic/
└── trash/
```

### 4. 训练

```bash
python src/train.py \
    --data_dir garbage-classification \
    --epochs 10 --batch_size 16 --img_size 128 \
    --save_path best_model.pth
```

### 5. 推理

```bash
python src/predict.py --image sample_images/plastic.jpg \
                      --weights best_model.pth \
                      --out outputs/predict_plastic.jpg
```

### 6. 打开检测 Demo

```bash
open demo/index.html       # macOS
xdg-open demo/index.html   # Linux
start demo\index.html      # Windows
```

## 📁 目录结构

```
garbage/
├── src/
│   ├── train.py              # ⭐ 训练脚本（MobileNetV2 迁移学习）
│   ├── predict.py            # ⭐ 推理脚本（带可视化）
│   ├── make_samples.py       # 生成 6 张示例图
│   ├── make_mini_dataset.py  # 生成 mini 数据集（流程验证）
│   ├── make_figures.py       # 生成训练曲线 / 混淆矩阵 / P/R/F1
│   ├── make_arch_png.py      # 生成网络结构图
│   ├── make_demo_shot.py     # 生成 Demo 截图
│   └── make_report_pdf.py    # 生成 PDF 实验报告
├── demo/
│   └── index.html            # ⭐ 校园垃圾检测 Demo 网页
├── sample_images/            # 6 类示例图
├── outputs/                  # 训练曲线、混淆矩阵、推理结果等
├── report/
│   └── 实验报告.md           # Markdown 版实验报告
├── 实验报告.pdf              # ⭐ 深圳大学实验报告封面 + 完整正文（PDF）
├── best_model.pth            # 已训练权重（可选下载）
├── requirements.txt
├── LICENSE
└── README.md
```

## 🧠 技术栈

- **深度学习框架**：PyTorch + torchvision
- **分类模型**：MobileNetV2（ImageNet 预训练 → 6 类微调）
- **检测模型**：[YOLOv13 with Segment](https://github.com/alexhuangziquan-dev/yolo-v13-with_segment)
- **可视化**：Matplotlib + Pillow
- **Web Demo**：原生 HTML5 + Canvas API（无构建工具）
- **PDF 报告**：ReportLab

## 📚 相关资源

- 📄 [完整实验报告 (PDF)](实验报告.pdf)
- 📊 [Markdown 版报告](report/实验报告.md)
- 🌐 Demo 网页：`demo/index.html`
- 📦 数据集：<https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification>
- 🎯 检测模型参考：<https://github.com/alexhuangziquan-dev/yolo-v13-with_segment>

## 📝 引用

如果本项目对你有帮助，欢迎 star ⭐！

```bibtex
@misc{xu2026garbage,
  author = {Xu, Kaiwen},
  title  = {Garbage Classification \& Detection: MobileNetV2 + YOLOv13},
  year   = {2026},
  url    = {https://github.com/Kevin-XX/garbage}
}
```

参考论文：
- Sandler M, Howard A, et al. *MobileNetV2: Inverted Residuals and Linear Bottlenecks.* CVPR 2018.

## 📜 开源协议

本项目基于 [MIT License](LICENSE) 开源。
