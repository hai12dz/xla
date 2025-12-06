import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

def histogram_equalization(image_path):
    # 1) Đọc ảnh xám
    img = Image.open(image_path).convert("L")
    img_np = np.array(img)

    # 2) Tính histogram
    hist = np.zeros(256, dtype=int)
    for row in img_np:
        for pixel in row:
            hist[pixel] += 1

    # 3) Tính CDF
    cdf = np.zeros(256, dtype=int)
    cumulative = 0
    for i in range(256):
        cumulative += hist[i]
        cdf[i] = cumulative

    # 4) Cân bằng histogram (đúng 4 dòng như đề)
    cdf_max = cdf[-1]
    new_levels = np.zeros(256, dtype=np.uint8)
    for k in range(256):
        new_levels[k] = round(cdf[k] / cdf_max * 255)

    # Tạo ảnh đã cân bằng
    equalized = new_levels[img_np]

    # 5) Hiển thị ảnh
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    plt.imshow(img_np, cmap='gray')
    plt.title("Ảnh gốc")

    plt.subplot(1, 2, 2)
    plt.imshow(equalized, cmap='gray')
    plt.title("Ảnh sau cân bằng histogram")
    plt.show()

    return equalized

equalized = histogram_equalization("inputs/bundau.jpg")
