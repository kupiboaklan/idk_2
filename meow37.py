# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt
import numpy as np

# 1. Create a 2D grid
x = np.linspace(-3, 3, 15)
y = np.linspace(-3, 3, 15)
X, Y = np.meshgrid(x, y)

# 2. Define the vector field (circular rotation)
U = -Y
V = X
magnitude = np.hypot(U, V)  # Speed/length at each point

# 3. Create side-by-side subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))

# Left plot: quiver()
q = ax1.quiver(X, Y, U, V, magnitude, cmap='viridis')
ax1.set_title('quiver(): Discrete Arrows at Grid Points')
ax1.set_xlabel('X')
ax1.set_ylabel('Y')
ax1.set_aspect('equal')
fig.colorbar(q, ax=ax1, label='Magnitude')

# Right plot: streamplot()
s = ax2.streamplot(
    X, Y, U, V, color=magnitude, cmap='viridis', linewidth=1.5, density=1.2
)
ax2.set_title('streamplot(): Continuous Flow Paths')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.set_aspect('equal')
fig.colorbar(s.lines, ax=ax2, label='Magnitude')

plt.tight_layout()
plt.show()

