# ASTRO-DM

Astrophysics research workspace investigating galactic rotation curves, baryonic mass predictions, and gravitational acceleration discrepancies using SPARC rotation-curve data.

## Repository Structure

- `datasets/` — SPARC datasets (`NGC3198_rotmod.dat`, `SPARC_Lelli2016c.mrt`, `source_registry.json`)
- `experiments/EXP-001/` — NGC 3198 rotation-curve and mass-discrepancy analysis (`main.py`, `NGC3198_rotation.png`)
- `experiments/EXP-002/`, `experiments/EXP-003/` — Reserved for upcoming experiments
- `reports/` — Generated project reports (`NGC3198_Project_Report.pdf`)

## Running EXP-001

```bash
./venv/bin/python experiments/EXP-001/main.py
```

### What `experiments/EXP-001/main.py` does

1. Loads `datasets/NGC3198_rotmod.dat` and computes observed vs. baryonic rotational velocities (`Y_disk = 0.5`, `Y_bulge = 0.7`), gravitational accelerations (`a_obs`, `a_bar`, `delta_a`), mass discrepancy factor (`D = a_obs / a_bar`), and normalized residuals (`Z`).
2. Prints summary statistics (`Maximum Z`, `Radius`, `Points outside ±3`).
3. Saves `experiments/EXP-001/NGC3198_rotation.png` and displays five figures:
   - Galactic Rotation Curve
   - Gravitational Acceleration
   - Mass Discrepancy
   - Sensitivity Analysis (`Disk M/L` in `[0.3, 0.5, 0.7, 1.0, 1.5]`)
   - Uncertainty Analysis (Normalized Residual `Z`)
