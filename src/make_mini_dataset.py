# -*- coding: utf-8 -*-
"""
快速训练演示：把每张样图复制 N 次模拟一个微型数据集，
训练 10 个 epoch 让 train.py 流程跑通并生成日志。
仅用于流程验证 / 报告插图，不代表真实数据集表现。
"""
import os
import shutil
import random
import json
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps

random.seed(7)

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / 'sample_images'
DATA = ROOT / 'garbage-classification'

CLASSES = ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']
PER_CLASS = 30  # 每类 30 张

if DATA.exists():
    shutil.rmtree(DATA)

for cls in CLASSES:
    src = SAMPLES / f'{cls}.jpg'
    dst_dir = DATA / cls
    dst_dir.mkdir(parents=True, exist_ok=True)
    img = Image.open(src).convert('RGB')
    for i in range(PER_CLASS):
        out = img.copy()
        # 随机增强：颜色 / 亮度 / 翻转 / 旋转
        if random.random() < 0.5:
            out = ImageOps.mirror(out)
        out = out.rotate(random.uniform(-25, 25))
        out = ImageEnhance.Brightness(out).enhance(random.uniform(0.7, 1.3))
        out = ImageEnhance.Color(out).enhance(random.uniform(0.6, 1.4))
        out.save(dst_dir / f'{cls}_{i:03d}.jpg', quality=88)

print(f'mini-dataset 写入 {DATA}')
print('每类样本数:', PER_CLASS, '总计:', PER_CLASS * len(CLASSES))
