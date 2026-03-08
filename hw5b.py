# region imports
import hw5a as pta
import random as rnd
import math
# endregion

# region functions
def ffPoint(Re, rr):
    """
    This function takes Re and rr as parameters and outputs a friction factor according to the following:
    1. if Re > 4000 use Colebrook Equation
    2. if Re < 2000 use f = 64/Re
    3. else calculate a probabilistic friction factor in the transition region
    """
    if Re >= 4000:
        return pta.ff(Re, rr, CBEQN=True)
    if Re <= 2000:
        return pta.ff(Re, rr)

    CBff = pta.ff(Re, rr, True)
    lamff = pta.ff(Re, rr, False)
    mean = (CBff + lamff) / 2
    sig = 0.2 * mean
    return rnd.normalvariate(mean, sig)


def PlotPoint(Re, f):
    pta.plotMoody(plotPoint=True, pt=(Re, f))


def calcFlowStuff(D_in, eps_micro_in, Q_gpm):
    """
    Calculates rr, Re, f, and head loss per foot in English units.

    Assumptions:
    - Water at about room temperature
    - nu = 1.217e-5 ft^2/s  (approx kinematic viscosity of water)
    - g = 32.174 ft/s^2
    """
    g = 32.174
    nu = 1.217e-5  # ft^2/s

    # unit conversions
    D_ft = D_in / 12.0
    eps_in = eps_micro_in * 1e-6
    eps_ft = eps_in / 12.0
    Q_ft3_s = Q_gpm * 0.133681 / 60.0

    # area and velocity
    A = math.pi * D_ft**2 / 4.0
    V = Q_ft3_s / A

    # relative roughness and Reynolds number
    rr = eps_ft / D_ft
    Re = V * D_ft / nu

    # friction factor
    f = ffPoint(Re, rr)

    # head loss per foot: hf/L = f * (V^2 / (2gD))
    hf_per_L = f * (V**2) / (2.0 * g * D_ft)

    return rr, Re, f, hf_per_L


def main():
    keepGoing = True

    while keepGoing:
        D_in = float(input("Enter pipe diameter (in): "))
        eps_micro_in = float(input("Enter pipe roughness (micro-in): "))
        Q_gpm = float(input("Enter flow rate (gpm): "))

        rr, Re, f, hf_per_L = calcFlowStuff(D_in, eps_micro_in, Q_gpm)

        print(f"\nRelative roughness = {rr:.6g}")
        print(f"Reynolds number    = {Re:.3f}")
        print(f"Friction factor    = {f:.6f}")
        print(f"Head loss per foot = {hf_per_L:.6f} ft/ft\n")

        PlotPoint(Re, f)

        again = input("Do another case? (y/n): ").strip().lower()
        if again != 'y':
            keepGoing = False

# endregion

# region function calls
if __name__ == "__main__":
    main()
# endregion