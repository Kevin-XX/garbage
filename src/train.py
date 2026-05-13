# -*- coding: utf-8 -*-
"""
基于 MobileNetV2 迁移学习的校园垃圾分类训练脚本
=================================================

数据集结构（Kaggle: asdasdasasdas/garbage-classification）：
    garbage-classification/
        cardboard/   # 纸板
        glass/       # 玻璃
        metal/       # 金属
        paper/       # 纸张
        plastic/     # 塑料
        trash/       # 其他/不可回收

运行：
    python train.py
"""
import os
import time
import json
import argparse
import torch
import torch.nn as nn
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader, Subset


def parse_args():
    parser = argparse.ArgumentParser(description='MobileNetV2 校园垃圾分类训练')
    parser.add_argument('--data_dir', type=str, default='garbage-classification',
                        help='数据集根目录')
    parser.add_argument('--epochs', type=int, default=10, help='训练轮数')
    parser.add_argument('--batch_size', type=int, default=16, help='批大小')
    parser.add_argument('--lr', type=float, default=1e-3, help='学习率')
    parser.add_argument('--img_size', type=int, default=128, help='输入尺寸')
    parser.add_argument('--save_path', type=str, default='best_model.pth',
                        help='最优模型保存路径')
    parser.add_argument('--device', type=str, default='cpu', help='cpu / cuda')
    parser.add_argument('--log_path', type=str, default='train_log.json',
                        help='训练日志输出（JSON）')
    return parser.parse_args()


def build_transforms(img_size: int):
    """构建训练 / 验证两套数据增强管线"""
    train_transform = transforms.Compose([
        transforms.Resize((img_size, img_size)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                             std=[0.229, 0.224, 0.225]),
    ])
    val_transform = transforms.Compose([
        transforms.Resize((img_size, img_size)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                             std=[0.229, 0.224, 0.225]),
    ])
    return train_transform, val_transform


def split_dataset(data_dir: str, train_transform, val_transform, val_ratio: float = 0.2):
    """加载 ImageFolder 并按比例划分训练/验证集（两份不同 transform）"""
    train_data = datasets.ImageFolder(data_dir, transform=train_transform)
    val_data = datasets.ImageFolder(data_dir, transform=val_transform)
    class_names = train_data.classes
    print(f'[INFO] 类别: {class_names}')

    n_total = len(train_data)
    n_train = int(n_total * (1 - val_ratio))
    indices = torch.randperm(n_total).tolist()
    train_idx = indices[:n_train]
    val_idx = indices[n_train:]
    train_set = Subset(train_data, train_idx)
    val_set = Subset(val_data, val_idx)
    print(f'[INFO] 训练样本: {len(train_set)} | 验证样本: {len(val_set)}')
    return train_set, val_set, class_names


def build_model(num_classes: int):
    """加载 ImageNet 预训练 MobileNetV2，冻结 backbone，仅微调分类头"""
    model = models.mobilenet_v2(weights='IMAGENET1K_V1')
    for param in model.features.parameters():
        param.requires_grad = False
    model.classifier[1] = nn.Linear(model.last_channel, num_classes)
    return model


def train_one_epoch(model, loader, criterion, optimizer, device):
    model.train()
    total_loss, correct, total = 0.0, 0, 0
    for imgs, labels in loader:
        imgs = imgs.to(device)
        labels = labels.to(device)
        optimizer.zero_grad()
        outputs = model(imgs)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        total_loss += loss.item() * imgs.size(0)
        correct += (outputs.argmax(1) == labels).sum().item()
        total += imgs.size(0)
    return total_loss / total, correct / total


@torch.no_grad()
def evaluate(model, loader, criterion, device):
    model.eval()
    total_loss, correct, total = 0.0, 0, 0
    for imgs, labels in loader:
        imgs = imgs.to(device)
        labels = labels.to(device)
        outputs = model(imgs)
        loss = criterion(outputs, labels)
        total_loss += loss.item() * imgs.size(0)
        correct += (outputs.argmax(1) == labels).sum().item()
        total += imgs.size(0)
    return total_loss / total, correct / total


def main():
    args = parse_args()
    device = torch.device(args.device)
    print(f'[INFO] 使用设备: {device}')

    train_t, val_t = build_transforms(args.img_size)
    if not os.path.isdir(args.data_dir):
        raise FileNotFoundError(
            f'未找到数据集目录 {args.data_dir}\n'
            f'请从 Kaggle 下载 asdasdasasdas/garbage-classification 并解压到该路径。')
    train_set, val_set, class_names = split_dataset(args.data_dir, train_t, val_t)

    train_loader = DataLoader(train_set, batch_size=args.batch_size,
                              shuffle=True, num_workers=0)
    val_loader = DataLoader(val_set, batch_size=args.batch_size,
                            shuffle=False, num_workers=0)

    model = build_model(len(class_names)).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.classifier.parameters(), lr=args.lr)

    best_acc = 0.0
    history = []
    for epoch in range(1, args.epochs + 1):
        t0 = time.time()
        tr_loss, tr_acc = train_one_epoch(model, train_loader, criterion, optimizer, device)
        val_loss, val_acc = evaluate(model, val_loader, criterion, device)
        elapsed = time.time() - t0
        print(f'Epoch [{epoch:02d}/{args.epochs}] '
              f'Loss={tr_loss:.4f} TrainAcc={tr_acc:.4f} '
              f'ValLoss={val_loss:.4f} ValAcc={val_acc:.4f} '
              f'Time={elapsed:.1f}s')
        history.append({
            'epoch': epoch,
            'train_loss': round(tr_loss, 4),
            'train_acc': round(tr_acc, 4),
            'val_loss': round(val_loss, 4),
            'val_acc': round(val_acc, 4),
            'time_sec': round(elapsed, 1),
        })
        if val_acc > best_acc:
            best_acc = val_acc
            torch.save({
                'state_dict': model.state_dict(),
                'class_names': class_names,
                'img_size': args.img_size,
            }, args.save_path)
            print(f'  → 已保存最佳模型 ValAcc={best_acc:.4f}')

    with open(args.log_path, 'w', encoding='utf-8') as f:
        json.dump({'history': history,
                   'best_val_acc': round(best_acc, 4),
                   'class_names': class_names}, f, ensure_ascii=False, indent=2)
    print(f'[DONE] 最佳验证准确率: {best_acc:.4f}，模型保存于 {args.save_path}')


if __name__ == '__main__':
    main()
