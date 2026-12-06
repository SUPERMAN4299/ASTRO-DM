from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def compute_baryonic_velocity(gas, disk, bulge, y_disk, y_bulge):
    """Compute baryonic rotational velocity (km/s) from gas, disk, and bulge components."""
    v_squared = (
        gas * np.abs(gas)
        + y_disk * disk * np.abs(disk)
        + y_bulge * bulge * np.abs(bulge)
    )
    return np.sqrt(np.where(v_squared >= 0, v_squared, np.nan))


def style_axes(ax, xlabel, ylabel, title):
    """Apply consistent labels, title, legend, and grid to an axes."""
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.legend()
    ax.grid(alpha=0.3)


# ==============================================================================
# 1. Configuration & Data Loading
# ==============================================================================
EXP_DIR = Path(__file__).resolve().parent
DATA_PATH = EXP_DIR.parent.parent / "datasets" / "NGC3198_rotmod.dat"

Y_disk = 0.5   # disk mass-to-light ratio
Y_bulge = 0.7  # bulge mass-to-light ratio

data = np.loadtxt(DATA_PATH)
radius = data[:, 0]       # Rad (kpc)
velocity = data[:, 1]     # Vobs (km/s)
uncertainty = data[:, 2]  # errV (km/s)
gas = data[:, 3]          # Vgas (km/s)
disk = data[:, 4]         # Vdisk (km/s)
bulge = data[:, 5]        # Vbulge (km/s)


# ==============================================================================
# 2. Kinematics & Discrepancy Calculations
# ==============================================================================
r_si = radius * 3.0857e19

a_obs = (velocity * 1000) ** 2 / r_si
v_bar = compute_baryonic_velocity(gas, disk, bulge, Y_disk, Y_bulge)
a_bar = (v_bar * 1000) ** 2 / r_si
delta_a = a_obs - a_bar

D = np.divide(
    a_obs,
    a_bar,
    out=np.full_like(a_obs, np.nan),
    where=a_bar > 0,
)

Z = np.divide(
    velocity - v_bar,
    uncertainty,
    out=np.full_like(velocity, np.nan),
    where=uncertainty > 0,
)


# ==============================================================================
# 3. Summary Statistics
# ==============================================================================
max_z_idx = np.nanargmax(Z)
print("Maximum Z:", Z[max_z_idx])
print("Radius:", radius[max_z_idx], "kpc")
print("Points outside ±3:", np.sum(np.abs(Z) > 3))


# ==============================================================================
# 4. Plotting
# ==============================================================================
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
ax_vel.plot(radius, v_bar, color="red", label="Baryonic prediction")
ax_vel.axvspan(14.050, 44.080, color="yellow", alpha=0.3, label="outer region")
style_axes(
    ax_vel,
    "Galactic Radius (kpc)",
    "Rotational Velocity (km/s)",
    "NGC 3198 — Galactic Rotation Curve",
)
fig_vel.tight_layout()
fig_vel.savefig(EXP_DIR / "NGC3198_rotation.png", dpi=300)

# Graph 2: Gravitational Acceleration
fig_acc, ax_acc = plt.subplots()
ax_acc.plot(radius, a_obs, label="Observed acceleration")
ax_acc.plot(radius, a_bar, label="Baryonic acceleration")
ax_acc.plot(radius, delta_a, label="Acceleration discrepancy")
style_axes(
    ax_acc,
    "Galactic Radius (kpc)",
    "Acceleration (m/s²)",
    "NGC 3198 — Gravitational Acceleration",
)
fig_acc.tight_layout()

# Graph 3: Mass Discrepancy
fig_disc, ax_disc = plt.subplots()
ax_disc.plot(radius, D, "o-", label="Mass discrepancy")
ax_disc.axhline(y=1, color="red", linestyle="--")
style_axes(
    ax_disc,
    "Galactic Radius (kpc)",
    "Mass Discrepancy Factor",
    "NGC 3198 — Mass Discrepancy",
)
fig_disc.tight_layout()

# Graph 4: Sensitivity Analysis
fig_sens, ax_sens = plt.subplots()
ax_sens.errorbar(
    radius,
    velocity,
    yerr=uncertainty,
    fmt="o-",
    capsize=3,
    label="Observed velocity",
)
for y_disk_val in [0.3, 0.5, 0.7, 1.0, 1.5]:
    v_model = compute_baryonic_velocity(gas, disk, bulge, y_disk_val, Y_bulge)
    ax_sens.plot(radius, v_model, label=f"Disk M/L = {y_disk_val}")

style_axes(
    ax_sens,
    "Galactic Radius (kpc)",
    "Rotational Velocity (km/s)",
    "NGC 3198 — Sensitivity Analysis",
)
fig_sens.tight_layout()

# Graph 5: Uncertainty Analysis
fig_unc, ax_unc = plt.subplots()
ax_unc.plot(radius, Z, "o-", label="Normalized residual")
ax_unc.axhline(0, color="black", linestyle="--")
ax_unc.axhline(3, color="red", linestyle="--")
ax_unc.axhline(-3, color="red", linestyle="--")
ax_unc.axhspan(-3, 3, color="green", alpha=0.1)
style_axes(
    ax_unc,
    "Galactic Radius (kpc)",
    "Normalized Residual (Z)",
    "NGC 3198 — Uncertainty Analysis",
)
fig_unc.tight_layout()

plt.show()