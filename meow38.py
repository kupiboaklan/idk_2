# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
#import numpy as np

fig = plt.figure(figsize=(4,4))
ax=fig.add_subplot()

# (1,2) to (4,5)
ax.quiver(1, 2, 3, 3, scale=10)
ax.set_xlim(0,10)
ax.set_ylim(0,10)
ax.scatter(4,5)