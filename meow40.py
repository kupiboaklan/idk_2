# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
import matplotlib as mpl

# 1. Create a small figure sized specifically for the bar
fig, ax = plt.subplots(figsize=(6, 1))

# 2. Define the colormap and the min/max range
cmap = mpl.cm.viridis
norm = mpl.colors.Normalize(vmin=0, vmax=100)

# 3. Create a dummy mappable and draw the colorbar into the axis
sm = mpl.cm.ScalarMappable(norm=norm, cmap=cmap)
fig.colorbar(sm, cax=ax, orientation='horizontal', label='Intensity')

plt.show()
