import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("/media/abhinav/downloads/research-gravitydent/datasets/NGC3198_rotmod.dat")

radius = data[:, 0]       #Rad
velocity = data[:, 1]     #Vab
uncertainty = data[:, 2]  #eerV
gas = data[:, 3]          #Vgas
disk = data[:, 4]         #Vdisk
bulge = data[:, 5]        #Vbuldge

Y_disk = 0.5              # disk mass-to-light ratio
Y_bulge = 0.7             # bulge ratio

r_si = radius * 3.0857e19

a_obs = (velocity * 1000)**2 / r_si


v_bar_squared = (
    gas * np.abs(gas)
    + Y_disk * disk * np.abs(disk)
    + Y_bulge * bulge * np.abs(bulge)
)

v_bar = np.sqrt(v_bar_squared)
a_bar = (v_bar * 1000)**2 / r_si
delta_a = a_obs - a_bar


plt.errorbar(
    radius,
    velocity,
    yerr=uncertainty,
    fmt="o-",
    capsize=3,
    label="Observed velocity"
)

plt.plot(
    radius,
    v_bar,
    color="red",
    label="Baryonic prediction"
)

plt.figure()

plt.plot(radius, a_obs, label="Observed acceleration")
plt.plot(radius, a_bar, label="Baryonic acceleration")
plt.plot(radius, delta_a, label="Acceleration discrepancy")

plt.xlabel("Galactic Radius (kpc)")
plt.ylabel("Acceleration (m/s²)")
plt.title("NGC 3198 — Gravitational Acceleration")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

plt.xlabel("Galactic Radius (kpc)")
plt.ylabel("Rotational Velocity (km/s)")
plt.title("NGC 3198 — Galactic Rotation Curve")

plt.axvspan(14.050, 44.080,color="yellow", alpha=0.3, label="outer region")

plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("NGC3198_rotation.png", dpi=300)
plt.show()