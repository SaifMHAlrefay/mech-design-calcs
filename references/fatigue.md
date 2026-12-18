# Fatigue (stress-life approach)

Use when loads cycle (rotating shafts, vibrating brackets, pressure cycles, traffic loads).

## Endurance limit (steels, rough)
Uncorrected rotating-beam endurance limit S_e′ ≈ 0.5 S_ut for S_ut ≤ 1400 MPa (≈ 700 MPa above).
Aluminium has no true endurance limit; use the fatigue strength at a stated number of cycles.

## Marin factors
S_e = k_a k_b k_c k_d k_e k_f · S_e′
- k_a surface finish (machined, ground, as-forged…)
- k_b size
- k_c load type (bending 1.0, axial ≈ 0.85, torsion ≈ 0.59 when using von Mises)
- k_d temperature, k_e reliability, k_f miscellaneous
Use the tables in Shigley's *Mechanical Engineering Design* (or the relevant standard).

## Stress concentration
- K_t from charts (Peterson's) for shoulders, holes, grooves.
- Notch sensitivity q (0–1); fatigue factor K_f = 1 + q(K_t − 1). Apply K_f to alternating
  (and usually mean) stress for ductile materials.

## Mean stress — modified Goodman
σ_a / S_e + σ_m / S_ut = 1 / n
where σ_a = (σ_max − σ_min)/2, σ_m = (σ_max + σ_min)/2. Also check first-cycle yield:
σ_a + σ_m < S_y / n. Gerber and ASME-elliptic criteria are less conservative alternatives.

## Worked example
Steel S_ut = 600 MPa, S_y = 450 MPa; machined bar with corrected S_e = 180 MPa;
σ_a = 60 MPa, σ_m = 100 MPa (already including K_f).
Goodman: 60/180 + 100/600 = 0.333 + 0.167 = 0.500 → **n = 2.0**. Yield check: (60+100) = 160 MPa,
S_y/160 = 2.8 → OK.

## Welded joints
Use weld detail categories and S-N curves from the governing standard (e.g. EN 1993-1-9,
IIW recommendations, BS 7608), not parent-metal endurance limits.

## Common mistakes
Static check only; ignoring K_f at shoulders and keyways; using polished-specimen S_e for a
rough surface; forgetting that torsional and bending stresses combine.
