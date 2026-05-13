# -*- coding: utf-8 -*-
"""
基于 MobileNetV2 的校园垃圾分类推理脚本
=========================================
读取训练保存的 best_model.pth，对单张图片进行类别预测并可视化保存。

用法：
    python predict.py --image test.jpg
    python predict.py --image test.jpg --weights best_model.pth --out result.jpg
"""
import os
import argparse
import torch
import torch.nn as nn
from torchvision import transforms, models
from PIL import Image
import matplotlib
import matplotlib.pyplot as plt

matplotlib.rcParams['font.sans-serif'] = ['Heiti TC', 'Songti SC',
                                          'PingFang SC', 'Arial Unicode MS',
                                          'SimHei', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False

CLASS_LABELS_CN = {
    'cardboard': '纸板',
    'glass':     '玻璃',
    'metal':     '金属',
    'paper':     '纸张',
    'plastic':   '塑料',
    'trash':     '其他垃圾',
}


def parse_args():
    parser = argparse.ArgumentParser('MobileNetV2 垃圾分类推理')
    parser.add_argument('--image', type=str, default='test.jpg', help='待预测图片路径')
    parser.add_argument('--weights', type=str, default='best_model.pth',
                        help='已训练的模型权重')
    parser.add_argument('--out', type=str, default='result.jpg', help='可视化输出路径')
    parser.add_argument('--img_size', type=int, default=128)
    parser.add_argument('--device', type=str, default='cpu')
    return parser.parse_args()


def load_model(weights_path: str, num_classes: int, device):
    model = models.mobilenet_v2(weights=None)
    model.classifier[1] = nn.Linear(model.last_channel, num_classes)
    if os.path.isfile(weights_path):
        ckpt = torch.load(weights_path, map_location=device)
        if isinstance(ckpt, dict) and 'state_dict' in ckpt:
            model.load_state_dict(ckpt['state_dict'])
            class_names = ckpt.get('class_names')
            img_size = ckpt.get('img_size', 128)
        else:
            model.load_state_dict(ckpt)
            class_names, img_size = None, 128
    else:
        print(f'[WARN] 未找到权重 {weights_path}，使用 ImageNet 预训练 backbone + 随机初始化分类头进行演示。')
        class_names, img_size = None, 128
    return model.to(device).eval(), class_names, img_size


def main():
    args = parse_args()
    device = torch.device(args.device)

    default_classes = ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']
    model, class_names, img_size = load_model(args.weights, len(default_classes), device)
    if class_names is None:
        class_names = default_classes
    img_size = img_size or args.img_size

    transform = transforms.Compose([
        transforms.Resize((img_size, img_size)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                             std=[0.229, 0.224, 0.225]),
    ])

    img = Image.open(args.image).convert('RGB')
    tensor = transform(img).unsqueeze(0).to(device)

    with torch.no_grad():
        logits = model(tensor)
        probs = torch.softmax(logits, dim=1)[0]
        pred_idx = int(probs.argmax().item())

    label_en = class_names[pred_idx]
    label_cn = CLASS_LABELS_CN.get(label_en, label_en)
    confidence = probs[pred_idx].item()

    print(f'预测类别：{label_en} ({label_cn})')
    print(f'置信度  ：{confidence:.2%}')
    print('类别概率分布：')
    for i, c in enumerate(class_names):
        print(f'  {c:10s} {CLASS_LABELS_CN.get(c, c):4s} : {probs[i].item():.2%}')

    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    axes[0].imshow(img)
    axes[0].axis('off')
    axes[0].set_title(f'预测：{label_cn}\n置信度：{confidence:.2%}', fontsize=14)

    cn_names = [CLASS_LABELS_CN.get(c, c) for c in class_names]
    bars = axes[1].barh(cn_names, [probs[i].item() for i in range(len(class_names))],
                        color='#4C72B0')
    bars[pred_idx].set_color('#DD3C3C')
    axes[1].set_xlim(0, 1)
    axes[1].set_xlabel('概率')
    axes[1].set_title('六类概率分布')
    for i, p in enumerate([probs[i].item() for i in range(len(class_names))]):
        axes[1].text(p + 0.01, i, f'{p:.1%}', va='center', fontsize=10)
    plt.tight_layout()
    plt.savefig(args.out, dpi=150)
    print(f'[DONE] 结果已保存到 {args.out}')


if __name__ == '__main__':
    main()
