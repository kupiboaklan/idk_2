# -*- coding: utf-8 -*-

import numpy as np

def f(x): 
    return np.exp(-x) * np.sin(x**2) 

order = 11
a = 0
b = 2

R = np.zero((order,order))
h = b-a
R[0,0] = h * (f(a)+f(b))/2 # first

for i in range (1 , order):
    # Trapezoidal Approximation Step
    for j in range (i ,2**(i-1) + 1):
        R[i,0] += h * f(a + (j-0.5) * h ) /2.0
    # Extrapolating step
    for j in range (1 , i +1):
        R[i,j] = R[i,j-1]+     (R[i,j-1]-R[i-1,j-1])/(4**j-1)
    h=h/2.0
    
