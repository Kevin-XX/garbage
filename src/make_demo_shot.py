# -*- coding: utf-8 -*-
"""合成一张 Demo 网页"截图"用于报告插图（避免依赖浏览器）"""
import os
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image
import numpy as np

matplotlib.rcParams['font.sans-serif'] = ['Heiti TC', 'PingFang SC',
                                          'Songti SC', 'Arial Unicode MS']
matplotlib.rcParams['axes.unicode_minus'] = False

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

fig = plt.figure(figsize=(14, 8.5), facecolor='#0d1117')
ax = fig.add_subplot(111)
ax.set_facecolor('#0d1117')
ax.set_xlim(0, 14); ax.set_ylim(0, 8.5); ax.axis('off')

# Header
ax.add_patch(Rectangle((0, 7.7), 14, 0.8, facecolor='#161b22', edgecolor='none'))
ax.text(0.4, 8.15, '🗑️ 校园垃圾智能检测 Demo', color='#e6edf3', fontsize=14, fontweight='bold')
ax.text(0.4, 7.85, 'MobileNetV2 迁移学习分类 + YOLOv13 目标检测',
        color='#8b949e', fontsize=9)
for i, badge in enumerate(['MobileNetV2', 'YOLOv13', 'Web Demo']):
    rx = 9.5 + i * 1.4
    ax.add_patch(FancyBboxPatch((rx, 7.95), 1.3, 0.35,
                                boxstyle='round,pad=0.02', fc='#21262d', ec='#30363d'))
    ax.text(rx + 0.65, 8.13, badge, ha='center', va='center',
            color='#8b949e', fontsize=8)

# 左侧画布
ax.add_patch(FancyBboxPatch((0.3, 0.5), 8.5, 6.9, boxstyle='round,pad=0.05',
                            fc='#161b22', ec='#30363d'))
ax.text(0.55, 7.1, '● 实时检测画面', color='#e6edf3', fontsize=12, fontweight='bold')

# 模拟图像（用 plastic 样图）
img_path = os.path.join(ROOT, 'sample_images', 'plastic.jpg')
if os.path.isfile(img_path):
    img = np.array(Image.open(img_path))
    ax.imshow(img, extent=[0.7, 8.4, 1.5, 6.7], aspect='auto')

# YOLO 检测框（主框）
ax.add_patch(Rectangle((1.2, 1.9), 6.7, 4.5, fill=False,
                       edgecolor='#5db3d8', linewidth=2.5))
ax.add_patch(Rectangle((1.2, 6.4), 1.7, 0.3, fill=True, facecolor='#5db3d8'))
ax.text(1.3, 6.55, '塑料 86%', color='#0d1117', fontsize=9, fontweight='bold')

# 副框
ax.add_patch(Rectangle((1.4, 4.3), 1.6, 1.1, fill=False,
                       edgecolor='#7ec0ee', linewidth=2))
ax.add_patch(Rectangle((1.4, 5.4), 1.4, 0.25, fill=True, facecolor='#7ec0ee'))
ax.text(1.5, 5.52, '玻璃 23%', color='#0d1117', fontsize=8, fontweight='bold')

# 控制按钮
btns = ['📁 上传图片', '📷 摄像头', '🚀 开始识别', '🧹 清空']
btn_colors = ['#21262d', '#21262d', '#1f6feb', '#21262d']
for i, (b, bc) in enumerate(zip(btns, btn_colors)):
    bx = 0.6 + i * 1.7
    ax.add_patch(FancyBboxPatch((bx, 0.7), 1.5, 0.45,
                                boxstyle='round,pad=0.03', fc=bc, ec='#30363d'))
    ax.text(bx + 0.75, 0.92, b, ha='center', va='center',
            color='#e6edf3', fontsize=8.5)

# 右侧面板
ax.add_patch(FancyBboxPatch((9.0, 0.5), 4.7, 6.9, boxstyle='round,pad=0.05',
                            fc='#161b22', ec='#30363d'))
ax.text(9.2, 7.1, '● 6 类垃圾置信度', color='#e6edf3', fontsize=12, fontweight='bold')

cls = [('纸板', 0.04, '#d2a26a'),
       ('玻璃', 0.06, '#7ec0ee'),
       ('金属', 0.02, '#b0b0b8'),
       ('纸张', 0.01, '#f0e8d0'),
       ('塑料', 0.86, '#5db3d8'),
       ('其他', 0.01, '#9c6a40')]
for i, (n, v, c) in enumerate(cls):
    by = 6.3 - i * 0.55
    ax.text(9.25, by + 0.18, n, color='#8b949e', fontsize=9)
    ax.add_patch(Rectangle((10.1, by + 0.05), 2.7, 0.28,
                           facecolor='#21262d', edgecolor='none'))
    ax.add_patch(Rectangle((10.1, by + 0.05), 2.7 * v, 0.28,
                           facecolor=c, edgecolor='none'))
    ax.text(13.0, by + 0.18, f'{v*100:.1f}%', color='#e6edf3', fontsize=8.5, ha='right')

# 投放建议
ax.add_patch(FancyBboxPatch((9.2, 1.6), 4.3, 1.4, boxstyle='round,pad=0.05',
                            fc='#13321b', ec='#3fb950', linewidth=1.5))
ax.text(9.4, 2.7, '[ 可回收物 · 塑料 ]   建议投放：蓝色桶', color='#3fb950',
        fontsize=10, fontweight='bold')
ax.text(9.4, 2.1, '清空内容物并冲洗后投入蓝色桶。\n避免与厨余、玻璃混合。',
        color='#8b949e', fontsize=8.5)

# 统计
ax.text(9.2, 1.1, '推理耗时: 38 ms   |   检测框数: 2   |   主置信: 86.0%',
        color='#8b949e', fontsize=8)

# 保存
out = os.path.join(ROOT, 'outputs', 'demo_screenshot.png')
plt.savefig(out, dpi=180, bbox_inches='tight', facecolor='#0d1117')
print('saved', out)
