# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt

k=10
x = np.linspace(-100, 100,100+1)
y = x.copy()
X,Y=np.meshgrid(x,y)
#Z = np.zeros((len(x),len(y)))

A = np.array([[1,1],[1,1.0001]])
length_x = np.sqrt(X**2 + Y**2)
length_Ax = np.sqrt((A[0,0]*X+A[0,1]*Y )**2 + (A[1,0]*X+A[1,1]*Y )**2)
Z = length_Ax/ length_x

fig = plt.figure(figsize =(5,5))
ax1 = fig.add_subplot(projection = "3d" )
ax1.set_zlabel("z")

ax1.plot_surface(X,Y,Z, alpha=0.4)
plt.show()