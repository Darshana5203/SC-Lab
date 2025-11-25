# --------------------------------------------
# Max-Membership Principle
# --------------------------------------------
import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt

# Universe
x = np.arange(0, 10.1, 0.1)

# Trapezoidal MF
mfx = fuzz.trapmf(x, [2, 4, 6, 8])

# Max-membership outputs
fom_val = fuzz.defuzz(x, mfx, 'som')
lom_val = fuzz.defuzz(x, mfx, 'lom')
mom_val = fuzz.defuzz(x, mfx, 'mom')

# Plot
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, mfx, 'k', linewidth=2.5)

height_fom = fuzz.interp_membership(x, mfx, fom_val)
height_lom = fuzz.interp_membership(x, mfx, lom_val)
height_mom = fuzz.interp_membership(x, mfx, mom_val)

ax.axvline(fom_val, ymax=height_fom, color='c', linestyle='--')
ax.axvline(lom_val, ymax=height_lom, color='m', linestyle='--')
ax.axvline(mom_val, ymax=height_mom, color='g', linestyle='--')

plt.title("Max-Membership Principle")
plt.show()


# --------------------------------------------
# Centroid Method
# --------------------------------------------
import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt

# Universe
x = np.arange(0, 10.1, 0.1)

# Triangular MF
mfx = fuzz.trimf(x, [2, 5, 8])

# Centroid
centroid_value = fuzz.defuzz(x, mfx, 'centroid')

# Plot
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, mfx, 'k', linewidth=2.5)

height_centroid = fuzz.interp_membership(x, mfx, centroid_value)
ax.axvline(centroid_value, ymax=height_centroid, color='r', linestyle='--')

plt.title("Centroid Defuzzification")
plt.show()


# --------------------------------------------
# Weighted Average Method
# --------------------------------------------
import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt

# Universe
x = np.arange(0, 11, 0.1)

# Centers and weights
centers = np.array([2, 5, 8])
weights = np.array([0.4, 0.8, 0.6])

# Weighted average formula
weighted_average = np.sum(centers * weights) / np.sum(weights)

# Membership functions
low = fuzz.trimf(x, [0, 2, 5])
medium = fuzz.trimf(x, [2, 5, 8])
high = fuzz.trimf(x, [5, 8, 10])

# Plot
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, low, 'b')
ax.plot(x, medium, 'g')
ax.plot(x, high, 'm')

height_wa = fuzz.interp_membership(x, medium, weighted_average)
ax.axvline(weighted_average, ymax=height_wa, color='r', linestyle='--')

plt.title("Weighted Average Defuzzification")
plt.show()
