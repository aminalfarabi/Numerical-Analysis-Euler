import numpy as np
import matplotlib.pyplot as plt
import euler_ode_solver as eos

#---Initial values--- 
x0, xf, y0 = 0, 4, 1 
#---Step sizes  ----
h1, h2 = 0.5, 0.25

#===Execution for solutions===
#===   For two step sizes  ===

# ✓ Numerical Solutions
x1, y_euler1 = eos.solve_euler(x0, xf, h1, y0)
x2, y_euler2 = eos.solve_euler(x0, xf, h2, y0)

# ✓ Analytical Data (High density for smooth curve)
x_smooth = np.linspace(x0, xf, 100)
y_true_smooth = eos.y_analytical(x_smooth)

# ✓ Computation of Global Relative Errors (%)
error1 = np.abs((eos.y_analytical(x1) - y_euler1) / eos.y_analytical(x1)) * 100
error2 = np.abs((eos.y_analytical(x2) - y_euler2) / eos.y_analytical(x2)) * 100

# --- Visualization ---
plt.figure(figsize=(12, 10))

# Plot 1: Solution Comparison
plt.subplot(1, 2, 1)
plt.plot(x_smooth, y_true_smooth, 'k-', label='True Solution', linewidth=2)
plt.plot(x1, y_euler1, 'o:r', label=f'Euler h={h1}', ms=6, mec = "#0D6FC5")
plt.plot(x2, y_euler2, 'bs:', label=f'Euler h={h2}', ms=5, mec = "#A01B1B")
plt.title('Euler Method Solution Comparison', fontsize=14)
plt.ylabel('y', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

# Plot 2: Relative Error
plt.subplot(1, 2, 2)
plt.plot(x1, error1, 'r-o', label=f'Error h={h1}', linewidth=1.5)
plt.plot(x2, error2, 'b-D', label=f'Error h={h2}', linewidth=1.5)
plt.title('Percent Global Relative Error', fontsize=12)
plt.xlabel('x', fontsize=12)
plt.ylabel('Relative Error (%)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

plt.suptitle("Numerical Analysis", fontsize = 16)
plt.tight_layout()
plt.show()