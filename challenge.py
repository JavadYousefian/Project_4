"""
Challenge: what liquid is the bead in?

bead_movie.npy is a simulated microscope movie of one bead doing Brownian motion:
200 frames, 0.1 s apart, 0.2 µm per pixel, bead 1 µm across, at 20 °C.

  1. Find the bead's centroid in every frame.
  2. Take the steps between frames, in meters.
  3. D = mean squared step / (4 dt)
  4. eta = kB T / (6 pi a D), then compare with the table in README.md.

Fill in the TODOs, then run:  python challenge.py
"""
import numpy as np
import matplotlib.pyplot as plt

kB = 1.380649e-23   # Boltzmann constant, J/K
T = 293.0           # temperature, K (20 °C)
a = 0.5e-6          # bead radius, m
dt = 0.1            # time between frames, s
px = 0.2e-6         # pixel size, m

# The movie: frames[i] is frame i, a 128 x 128 grid of brightness values.
# Converted to float so that subtracting the background can't wrap around.
frames = np.load("bead_movie.npy").astype(float)
print("movie:", frames.shape)

# Look at the first frame: the bright spot is the bead. Close the window to go on.
plt.imshow(frames[0], cmap="gray")
plt.title("Frame 0")
plt.show()

yy, xx = np.indices(frames[0].shape)   # y (row) and x (column) of every pixel


def centroid(frame):
    """Return the bead's position (x, y) in pixels: a brightness-weighted average."""
    # TODO: weights w = frame - 20 where frame > 60, and 0 everywhere else (np.where)
    # TODO: x = sum of w * xx divided by sum of w; the same for y
    raise NotImplementedError("fill in centroid()")


# 1. The bead's position in every frame, in pixels: shape (200, 2)
positions = np.array([centroid(f) for f in frames])

# 2. TODO: steps between frames, converted to meters (np.diff)
steps = None

# 3. TODO: D = mean squared step / (4 dt), in m^2/s
D = None

# 4. TODO: eta = kB T / (6 pi a D), in Pa s
eta = None

if D is None or eta is None:
    print("Positions found. Now fill in the TODOs for steps, D and eta.")
else:
    print(f"D   = {D * 1e12:.2f} um^2/s")
    print(f"eta = {eta * 1e3:.2f} mPa s  ->  which liquid? See the table in README.md")
