# Adsorption-Caloric Cooling in a MOF — Interactive Animation

A self-contained, browser-based animation explaining how a metal–organic
framework (MOF) can drive heating and cooling by adsorbing and desorbing
nitrogen gas — the adsorption-caloric approach explored by Xavier Moya's
group (building on the barocaloric work behind the Cambridge spin-out
Barocal).

## What it shows

- **The framework** — metal nodes joined by organic linkers, forming a grid
  of pores (the MOF unit cell).
- **Adsorption (exothermic).** Load gas into the pores and N₂ molecules rush
  in and bind. They shed kinetic energy as heat, so the framework runs hot and
  rejects that heat to the hot side.
- **Desorption (endothermic).** Drop the pressure and the gas escapes. Breaking
  free costs energy, which the framework pulls in as heat from its
  surroundings — the useful cooling stroke.
- **Tunable set-point.** How much gas is loaded shifts where the whole
  adsorb–desorb swing operates, so one material can be tuned across a range of
  working temperatures.

## Controls

- **Gas loading slider** — set pore filling; also tunes the operating set-point.
- **Run cooling cycle** — animates the full pressurize → reject → depressurize →
  cool refrigeration loop.
- **Pump in gas / Vent gas** — step the loading up or down manually.

## Running it

Open `index.html` in any modern browser. No build step, no dependencies —
everything (canvas simulation, styling, both light and dark themes) is inline
in the single file. Honors `prefers-reduced-motion`.

*Illustrative and conceptual — not to scale.*
