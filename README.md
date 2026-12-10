# Follow the Particle

**Measure a liquid’s viscosity from a microscope movie of a jiggling bead.**

A tutorial by Javad Yousefian, Kevin Geumhan and Alexandra VonHaven for Project 4 of Computational physics course.

A bead a micron across never sits still: molecules of the liquid around it kick it from every side, so it wanders at random (Brownian motion). In a thick liquid it barely moves; in a thin one it spreads out fast. Track the bead in a movie and you can measure how thick the liquid is. Biophysicists use this idea to probe the inside of living cells, and fluid dynamicists track tracer particles the same way to map flows.

## Get started

```bash
git clone https://github.com/JavadYousefian/Project_4.git
cd tracking-tutorial
python challenge.py
```

You need numpy and matplotlib (`pip install -r requirements.txt`).

| File | What it is |
|---|---|
| `challenge.py` | Your starting point: fill in the TODOs |
| `bead_movie.npy` | The movie: 200 frames of 128 × 128 pixels |
| `demo.ipynb` | The simulation and centroid demos from the talk |
| `requirements.txt` | The Python packages you need |

## The challenge: what liquid is the bead in?

`bead_movie.npy` is a simulated fluorescence-microscope movie of one bead:

- bead diameter 1 µm, so its radius is *a* = 0.5 µm
- Δt = 0.1 s between frames
- 0.2 µm per pixel
- 20 °C, so *T* = 293 K

1. **Find the bead** in every frame with a centroid: a brightness-weighted average of the pixel positions. Use only pixels brighter than 60, and subtract the background of about 20.
2. **Take the steps** between frames and convert them from pixels to meters.
3. **Diffusion coefficient:** D = ⟨Δr²⟩ / (4 Δt), where ⟨Δr²⟩ is the mean squared step. The 4 is 2 for each of x and y.
4. **Viscosity**, from the Stokes–Einstein relation: η = k<sub>B</sub>T / (6π a D), with k<sub>B</sub> = 1.380649 × 10⁻²³ J/K. Then check the table:

| Liquid | Viscosity (mPa·s) |
|---|---|
| Water, 20 °C | 1.0 |
| Blood, at body temperature | ≈ 3–4 |
| Olive oil | ≈ 80 |
| Honey | ≈ 2,000–10,000 |

**Bonus:** plot the bead’s trajectory, and the mean squared displacement against the time between positions. It should be a straight line, 4Dt.

### Stuck? Open one hint at a time

<details><summary>Hint 1</summary>

`yy, xx = np.indices(frames[0].shape)` gives the x and y of every pixel. It’s already in `challenge.py`.
</details>

<details><summary>Hint 2</summary>

`w = np.where(f > 60, f - 20.0, 0.0)` keeps the bead’s pixels only, with the background removed.
</details>

<details><summary>Hint 3</summary>

`steps = np.diff(positions, axis=0) * 0.2e-6` gives the frame-to-frame steps in meters.
</details>

<details><summary>Hint 4</summary>

`D = np.mean(np.sum(steps**2, axis=1)) / (4 * 0.1)` is the mean squared step over 4Δt.
</details>

## How it works

**Why the bead jiggles.** In two dimensions, the mean squared distance a diffusing particle travels grows in proportion to time: ⟨r²⟩ = 4Dt (Einstein, 1905). The Stokes–Einstein relation links D to the liquid, D = k<sub>B</sub>T / (6π η a), so a thicker liquid (bigger η) means a smaller jiggle.

**How the movie was made.** It’s a simulation in three steps: a random walk (every frame, a Gaussian random step in x and in y with spread σ = √(2DΔt)), a blur (the bead drawn as a soft spot, as a microscope sees it), and camera noise (a dim background plus random noise on every pixel). We used a secret D. Making data where you know the answer is how you test an analysis before you trust it on real data.

**Why a centroid beats the brightest pixel.** The brightest pixel gives the position only to the nearest pixel. The centroid averages many pixels, so it lands between them: in this movie it’s typically off by about 10 nm, a twentieth of a pixel. `demo.ipynb` checks this on frames whose true positions we know.

## Solution

Right after the work time we push `solution.py` and `simulate_movie.py`, the script that made the movie. Run `git pull` to get them.
