# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 22:25:02 2026

@author: bryba
"""

import numpy as np
import matplotlib.pyplot as pp

# Constants
A = 10.0
a = 2.0
k = 0.4

# Grid
dx = 0.1
x = np.arange(0, 10 + dx, dx)

# Electric field
E = A * np.cos(np.pi*x/a) * np.exp(-k*x)

# Analytic derivative
dE_exact = A*np.exp(-k*x)*(
    -(np.pi/a)*np.sin(np.pi*x/a)
    - k*np.cos(np.pi*x/a)
)

# Forward difference
dE_forward = np.zeros_like(E)
dE_forward[:-1] = (E[1:] - E[:-1])/dx
dE_forward[-1] = np.nan

# Central difference
dE_central = np.zeros_like(E)
dE_central[1:-1] = (E[2:] - E[:-2])/(2*dx)
dE_central[0] = np.nan
dE_central[-1] = np.nan


# Figure 1: Derivatives


pp.figure(figsize=(9,6))

pp.plot(x, dE_exact,
        'k',
        linewidth=3,
        label='Analytic')

pp.plot(x, dE_forward,
        'r--',
        label='Forward Difference')

pp.plot(x, dE_central,
        'b:',
        linewidth=2,
        label='Central Difference')

pp.xlabel('Position x (m)')
pp.ylabel('dE/dx (V/m²)')
pp.title('Derivative of Electric Field')
pp.legend()
pp.grid(True)


# Figure 2: Error


error_forward = np.abs(dE_forward - dE_exact)
error_central = np.abs(dE_central - dE_exact)

pp.figure(figsize=(9,6))

pp.semilogy(x,
            error_forward,
            'r',
            label='Forward Difference Error')

pp.semilogy(x,
            error_central,
            'b',
            label='Central Difference Error')

pp.xlabel('Position x (m)')
pp.ylabel('|Numerical - Analytic| (V/m²)')
pp.title('Absolute Derivative Error')
pp.legend()
pp.grid(True)

pp.show()

# Maximum errors
print("Maximum Forward Error =", np.nanmax(error_forward))
print("Maximum Central Error =", np.nanmax(error_central))