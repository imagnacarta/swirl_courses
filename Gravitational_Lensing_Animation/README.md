# Gravitational Lensing Animation

An animation depicting **gravitational lensing** of a background source by a
compact foreground mass. As the luminous source drifts behind the lens, its
light is bent so the observer sees it sheared into arcs and — at perfect
alignment — a complete **Einstein ring**.

![Gravitational lensing animation](gravitational_lensing.gif)

Two panels are shown side by side:

- **True sky (unlensed)** — where the background source actually is.
- **Lensed sky (observed)** — what the observer sees. The dashed circle marks
  the Einstein radius and the `+` marks the lens position.

## The physics

For a point mass the lens equation relates the observed image direction
`θ` to the true source direction `β`:

```
β = θ − θ_E² · θ / |θ|²
```

where `θ_E` is the **Einstein radius**. The animation ray-traces *backwards*:
for every pixel (image direction `θ`) it computes where that ray originated in
the source plane (`β`) and copies the source-plane brightness there. A small
softening core keeps the deflection finite at the centre.

When the source sits directly behind the lens (`β = 0`) the equation is
satisfied for every direction at `|θ| = θ_E`, producing the ring you see on
the marked Einstein radius.

## Running it

```
pip install numpy matplotlib pillow
python3 gravitational_lensing.py
```

This writes `gravitational_lensing.gif`. Tunable parameters (Einstein radius,
source size, impact parameter, resolution, frame count) are near the top of
`gravitational_lensing.py`.
