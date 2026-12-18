# Bolts, welds, keys

## Bolted joints
- Bolts work by **preload**: clamping force keeps the joint from slipping or separating; the bolt
  then sees only a fraction of external load.
- Common heuristic (Shigley): preload ≈ 75% of proof load for reusable joints, ≈ 90% for permanent
  joints; proof load = proof strength × tensile stress area A_t.
- Torque–tension estimate: T ≈ K · F_i · d, with K ≈ 0.2 for dry steel (0.15–0.3 range; lubrication
  changes it a lot). Torque control gives roughly ±25% scatter in preload; better methods: angle
  control, direct tension indicators, ultrasonic measurement.
- Joint stiffness ratio C = k_b / (k_b + k_m): bolt load = F_i + C·P; member compression
  reduces by (1 − C)·P. Separation when (1 − C)·P ≥ F_i.
- Fatigue of bolts is driven by the alternating part C·P/2 and the thread root; use rolled threads,
  higher preload and softer bolts/stiffer joints to reduce it.
- **VDI 2230 Part 1 (2015)** gives the systematic calculation for highly stressed bolted joints
  (load factor, embedding, tightening factor α_A, minimum/maximum preload, fatigue, surface
  pressure). Use it or the governing code for critical joints.
- Loosening: transverse vibration is the main cause; adequate preload is the best defence.

## Welds (static, fillet, simplified)
Throat t = 0.707 × leg for an equal-leg 45° fillet. Shear stress on throat τ = F / (t × L).
Allowable depends on code and electrode; e.g. structural codes use design resistance based on
weld metal and parent metal strengths with partial factors (AISC 360, EN 1993-1-8). Fatigue of
welds: see `fatigue.md`.

## Keys
Check key shear (τ = 2T / (d · w · L)) and bearing/crushing on the key side
(σ = 4T / (d · h · L) for a square key half in shaft, half in hub). Size keys to standard tables
(e.g. ISO 773 / DIN 6885) and make the key weaker than shaft and hub.
