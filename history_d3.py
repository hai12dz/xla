import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

def threshold_segmentation(image_path, T):
    # 1) Đọc ảnh xám dạng numpy
    img = np.array(Image.open(image_path).convert("L"))

    # 2) Tính và hiển thị histogram
    hist = np.zeros(256, dtype=int)
    for row in img:
        for px in row:
            hist[px] += 1
    plt.figure(figsize=(12,4))
    plt.bar(np.arange(256), hist)
    plt.title("Histogram mức xám")
    plt.show()

    # 4) Phân vùng theo ngưỡng T
    segmented = np.where(img >= T, 255, 0).astype(np.uint8)

    # 5) Hiển thị ảnh
    plt.figure(figsize=(10,5))
    plt.subplot(1,2,1)
    plt.imshow(img, cmap='gray')
    plt.title("Ảnh gốc")

    plt.subplot(1,2,2)
    plt.imshow(segmented, cmap='gray')
    plt.title(f"Ảnh phân vùng (T = {T})")

    plt.show()

    return segmented

# Chọn ngưỡng T bằng cách nhìn histogram ví dụ T=120
threshold_segmentation("inputs/bundau.jpg", T=120)
