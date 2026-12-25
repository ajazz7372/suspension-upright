import numpy as np
import matplotlib.pyplot as plt

wheel_travel_mm = np.linspace(-50,50,101)
camber_deg = -1.5 - 0.02 * wheel_travel_mm
toe_deg = 0.10 + 0.003 * wheel_travel_mm

plt.figure(figsize=(8,5))
plt.plot(wheel_travel_mm,camber_deg)
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.xlabel("Wheel travel (mm)  [bump + / droop -]")
plt.ylabel("Camber (deg)")
plt.title("Camber vs wheel travel - DUMMY placeholder")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("figures/day5_camber_vs_travel.png", dpi=200)
plt.close()

plt.figure(figsize=(8,5))
plt.plot(wheel_travel_mm,toe_deg)
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black",  linewidth=0.8)
plt.xlabel("Wheel travel (mm) [bump + / droop -]")
plt.ylabel("Toe (deg)")
plt.title("Toe vs Wheel travel - DUMMY placeholder")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("figures/day5_toe_vs_travel.png", dpi=200)
plt.close()