# Shafts, bearings, gears

## Shaft design steps
1. Layout: bearings, gears/pulleys, shoulders, keyways, retaining-ring grooves.
2. Loads → bending moment diagrams in two planes; combine: M = √(M_y² + M_z²).
3. Torque diagram.
4. Critical sections: max moment, shoulders, keyways, grooves (stress concentration).
5. Static check (von Mises) and fatigue check (DE-Goodman per Shigley):
   d = [ (16n/π) · ( 2K_f M_a / S_e + √3 K_fs T_m / S_ut ) ]^(1/3) for rotating bending with steady torque.
6. Deflection and slope at bearings and gears (gear mesh and bearing misalignment limits).
7. Critical speed: keep operating speed well away from the first natural frequency.

## Rolling bearing life
L10 = (C / P)^p × 10⁶ revolutions, p = 3 for ball bearings, 10/3 for roller bearings.
L10h = L10 / (60 × rpm). C = basic dynamic load rating (catalogue), P = equivalent dynamic load
P = X F_r + Y F_a (catalogue factors). ISO 281 adds life-modification factors (a_ISO) for
lubrication and contamination. Example: ball bearing C = 14 kN, P = 2 kN, 1,500 rpm →
L10 = 7³ × 10⁶ = 343 × 10⁶ rev → **3,811 h** (`scripts/bearing_life.py`).

## Gears (basics)
- Ratio = N_driven / N_driver = ω_in / ω_out.
- Module m = d / N (metric). Mating gears share module and pressure angle (commonly 20°).
- Tangential load W_t = 2T / d.
- Check bending (Lewis/AGMA or ISO 6336) and surface (contact/pitting) stresses; contact usually
  governs for hardened steel gears.
- Avoid undercut: minimum teeth ≈ 17 for 20° full-depth spur gears without profile shift.
