# Quick thermal and fluids checks

## Energy balance
Q̇ = ṁ c_p ΔT. Example: water 0.5 kg/s heated 10 K → Q̇ = 0.5 × 4,186 × 10 ≈ 20.9 kW.

## Convection and conduction
- Convection: Q̇ = h A ΔT. Typical h (W/m²K): natural convection air 2–25; forced air 25–250;
  forced water 100–20,000; boiling/condensation 2,500–100,000.
- Conduction through a wall: Q̇ = k A ΔT / L. Thermal resistances add in series: R = L/(kA), 1/(hA).
- Radiation: Q̇ = ε σ A (T₁⁴ − T₂⁴), σ = 5.67×10⁻⁸ W/m²K⁴, temperatures in kelvin.

## Pipe flow
- Reynolds number Re = ρ v D / μ; laminar < ~2,300, turbulent > ~4,000.
- Darcy–Weisbach: Δp = f (L/D) (ρ v² / 2). Laminar f = 64/Re; turbulent f from Moody chart or the
  Colebrook/Haaland equation with relative roughness ε/D.
- Minor losses: Δp = K ρ v² / 2 for fittings and valves.
- Pump power: P = ρ g Q H / η.

## Useful properties (≈ 25 °C)
Water ρ ≈ 997 kg/m³, μ ≈ 0.89 mPa·s, c_p ≈ 4,180 J/kgK. Air ρ ≈ 1.18 kg/m³, μ ≈ 18.4 µPa·s,
c_p ≈ 1,005 J/kgK. Use property tables for other temperatures.

For detailed thermal design (heat exchangers, HVAC, data-centre cooling), use the governing
handbooks (ASHRAE, TEMA) and the relevant standards.
