# Units

## Consistent sets
| System | Length | Force | Stress | Mass | Density example (steel) |
|---|---|---|---|---|---|
| SI | m | N | Pa | kg | 7,850 kg/m³ |
| mm–N–MPa (static) | mm | N | MPa | — | — |
| mm–N–tonne–s (dynamics/FEA) | mm | N | MPa | tonne | 7.85e-9 tonne/mm³ |
| US customary | in | lbf | psi | lbf·s²/in | 0.000734 lbf·s²/in⁴ |

## Frequent conversions
1 MPa = 1 N/mm² = 145.04 psi; 1 ksi = 6.895 MPa; 1 N·m = 1,000 N·mm = 0.7376 lbf·ft;
1 bar = 0.1 MPa = 14.504 psi; 1 kW = 1.341 hp; 1 in = 25.4 mm; 1 lbf = 4.448 N.

`scripts/unit_convert.py` handles these. Convert once at the top of a calculation.
