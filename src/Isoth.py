# Simulate the isothermal boundary.
# ###################################################################
import numpy as np
from random import random
from bisect import bisect_left
from math import pi
from Config import KB, hp, Th, Tc, lx, ly, lz, num_qpoints, q, dq, w, D0, E0, C1, D1, E1, A2, B2, C2, D2, E2, a1, a2, \
    a3, b1, b2, b3, LL, dd


def isoth(phon):
    ns = phon[0]  # serial number of cell
    wf = phon[1]  # specular indicator
    branch = phon[2]  # phonon polarization branch
    qi = phon[3]  # wave vector
    wi = phon[4]  # phonon frequency
    vg = phon[5]  # group velocity
    phi = phon[6]  # solid angle
    costheta = phon[7]  # solid angle
    xi = phon[8]  # location-x
    yi = phon[9]  # location-y
    zi = phon[10]  # location-z
    Ti = phon[11]  # temperature
    ns = -1
    Ti = Th
    # phonon distribution
    N_f = ((1 / (np.exp(hp * w / (KB * Ti)) - 1)) - (1 / (np.exp(hp * w / (KB * Tc)) - 1))) * (
            q * q / (2 * pi * pi)) * dq  # 1000*3
    N = np.sum(N_f)
    N_fF = np.cumsum(N_f, axis=0)
    Fi = np.zeros(num_qpoints)  # normalized cumulative distributio
    for i in range(num_qpoints):
        Fi[i] = (N_fF[i, 0] + N_fF[i, 1] + N_fF[i, 2]) / N
    r1 = random()
    ii = bisect_left(Fi, r1)
    Pla = N_f[ii, 0] / (N_f[ii, 0] + N_f[ii, 1] + N_f[ii, 2])
    Pta = (N_f[ii, 0] + N_f[ii, 1]) / (N_f[ii, 0] + N_f[ii, 1] + N_f[ii, 2])
    r2 = random()
    r3 = random()
    if r2 <= Pla:
        branch = 1
        qi = q[ii, 0] + (2 * r3 - 1) * (dq * 0.5)
        wi = A2 * qi ** 5 + B2 * qi ** 4 + C2 * qi ** 3 + D2 * qi ** 2 + E2 * qi
        vg = abs(5 * A2 * qi ** 4 + 4 * B2 * qi ** 3 + 3 * C2 * qi ** 2 + 2 * D2 * qi + E2)
        if vg / (a1 * wi ** a2 * Ti ** a3) > LL:
            wf = dd
        else:
            wf = 1
    elif Pla < r2 <= Pta:
        branch = 2
        qi = q[ii, 0] + (2 * r3 - 1) * (dq * 0.5)
        wi = D0 * qi ** 2 + E0 * qi
        vg = abs(2 * D0 * qi + E0)
        if vg / (b1 * wi ** b2 * Ti ** b3) > LL:
            wf = dd
        else:
            wf = 1
    else:
        branch = 3
        qi = q[ii, 0] + (2 * r3 - 1) * (dq * 0.5)
        wi = C1 * qi ** 3 + D1 * qi ** 2 + E1 * qi
        vg = abs(3 * C1 * qi ** 2 + 2 * D1 * qi + E1)
        if vg / (b1 * wi ** b2 * Ti ** b3) > LL:
            wf = dd
        else:
            wf = 1
    r4 = random()
    r5 = random()
    phi = 2 * pi * r4  # [0, 2pi]
    costheta = 2 * r5 - 1  # [0, pi]
    r6 = random()
    r7 = random()
    r8 = random()
    xi = r6 * lx
    yi = r7 * ly
    zi = ns * lz + r8 * lz
    return ns, wf, branch, qi, wi, vg, phi, costheta, xi, yi, zi, Ti
