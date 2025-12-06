import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import random

def median_filter_demo(image_path):
    # 1) Đọc ảnh xám
    img = np.array(Image.open(image_path).convert("L"))

    # 2) Tự pad ảnh (replicate-padding)
    pad = 1
    h, w = img.shape
    padded = np.zeros((h+2, w+2), dtype=np.uint8)
    padded[1:h+1, 1:w+1] = img
    padded[:, 0] = padded[:, 1]
    padded[:, -1] = padded[:, -2]
    padded[0, :] = padded[1, :]
    padded[-1, :] = padded[-2, :]

    # 4) Thêm nhiễu salt & pepper 5-10%
    noisy = img.copy()
    num = int(img.size * 0.08)
    for _ in range(num):
        x = random.randint(0, h - 1)
        y = random.randint(0, w - 1)
        noisy[x, y] = 0 if random.random() < 0.5 else 255

    # 3) Median filter 3×3
    denoised = np.zeros_like(img)
    for i in range(h):
        for j in range(w):
            region = padded[i:i+3, j:j+3].flatten()
            denoised[i, j] = np.median(region)

    # 5) Hiển thị ảnh
    plt.figure(figsize=(15, 5))
    plt.subplot(1, 3, 1)
    plt.imshow(img, cmap='gray')
    plt.title("Ảnh gốc")

    plt.subplot(1, 3, 2)
    plt.imshow(noisy, cmap='gray')
    plt.title("Ảnh thêm nhiễu S&P")

    plt.subplot(1, 3, 3)
    plt.imshow(denoised, cmap='gray')
    plt.title("Sau lọc median")

    plt.show()


median_filter_demo("inputs/bundau.jpg")
