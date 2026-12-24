import numpy as np
import matplotlib.pyplot as plt

# Dummy data for Day 1 setup test only - not real kinematics yet
wheel_travel_mm = np.linspace(-50, 50, 101)
camber_deg = -1.5 - 0.02 * wheel_travel_mm

plt.figure(figsize=(8, 5))
plt.plot(wheel_travel_mm, camber_deg)
plt.xlabel("Wheel travel (mm)  [negative = droop, positive = bump]")
plt.ylabel("Camber angle (deg)")
plt.title("Day 1 setup test - dummy camber vs wheel travel")
plt.grid(True)
plt.savefig("day1_camber_plot.png", dpi=150)
plt.show()