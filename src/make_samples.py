# -*- coding: utf-8 -*-
"""
生成 6 张示例图（cardboard / glass / metal / paper / plastic / trash），
用于演示 predict.py 流程。每张图模拟该类别的代表物体（颜色/纹理）。

注意：这些是占位演示图。实际项目中应用 Kaggle 真实数据训练后再推理。
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random

OUT = os.path.join(os.path.dirname(__file__), '..', 'sample_images')
os.makedirs(OUT, exist_ok=True)

random.seed(42)


def base(color):
    img = Image.new('RGB', (320, 320), color)
    return img


def draw_cardboard():
    img = base((196, 154, 108))
    d = ImageDraw.Draw(img)
    for y in range(0, 320, 18):
        d.line([(0, y), (320, y)], fill=(170, 130, 88), width=2)
    d.rectangle([40, 40, 280, 280], outline=(120, 80, 50), width=4)
    d.line([(40, 160), (280, 160)], fill=(120, 80, 50), width=3)
    return img, '纸板'


def draw_glass():
    img = base((210, 230, 235))
    d = ImageDraw.Draw(img)
    d.ellipse([80, 60, 240, 280], fill=(170, 210, 220), outline=(90, 130, 150), width=4)
    d.ellipse([110, 90, 210, 200], fill=(220, 240, 245))
    d.line([(140, 110), (160, 180)], fill='white', width=6)
    return img, '玻璃瓶'


def draw_metal():
    img = base((175, 175, 185))
    d = ImageDraw.Draw(img)
    for i in range(0, 320, 6):
        c = 150 + (i % 24)
        d.line([(0, i), (320, i)], fill=(c, c, c + 5), width=2)
    d.rectangle([60, 80, 260, 260], fill=(190, 190, 200), outline=(80, 80, 90), width=5)
    d.rectangle([80, 100, 240, 130], fill=(160, 160, 170))
    return img, '金属罐'


def draw_paper():
    img = base((250, 248, 235))
    d = ImageDraw.Draw(img)
    d.rectangle([40, 30, 280, 290], fill='white', outline=(150, 150, 150), width=2)
    for y in range(60, 280, 22):
        d.line([(60, y), (260, y)], fill=(120, 120, 120), width=2)
    return img, '纸张'


def draw_plastic():
    img = base((230, 240, 250))
    d = ImageDraw.Draw(img)
    d.rectangle([110, 60, 210, 270], fill=(120, 180, 220), outline=(60, 110, 160), width=4)
    d.rectangle([130, 40, 190, 80], fill=(60, 110, 160))
    d.ellipse([130, 130, 190, 160], fill=(255, 255, 255, 0), outline='white', width=3)
    return img, '塑料瓶'


def draw_trash():
    img = base((90, 80, 70))
    d = ImageDraw.Draw(img)
    for _ in range(120):
        x, y = random.randint(0, 320), random.randint(0, 320)
        r = random.randint(4, 14)
        c = (random.randint(40, 160), random.randint(40, 130), random.randint(30, 110))
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    return img, '其他垃圾'


for fn, name in [
    (draw_cardboard, 'cardboard'),
    (draw_glass, 'glass'),
    (draw_metal, 'metal'),
    (draw_paper, 'paper'),
    (draw_plastic, 'plastic'),
    (draw_trash, 'trash'),
]:
    img, cn = fn()
    img = img.filter(ImageFilter.SMOOTH)
    p = os.path.join(OUT, f'{name}.jpg')
    img.save(p, quality=92)
    print('saved', p)
