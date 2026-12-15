"""
Solution: what liquid is the bead in?

Finds the bead in every frame, turns its steps into D and the viscosity, then
plots the trajectory and the mean squared displacement (MSD), and shows how the
same steps measure a flow. 
"""
import numpy as np
import matplotlib.pyplot as plt

kB = 1.380649e-23   # Boltzmann constant, J/K
T = 293.0           # temperature, K (20 °C)
a = 0.5e-6          # bead radius, m
dt = 0.1            # time between frames, s
px = 0.2e-6         # pixel size, m

# 1. Find the bead: the brightness-weighted centroid of every frame
frames = np.load("bead_movie.npy")              # 200 frames, 0.1 s apart
yy, xx = np.indices(frames[0].shape)            # y (row) and x (column) of every pixel
pos = []
for f in frames:
    w = np.where(f > 60, f - 20.0, 0.0)         # bead pixels only, background removed
    pos.append([(w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()])
pos = np.array(pos)                             # shape (200, 2), in pixels

# 2. Steps between frames, in meters
steps = np.diff(pos, axis=0) * px

# 3. Diffusion coefficient: mean squared step / (4 dt). The 4 is 2 per axis.
D = np.mean(np.sum(steps**2, axis=1)) / (4 * dt)

# 4. Viscosity from Stokes–Einstein
eta = kB * T / (6 * np.pi * a * D)
print(f"D   = {D * 1e12:.2f} um^2/s")
print(f"eta = {eta * 1e3:.2f} mPa s   ->  water (1.0 mPa s at 20 C)")

# The trajectory, and the MSD against time, which should follow 4Dt
pos_um = pos * px * 1e6
lags = np.arange(1, 21)
msd = np.array([np.mean(np.sum((pos_um[k:] - pos_um[:-k]) ** 2, axis=1)) for k in lags])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8))
ax1.plot(pos_um[:, 0], pos_um[:, 1], lw=1)
ax1.plot(*pos_um[0], "o", label="start")
ax1.set(xlabel="x (µm)", ylabel="y (µm)", title="Trajectory over 20 s", aspect="equal")
ax1.invert_yaxis()                       
ax1.legend()
ax2.plot(lags * dt, msd, "o", label="measured")
ax2.plot(lags * dt, 4 * D * 1e12 * lags * dt, "--", label=f"4Dt, D = {D * 1e12:.2f} µm²/s")
ax2.set(xlabel="time between positions (s)", ylabel="MSD (µm²)", title="Mean squared displacement")
ax2.legend()
fig.tight_layout()

plt.show()
