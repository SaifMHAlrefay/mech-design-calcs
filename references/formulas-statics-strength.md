# Strength and stiffness formulas

Symbols: F force, A area, M bending moment, I second moment of area, c distance to extreme fibre,
T torque, J polar second moment, r radius, d diameter, E Young's modulus, L length.

## Basic stresses
- Axial: σ = F / A
- Bending: σ = M·c / I (solid round: σ = 32M / (πd³); rectangle b×h: σ = 6M / (b h²))
- Torsion: τ = T·r / J (solid round: τ = 16T / (πd³))
- Transverse shear (rectangle, max): τ = 1.5 V / A; (solid round, max): τ = 4V / (3A)

## Section properties
- Solid round: I = πd⁴/64, J = πd⁴/32, A = πd²/4
- Hollow round: I = π(D⁴ − d⁴)/64
- Rectangle: I = b h³ / 12

## Combined stress
- von Mises for plane stress with normal σ and shear τ: σ′ = √(σ² + 3τ²)
- Tresca: τ_max = √((σ/2)² + τ²); yield when 2τ_max ≥ S_y
- Use von Mises for ductile metals; maximum normal stress for brittle materials.

## Deflection (common cases, small deflection, linear elastic)
- Cantilever, end load P: δ = P L³ / (3EI)
- Simply supported, centre load P: δ = P L³ / (48EI)
- Simply supported, uniform load w (per length): δ = 5 w L⁴ / (384 EI)

## Buckling (Euler, elastic, slender columns)
P_cr = π² E I / (K L)². Effective length factor K: pinned–pinned 1.0; fixed–free 2.0;
fixed–pinned ≈ 0.7 (0.8 practical); fixed–fixed 0.5 (0.65 practical).
Check slenderness: Euler is valid only when the critical stress P_cr/A is well below yield;
otherwise use Johnson's parabola or the governing code's column curves.

## Worked example — shaft in torsion
Solid steel shaft d = 20 mm, T = 200 N·m = 200,000 N·mm, S_y = 350 MPa.
τ = 16T / (πd³) = 16 × 200,000 / (π × 20³) = **127.3 MPa**.
Pure torsion: σ′ = √3 × τ = **220.5 MPa** (220.53). SF on yield = 350 / 220.5 = **1.59**.
(`scripts/shaft_torsion.py --d 20 --T 200 --Sy 350`). Add bending and fatigue checks for a real
rotating shaft.

Roark's *Formulas for Stress and Strain* covers many more plate, shell and contact cases.
