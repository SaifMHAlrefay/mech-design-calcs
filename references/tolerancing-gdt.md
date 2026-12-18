# Fits, tolerance stacks, GD&T

## Fits (ISO 286)
Hole-basis system common (H7 hole). Typical: H7/g6 sliding/locating clearance; H7/h6 locating
clearance; H7/k6 transition; H7/p6 light press (interference). Choose by function, check
min/max clearance or interference from the tables.

## Tolerance stacks
1. Draw the loop of dimensions from one feature to the other; assign + and − directions.
2. Nominal gap = Σ(+ dims) − Σ(− dims).
3. **Worst case**: tolerance = Σ |t_i| — guarantees assembly, expensive for many parts.
4. **RSS (statistical)**: tolerance = √Σ t_i² — assumes independent, centred, normally
   distributed dimensions and adequate process capability (large volumes). Add a safety factor or
   use Monte Carlo if assumptions are shaky.
5. Include GD&T effects (position, flatness) in the loop where they act.

Example: four parts with ±0.10 mm each → worst case ±0.40 mm; RSS ±0.20 mm.

## GD&T: ASME vs ISO
- **ASME Y14.5-2018**: Rule #1 (envelope principle) — for a feature of size, perfect form at MMC
  is required by default.
- **ISO GPS (ISO 8015)**: independency principle by default — size and form are independent
  unless the envelope requirement Ⓔ is specified.
- Always state which standard the drawing follows (title block).
- Datums establish the reference frame (primary, secondary, tertiary); position tolerances with MMC
  modifiers allow bonus tolerance and enable functional gauging.
- Common controls: flatness, perpendicularity, position, profile of a surface, runout.

## Common mistakes
Over-tolerancing everything; tolerancing without datums; mixing ASME and ISO interpretations;
RSS on a dozen-off prototype batch.
