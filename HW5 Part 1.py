# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 20:17:21 2026

@author: bryba
"""

import numpy as np
import matplotlib.pyplot as pp

# Constants
A = 10.0      # V/m
a = 2.0       # m
k = 0.4       # 1/m

# Spatial grid
x = np.arange(0, 10.1, 0.1)   # x from 0 to 10 m with spacing 0.1 m

# Electric field
E = A * np.cos(np.pi * x / a) * np.exp(-k * x)

# Plot
pp.figure(figsize=(8, 5))
pp.plot(x, E, linewidth=2, color='blue')

pp.title('Damped Electric Field Along a Waveguide')
pp.xlabel('Position x (m)')
pp.ylabel('Electric Field E(x) (V/m)')
pp.grid(True)

pp.show()