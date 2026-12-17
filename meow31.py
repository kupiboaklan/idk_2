# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt

img = np.random.rand(10, 10)
layouts = [None, "tight", "constrained", "compressed"]

for mode in layouts:
    fig, axs = plt.subplots(1, 2, figsize=(6, 3), layout=mode)
    fig.suptitle(f'layout="{mode}"', fontsize=14, fontweight="bold")
    
    for i, ax in enumerate(axs):
        # imshow forces a fixed 1:1 square aspect ratio
        im = ax.imshow(img, cmap="viridis")
        ax.set_title(f"Subplot {i+1}\nLong Title")
        ax.set_xlabel("X Axis Label")
        ax.set_ylabel("Y Axis Label")
        
    fig.colorbar(im, ax=axs, shrink=0.8)

plt.show()
