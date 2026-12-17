# -*- coding: utf-8 -*-

import numpy as np, matplotlib.pyplot as plt
A = np.diag(np.arange(10, 21))
plt.figure(figsize=(10, 4))
plt.subplot(121)
plt.spy(A, marker=’*’)
plt.title("Showing Matrix using Symbols")
plt.subplot(122)
im = plt.imshow(A, cmap=’summer’) # colour map
plt.title("Showing Matrix using Colour Map")
plt.colorbar(im, shrink=0.9)
colour bar
plt.show()
