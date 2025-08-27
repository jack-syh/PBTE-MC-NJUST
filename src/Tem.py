# Calculate equivalent local temperature.
# ###################################################################
import numpy as np
from math import pi
from Config import KB, hp, w, q, dq, Th, Tc, lx, ly, lz

# enenrgy per cell
def et(T):
    N_f = lx * ly * lz * ((1 / (np.exp(hp * w / (KB * T)) - 1)) - (1 / (np.exp(hp * w / (KB * Tc)) - 1))) * (
            q * q / (2 * pi * pi)) * dq
    return np.sum(hp * w * N_f)

# equivalent local temperature of cell
def tem(E):
    T1 = Tc - 5
    T2 = Th + 5
    er = 1e-8 *  (et(T2) - et(T1))
    while True:
        middle = (T1 + T2) / 2
        if abs(et(middle) - E) < er:
            T = middle
            break
        else:
            if (et(T1) - E) * (et(middle) - E) < 0:
                T2 = middle
            elif (et(T1) - E) * (et(middle) - E) > 0:
                T1 = middle
    T = round(T, 5)
    return T