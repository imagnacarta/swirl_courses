#!/usr/bin/env python3
"""Animate gravitational lensing by a point-mass (softened) lens.

The animation shows a luminous background source drifting behind a compact
foreground mass. Light from the source is bent by the mass, so the observer
sees the source stretched into arcs and -- when the source, lens and observer
are aligned -- a full "Einstein ring".

Two panels are drawn side by side:

  * left  : the TRUE (unlensed) sky -- where the source really is.
  * right : the LENSED sky -- what the observer actually sees.

Physics
-------
For a point mass the lens equation relating the observed image direction
``theta`` to the true source direction ``beta`` is

    beta = theta - theta_E^2 * theta / |theta|^2

where ``theta_E`` is the Einstein radius. We ray-trace *backwards*: for every
pixel (image direction ``theta``) we compute where that ray came from in the
source plane (``beta``) and copy the source-plane brightness to the image.
A small softening core is added so the deflection stays finite at the centre.

Run
---
    python3 gravitational_lensing.py           # writes gravitational_lensing.gif

Requires: numpy, matplotlib, pillow.
"""

import numpy as np
import matplotlib

matplotlib.use("Agg")  # headless rendering
import matplotlib.pyplot as plt
from matplotlib import colors
from PIL import Image

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
GRID = 320          # pixels per side for each panel
EXTENT = 4.0        # field of view, in units of the Einstein radius
THETA_E = 1.0       # Einstein radius (angular)
CORE = 0.05         # softening core, avoids the central singularity
N_FRAMES = 72       # frames in one pass of the source across the sky
IMPACT = 0.18       # closest approach of the source centre to the lens
SRC_SIZE = 0.32     # angular size (sigma) of the luminous source
OUT = "gravitational_lensing.gif"


# ---------------------------------------------------------------------------
# Sky model (evaluated analytically so it can be sampled at any position)
# ---------------------------------------------------------------------------
# A fixed faint field of background stars for spatial reference.
_rng = np.random.default_rng(7)
_star_xy = _rng.uniform(-EXTENT, EXTENT, size=(90, 2))
_star_amp = _rng.uniform(0.15, 0.5, size=90)
_star_sig = _rng.uniform(0.015, 0.03, size=90)


def source_brightness(x, y, src_center):
    """Brightness of the true sky at positions (x, y).

    Returns an array shaped like ``x`` with values in roughly [0, 1].
    Combines a bright extended source (a galaxy) with a faint star field.
    """
    b = np.zeros_like(x)

    # Bright extended source, elongated to make shearing obvious.
    dx = x - src_center[0]
    dy = y - src_center[1]
    b += 1.0 * np.exp(-(dx * dx) / (2 * SRC_SIZE ** 2)
                      - (dy * dy) / (2 * (0.7 * SRC_SIZE) ** 2))

    # Faint background stars.
    for (sx, sy), amp, sig in zip(_star_xy, _star_amp, _star_sig):
        b += amp * np.exp(-((x - sx) ** 2 + (y - sy) ** 2) / (2 * sig ** 2))

    return b


def deflect(theta_x, theta_y):
    """Backward ray-trace: map image direction theta -> source position beta."""
    r2 = theta_x ** 2 + theta_y ** 2 + CORE ** 2
    factor = THETA_E ** 2 / r2
    beta_x = theta_x - factor * theta_x
    beta_y = theta_y - factor * theta_y
    return beta_x, beta_y


# ---------------------------------------------------------------------------
# Colour: map scalar brightness to a warm astronomical palette.
# ---------------------------------------------------------------------------
_cmap = colors.LinearSegmentedColormap.from_list(
    "space",
    ["#05060f", "#241a4a", "#7b2d8e", "#e0603a", "#ffd873", "#ffffff"],
)


def to_rgb(brightness):
    b = np.clip(brightness, 0.0, 1.0)
    b = b ** 0.85  # mild gamma to lift faint arcs
    return _cmap(b)[..., :3]


# ---------------------------------------------------------------------------
# Build the coordinate grid once.
# ---------------------------------------------------------------------------
coord = np.linspace(-EXTENT, EXTENT, GRID)
TX, TY = np.meshgrid(coord, coord)
BX, BY = deflect(TX, TY)  # source-plane positions for every image pixel


def render_frame(src_center):
    """Return (true_rgb, lensed_rgb) images for a given source centre."""
    true_b = source_brightness(TX, TY, src_center)
    lensed_b = source_brightness(BX, BY, src_center)
    return to_rgb(true_b), to_rgb(lensed_b)


def main():
    # Source path: drift left -> right at a small vertical impact parameter.
    xs = np.linspace(-EXTENT * 0.85, EXTENT * 0.85, N_FRAMES)
    ys = np.full_like(xs, IMPACT)

    frames = []
    for i, (sx, sy) in enumerate(zip(xs, ys)):
        true_rgb, lensed_rgb = render_frame((sx, sy))

        fig, axes = plt.subplots(1, 2, figsize=(8, 4.2), dpi=100)
        fig.patch.set_facecolor("#05060f")

        for ax, img, title in (
            (axes[0], true_rgb, "True sky  (unlensed)"),
            (axes[1], lensed_rgb, "Lensed sky  (observed)"),
        ):
            ax.imshow(img, origin="lower",
                      extent=[-EXTENT, EXTENT, -EXTENT, EXTENT])
            ax.set_title(title, color="#e8e8f0", fontsize=11, pad=6)
            ax.set_xticks([])
            ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_color("#333355")

        # Mark the lens position and its Einstein radius on the lensed panel.
        ring = plt.Circle((0, 0), THETA_E, fill=False, ls="--",
                          color="#7fd0ff", lw=0.8, alpha=0.6)
        axes[1].add_patch(ring)
        axes[1].plot(0, 0, marker="+", color="#7fd0ff", ms=9, mew=1.4)

        fig.suptitle("Gravitational lensing of a background source",
                     color="#ffffff", fontsize=13, y=0.99)
        fig.tight_layout(rect=[0, 0, 1, 0.94])

        fig.canvas.draw()
        buf = np.asarray(fig.canvas.buffer_rgba())[..., :3]
        frames.append(Image.fromarray(buf.copy()))
        plt.close(fig)
        print(f"  frame {i + 1}/{N_FRAMES}", end="\r")

    print()
    # Play forward then backward for a smooth, looping "fly-by".
    loop = frames + frames[-2:0:-1]
    loop[0].save(
        OUT,
        save_all=True,
        append_images=loop[1:],
        duration=70,
        loop=0,
        optimize=True,
    )
    print(f"wrote {OUT}  ({len(loop)} frames)")


if __name__ == "__main__":
    main()
