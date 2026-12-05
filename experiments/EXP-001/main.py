import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("/media/abhinav/downloads/research-gravitydent/datasets/NGC3198_rotmod.dat")

radius = data[:, 0]       #Rad
velocity = data[:, 1]     #Vab
uncertainty = data[:, 2]  #eerV


plt.errorbar(
    radius,
    velocity,
    yerr=uncertainty,
    fmt="o-",
    capsize=3,
    label="Observed velocity"
)

plt.xlabel("Galactic Radius (kpc)")
plt.ylabel("Rotational Velocity (km/s)")
plt.title("NGC 3198 — Galactic Rotation Curve")
plt.axvspan(14.050, 44.080,color="yellow", alpha=0.3, label="outer region")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("NGC3198_rotation.png", dpi=300)
plt.show()