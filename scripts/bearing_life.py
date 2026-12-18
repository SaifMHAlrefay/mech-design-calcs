"""Rolling bearing basic rating life L10 (ISO 281 basic formula, no life-modification factors)."""
import argparse


def life(C, P, rpm, kind):
    p = 3.0 if kind == "ball" else 10.0 / 3.0
    L10 = (C / P) ** p * 1e6
    return L10, L10 / (60.0 * rpm)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--C", type=float, help="basic dynamic load rating, N (catalogue)")
    ap.add_argument("--P", type=float, help="equivalent dynamic load, N")
    ap.add_argument("--rpm", type=float, help="speed, rev/min")
    ap.add_argument("--type", choices=["ball", "roller"], default="ball")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        L, h = life(14000, 2000, 1500, "ball")
        assert abs(L - 343e6) < 1 and abs(h - 3811.1) < 0.1
        print(f"selftest ok: L10 = {L/1e6:.0f} million rev = {h:.0f} h"); return
    if None in (a.C, a.P, a.rpm):
        ap.error("give --C, --P and --rpm (or --selftest)")
    L, h = life(a.C, a.P, a.rpm, a.type)
    print(f"L10 = {L/1e6:,.1f} million revolutions = {h:,.0f} hours at {a.rpm:g} rpm ({a.type})")
    print("90% of bearings reach this life; apply ISO 281 a_ISO factors for lubrication and contamination.")


if __name__ == "__main__":
    main()
