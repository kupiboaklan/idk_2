# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt

a = 4
theta = np.linspace(0, 2*np.pi,100+1)
r = a*np.cos(theta)
#r = np.ones(101) 

plt.figure(figsize= (4,6))
ax1 = plt.subplot(111, projection = "3d",  elev=45,azim=45,roll=45)



# 3. Draw custom X, Y, Z axis arrows passing through (0, 0, 0)
axis_len = 15
ax1.quiver(-axis_len, 0, 0, 2*axis_len, 0, 0, color='black', arrow_length_ratio=0.08)
ax1.quiver(0, -axis_len, 0, 0, 2*axis_len, 0, color='red', arrow_length_ratio=0.08)
ax1.quiver(0, 0, -axis_len, 0, 0, 2*axis_len, color='blue', arrow_length_ratio=0.08)


plt.plot(2*theta,r)
plt.plot(2*theta,r,"r--")
ax1.set(xlabel="x",
        ylabel="y",
        zlabel="z",
        xticks=[0,4],
        yticks=[0,4],
        zticks=[0,4]
        )


plt.show()
#ax = fig.add_subplot(111, polar ="true")