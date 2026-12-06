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


# Graph 1: Rotational Velocity
fig_vel, ax_vel = plt.subplots()

ax_vel.errorbar(
    radius,
    velocity,
    yerr=uncertainty,
    fmt="o-",
    capsize=3,
    label="Observed velocity",
)
ax_vel.plot(
    radius,
    v_bar,
    color="red",
    label="Baryonic prediction",
)
ax_vel.axvspan(14.050, 44.080, color="yellow", alpha=0.3, label="outer region")
ax_vel.set_xlabel("Galactic Radius (kpc)")
ax_vel.set_ylabel("Rotational Velocity (km/s)")
ax_vel.set_title("NGC 3198 — Galactic Rotation Curve")
ax_vel.legend()
ax_vel.grid(alpha=0.3)
fig_vel.tight_layout()
fig_vel.savefig("NGC3198_rotation.png", dpi=300)

# Graph 2: Gravitational Acceleration
fig_acc, ax_acc = plt.subplots()

ax_acc.plot(radius, a_obs, label="Observed acceleration")
ax_acc.plot(radius, a_bar, label="Baryonic acceleration")
ax_acc.plot(radius, delta_a, label="Acceleration discrepancy")
ax_acc.set_xlabel("Galactic Radius (kpc)")
ax_acc.set_ylabel("Acceleration (m/s²)")
ax_acc.set_title("NGC 3198 — Gravitational Acceleration")
ax_acc.legend()
ax_acc.grid(alpha=0.3)
fig_acc.tight_layout()

plt.show()