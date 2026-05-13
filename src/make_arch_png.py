# -*- coding: utf-8 -*-
"""用 matplotlib 直接绘制 MobileNetV2 网络结构图为 PNG（替代 SVG）"""
import os
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

matplotlib.rcParams['font.sans-serif'] = ['Heiti TC', 'Songti SC',
                                          'PingFang SC', 'Arial Unicode MS',
                                          'SimHei', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

fig, ax = plt.subplots(figsize=(13, 4.8))
ax.set_xlim(0, 13); ax.set_ylim(0, 4.8); ax.axis('off')

ax.text(6.5, 4.4, 'MobileNetV2 迁移学习 · 校园垃圾 6 分类',
        ha='center', fontsize=15, fontweight='bold')

def box(x, y, w, h, color, text, sub=None, txt_color='white'):
    rect = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.04,rounding_size=0.1',
                          fc=color, ec='#333', linewidth=1.0)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2 + (0.18 if sub else 0), text,
            ha='center', va='center', fontsize=11, fontweight='bold', color=txt_color)
    if sub:
        ax.text(x + w/2, y + h/2 - 0.22, sub,
                ha='center', va='center', fontsize=9, color=txt_color)

def arrow(x1, y1, x2, y2):
    a = FancyArrowPatch((x1, y1), (x2, y2),
                        arrowstyle='-|>', mutation_scale=14,
                        color='#444', linewidth=1.5)
    ax.add_patch(a)

# 输入
box(0.2, 1.6, 1.5, 1.6, '#dddddd', '输入图像', '3×128×128', txt_color='#222')
arrow(1.7, 2.4, 2.2, 2.4)

# Conv 3x3
box(2.2, 1.6, 1.6, 1.6, '#4C72B0', 'Conv 3×3', 'stride 2 · 32ch\nBN+ReLU6')
arrow(3.8, 2.4, 4.3, 2.4)

# Inverted residual blocks
box(4.3, 1.0, 4.0, 2.8, '#55A868', 'Inverted Residual ×17',
    'depthwise+pointwise\nlinear bottleneck\n[ frozen · ImageNet ]')
arrow(8.3, 2.4, 8.8, 2.4)

# GAP
box(8.8, 1.7, 1.4, 1.4, '#777777', 'Global', 'AvgPool\n→1280-d')
arrow(10.2, 2.4, 10.7, 2.4)

# Linear head
box(10.7, 1.4, 2.2, 2.0, '#DD3C3C', '分类头 Linear',
    '1280 → 6\nSoftmax\n[ trainable ]')

# 输出色块
classes = [('纸板','#d2a26a'), ('玻璃','#7ec0ee'), ('金属','#b0b0b8'),
           ('纸张','#f0e8d0'), ('塑料','#5db3d8'), ('其他','#9c6a40')]
ax.text(0.6, 0.55, '输出 6 类置信度：', fontsize=10)
for i, (n, c) in enumerate(classes):
    rx = 3.0 + i * 1.55
    rect = FancyBboxPatch((rx, 0.3), 1.4, 0.5, boxstyle='round,pad=0.02',
                          fc=c, ec='#555', linewidth=0.8)
    ax.add_patch(rect)
    ax.text(rx + 0.7, 0.55, n, ha='center', va='center',
            fontsize=10, color='white' if n in ('其他',) else '#222')

out = os.path.join(ROOT, 'outputs', 'arch.png')
plt.tight_layout()
plt.savefig(out, dpi=180, bbox_inches='tight', facecolor='white')
print('saved', out)
