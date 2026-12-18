"""Convert common engineering units: stress, force, torque, length, pressure, power, energy."""
import argparse

F = {
    "Pa": ("stress", 1.0), "kPa": ("stress", 1e3), "MPa": ("stress", 1e6), "GPa": ("stress", 1e9),
    "psi": ("stress", 6894.757), "ksi": ("stress", 6894757.0), "bar": ("stress", 1e5), "N/mm2": ("stress", 1e6),
    "N": ("force", 1.0), "kN": ("force", 1e3), "lbf": ("force", 4.448222), "kgf": ("force", 9.80665),
    "N.m": ("torque", 1.0), "N.mm": ("torque", 1e-3), "lbf.ft": ("torque", 1.355818), "lbf.in": ("torque", 0.1129848),
    "m": ("length", 1.0), "mm": ("length", 1e-3), "in": ("length", 0.0254), "ft": ("length", 0.3048),
    "W": ("power", 1.0), "kW": ("power", 1e3), "hp": ("power", 745.6999),
    "J": ("energy", 1.0), "kJ": ("energy", 1e3), "kWh": ("energy", 3.6e6), "BTU": ("energy", 1055.056),
}


def conv(v, a, b):
    if a not in F or b not in F:
        raise SystemExit(f"unknown unit; known: {', '.join(F)}")
    if F[a][0] != F[b][0]:
        raise SystemExit(f"cannot convert {F[a][0]} to {F[b][0]}")
    return v * F[a][1] / F[b][1]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("value", nargs="?", type=float)
    ap.add_argument("from_unit", nargs="?")
    ap.add_argument("to_unit", nargs="?")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        assert abs(conv(1, "ksi", "MPa") - 6.894757) < 1e-6
        assert abs(conv(1, "MPa", "psi") - 145.0377) < 1e-3
        assert abs(conv(200, "N.m", "N.mm") - 200000) < 1e-9
        print("selftest ok: 1 ksi = 6.895 MPa"); return
    if a.to_unit is None:
        ap.error("usage: unit_convert.py VALUE FROM TO (or --selftest)")
    print(f"{a.value:g} {a.from_unit} = {conv(a.value, a.from_unit, a.to_unit):.6g} {a.to_unit}")


if __name__ == "__main__":
    main()
