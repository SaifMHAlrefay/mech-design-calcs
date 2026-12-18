# Materials selection (Ashby method)

1. **Translate** the design: function, objective (minimise mass, cost…), constraints (stiffness,
   strength, temperature, corrosion), free variables (usually a dimension).
2. **Screen** out materials that fail constraints.
3. **Rank** with a performance index derived from the objective and constraints.
4. **Document** the shortlist: supply, processing, cost, standards, experience.

## Common performance indices (maximise)
| Component and goal | Index |
|---|---|
| Light, stiff tie (tension) | E / ρ |
| Light, stiff beam (bending) | E^½ / ρ |
| Light, stiff panel (plate bending) | E^⅓ / ρ |
| Light, strong tie | σ_f / ρ |
| Light, strong beam | σ_f^⅔ / ρ |
| Cheap, stiff beam | E^½ / (C_m ρ) |
| Spring, max stored energy per volume | σ_f² / E |

Plot candidates on Ashby charts (e.g. E vs ρ) with guidelines of slope matching the index.

## Quick reference (typical values; check grade and datasheet)
| Material | E (GPa) | ρ (kg/m³) | Typical S_y (MPa) |
|---|---|---|---|
| Structural steel (S275/S355) | 200–210 | 7,850 | 275–355 |
| Stainless 304 | 193 | 8,000 | ~205–215 (annealed) |
| Aluminium 6061-T6 | 69 | 2,700 | ~240–276 |
| Titanium Ti-6Al-4V | 114 | 4,430 | ~880 |
| CFRP (quasi-isotropic) | ~50–70 | ~1,600 | — (failure by other modes) |
| HDPE | ~0.8–1.2 | ~950 | ~20–30 |

Environment matters: corrosion (UAE coastal, chlorides), UV for polymers, temperature.
