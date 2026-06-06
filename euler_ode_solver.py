import numpy as np

def f(x):
    """The ODE: dy/dx = -2x^3 + 12x^2 - 20x + 8.5"""
    return -2*x**3 + 12*x**2 - 20*x + 8.5

def y_analytical(x):
    """The true solution derived via integration"""
    return -0.5*x**4 + 4*x**3 - 10*x**2 + 8.5*x + 1

def solve_euler(x_start, x_end, h, y0):
    """Core Euler iteration logic"""
    x_vals = np.arange(x_start, x_end + h, h)
    y_vals = np.zeros(len(x_vals))
    y_vals[0] = y0
    
    for i in range(len(x_vals) - 1):
        y_vals[i+1] = y_vals[i] + f(x_vals[i]) * h
        
    return x_vals, y_vals