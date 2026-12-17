# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt

# 1. Sample data
x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 50]
temperatures = [15, 22, 30, 35, 42]  # These numbers decide the color

fig, ax = plt.subplots()

# 2. Create the plot (this returns the "mappable" object)
mappable = ax.scatter(x, y, c=temperatures, cmap='coolwarm', s=200)

# 3. Pass that mappable object straight into colorbar()
fig.colorbar(mappable, ax=ax, label='Temperature (°C)')

plt.show()
