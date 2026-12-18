"""Euler critical buckling load for a column, with a check that elastic buckling applies."""
import argparse, math


def pcr(E, I, L, K):
    return math.pi**2 * E * I / (K * L) ** 2


def main():
    ap = argparse.ArgumentParser(description=__doc__ + " Units: E in MPa, I in mm^4, L in mm -> load in N.")
    ap.add_argument("--E", type=float, help="Young's modulus, MPa")
    ap.add_argument("--I", type=float, help="least second moment of area, mm^4")
    ap.add_argument("--L", type=float, help="length, mm")
    ap.add_argument("--K", type=float, default=1.0, help="effective length factor (pinned-pinned 1, fixed-free 2, fixed-fixed 0.5)")
    ap.add_argument("--A", type=float, help="cross-section area, mm^2 (optional, for critical stress)")
    ap.add_argument("--Sy", type=float, help="yield strength, MPa (optional)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        I = math.pi * 20**4 / 64
        P = pcr(200000, I, 1000, 1.0)
        assert abs(P - 15503.1) < 1
        print(f"selftest ok: Pcr = {P:.0f} N for a 20 mm steel rod 1 m long"); return
    if None in (a.E, a.I, a.L):
        ap.error("give --E, --I and --L (or --selftest)")
    P = pcr(a.E, a.I, a.L, a.K)
    print(f"Euler critical load Pcr = {P:,.0f} N ({P/1000:,.2f} kN)")
    if a.A:
        s = P / a.A
        print(f"Critical stress = {s:.1f} MPa")
        if a.Sy and s > 0.5 * a.Sy:
            print("Critical stress exceeds ~half of yield: Euler may be unconservative; use Johnson/code column curves.")
    print("Apply a safety factor and the governing code for real structures.")


if __name__ == "__main__":
    main()
