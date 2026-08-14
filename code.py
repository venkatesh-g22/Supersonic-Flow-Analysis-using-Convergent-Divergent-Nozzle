import numpy as np
import pandas as pd

# Given conditions
gamma = 1.4
R = 287.0
P0 = 8e5       # Pa
T0 = 300.0     # K

# Mach numbers
M = np.array([1.0, 1.5, 2.0, 2.5])

# Isentropic relations
T_T0 = 1 / (1 + (gamma - 1) / 2 * M**2)

P_P0 = T_T0**(gamma / (gamma - 1))

A_Astar = (1 / M) * (
    (2 / (gamma + 1)) *
    (1 + (gamma - 1) / 2 * M**2)
)**((gamma + 1) / (2 * (gamma - 1)))

# Static properties
T = T0 * T_T0
P = P0 * P_P0 / 1e5       # bar

# Results table
results = pd.DataFrame({
    "Mach Number": M,
    "A/A*": A_Astar,
    "P/P0": P_P0,
    "T/T0": T_T0,
    "Pressure (bar)": P,
    "Temperature (K)": T
})

print(results.to_string(index=False))