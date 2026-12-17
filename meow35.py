# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
import numpy as np

# 1. Load the image directly using Matplotlib
image_path = r"C:\Users\ASUS\Desktop\PLAN_project\11_plan_3_october_2026_Scientific Computing__UECM1703\python\Screenshot 2026-11-12 160652.png"
img_np = plt.imread(image_path)  

# Keep only the first 3 channels (R, G, B) in case the PNG has a 4th Alpha channel
img_np = img_np[:, :, :3]

# 2. Apply the required grayscale formula:
# Grayscale = 0.2989 * R + 0.5870 * G + 0.1140 * B
R = img_np[:, :, 0]
G = img_np[:, :, 1]
B = img_np[:, :, 2]

gray_np = 0.2989 * R + 0.5870 * G + 0.1140 * B

# 3. Create the Matplotlib figure with subplots
fig, axes = plt.subplots(1, 2, figsize=(14, 7))

# Left Subplot: Coloured Image
axes[0].imshow(img_np)
axes[0].set_title("Coloured Image")
axes[0].axis('off')

# Right Subplot: Gray Image
axes[1].imshow(gray_np, cmap='gray')
axes[1].set_title("Gray Image")
axes[1].axis('off')

plt.show()


#imread()
#imshow()
