# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt

k=3
X = np.linspace(-k,k,100+1)
Y = np.linspace(-k,k,100+1)
x,y = np.meshgrid(X,Y)
z = np.sin(x**2) * np.cos(y**2)

plt.figure(figsize=(18,18),layout= "compressed"   )

ax= plt.subplot(221) # It can do in 2d
ax= ax.contourf(x,y,z,label="contourf")
ax=plt.colorbar(ax)


ax2=plt.subplot(222, projection="3d")
ax2.plot_surface(x,y,z,label="Surface")

ax3=plt.subplot(223) # It can do in 2d
ax3=ax3.contour(x,y,z,label="Contour")
plt.colorbar(ax3)

ax4 = plt.subplot(2,2,4, projection="3d")
ax4.plot_wireframe(x,y,z,label="Wireframe")


ax4.legend()
ax2.legend()

ax.set_title("Contourf",   y=-0.24)
ax2.set_title("Surface",   y=-0.12)
ax3.set_title("Contour",   y=-0.12)
ax4.set_title("Wireframe", y=-0.12)

plt.show()
np.vectorize()


'''
ax.set(
    title="My Graph" 
    
    xlabel="x",                                 
    ylabel="y",                                
    zlabel="z",                                 
    
    #number
    xticks=[1,2,3],        
    yticks=[1,2,3],    
    
    #alphabet
    xticklabels=["one", "two", "three"]  
    yticklabels=["one", "two", "three"]   
    ###very important write "xticks()", then only can write "xticklabels()"
    
    xlim=(0, 10) 
    ylim=(0, 10)   
    
    #rare to use
    #label="graph name"
)
'''