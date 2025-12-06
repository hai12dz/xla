import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
def multi_threshold(image_path, T1, T2):
    img = Image.open(image_path).convert("L")
    img_np = np.array(img)
    hist = np.zeros(256, dtype=int)
    for row in img_np:
        for pixel in row:
            hist[pixel] += 1
    segmented = np.zeros_like(img_np)
    segmented[img_np < T1] = 0
    segmented[(img_np >= T1) & (img_np < T2)] = 128
    segmented[img_np >= T2] = 255

    plt.figure(figsize=(12, 6))

    plt.subplot(1, 3, 1)
    plt.imshow(img_np, cmap='gray')
    plt.title("Ảnh gốc")

    plt.subplot(1, 3, 2)
    plt.imshow(segmented, cmap='gray')
    plt.title("Ảnh sau phân vùng")

    plt.tight_layout()
    plt.show()
    return segmented
segmented = multi_threshold(r"inputs/bundau.jpg" , 80, 150)