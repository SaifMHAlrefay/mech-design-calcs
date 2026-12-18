"""Solid round shaft: torsional shear, bending stress, von Mises and safety factor on yield."""
import argparse, math


def calc(d_mm, T_Nm, Sy_MPa, M_Nm=0.0):
    T = T_Nm * 1000.0
    M = M_Nm * 1000.0
    tau = 16 * T / (math.pi * d_mm**3)
    sigma = 32 * M / (math.pi * d_mm**3)
    vm = math.sqrt(sigma**2 + 3 * tau**2)
    return tau, sigma, vm, Sy_MPa / vm if vm else float("inf")


def main():
    ap = argparse.ArgumentParser(description=__doc__ + " Static check only; also check fatigue and deflection.")
    ap.add_argument("--d", type=float, help="diameter, mm")
    ap.add_argument("--T", type=float, help="torque, N·m")
    ap.add_argument("--M", type=float, default=0.0, help="bending moment, N·m (optional)")
    ap.add_argument("--Sy", type=float, help="yield strength, MPa")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        tau, s, vm, sf = calc(20, 200, 350)
        assert abs(tau - 127.32) < 0.01 and abs(vm - 220.53) < 0.01 and abs(sf - 1.587) < 0.001
        print(f"selftest ok: tau = {tau:.1f} MPa, von Mises = {vm:.1f} MPa, SF = {sf:.2f}"); return
    if None in (a.d, a.T, a.Sy):
        ap.error("give --d, --T and --Sy (or --selftest)")
    tau, s, vm, sf = calc(a.d, a.T, a.Sy, a.M)
    print(f"Torsional shear tau = {tau:.2f} MPa")
    print(f"Bending stress sigma = {s:.2f} MPa")
    print(f"von Mises = {vm:.2f} MPa; safety factor on yield = {sf:.2f}")
    print("Apply stress-concentration factors at shoulders/keyways and run a fatigue check for rotating shafts.")


if __name__ == "__main__":
    main()
