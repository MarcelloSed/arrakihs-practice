import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import simpson

# Create a numerical grid
x = np.linspace(0, 2 * np.pi, 501)

# Grid information
n_points = len(x)
grid_spacing = x[1] - x[0]

print(f"Number of grid points: {n_points}")
print(f"Grid spacing: {grid_spacing:.6f}")

# Define the function
y = np.sin(x) ** 2

# Numerical integration
numerical_integral = simpson(y, x=x)

# Exact result
exact_integral = np.pi

# Relative error
relative_error = abs(numerical_integral - exact_integral) / abs(exact_integral)
print(f"Relative error: {relative_error:.6e}")

# Check numerical accuracy
error = abs(numerical_integral - exact_integral)

print(f"Numerical integral: {numerical_integral:.6f}")
print(f"Analytical result:  {exact_integral:.6f}")
print(f"Absolute error:     {error:.2e}")

# Generate and save the figure
fig, ax = plt.subplots()

ax.plot(x, y, label=r"$\sin^2(x)$")
ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.legend()
ax.grid(True)

fig.savefig("signal.png", dpi=150)
plt.close(fig)

print("Figure saved as signal.png")
