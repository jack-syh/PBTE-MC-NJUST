# Configure the simulation parameters
# Four examples are listed
# ############################################################
import numpy as np
# ############################################################
# Example 1: intrinsic scattering only in GaN bulk,100K
# physical constants
KB = 1.380649e-23   # Boltzmann constant, J/K
hp = 1.0548718e-34  # reduced Planck constant, J·s
# phonon information
[D0, E0] = [-2.03779187e-07, 4.73580272e+03]  # TA1
[C1, D1, E1] = [-1.11995198e-17, 6.16834177e-08, 3.89175960e+03]  # TA2
[A2, B2, C2, D2, E2] = [1.89042020e-36, -4.69649072e-26, 3.49284971e-16, -1.06582542e-06, 8.37149565e+03]  # LA
qm = 1.137534e10  # maximum value of wave vector, rad/m
num_qpoints = 1000
dq = qm / num_qpoints
q = np.loadtxt(open('.\\input\\q_GaN.csv', 'rb'), delimiter=',', skiprows=0)
w = np.loadtxt(open('.\\input\\w_GaN.csv', 'rb'), delimiter=',', skiprows=0)
# phonon scattering mechanisms
# intrinsic scattering
[a1, a2, a3] = [2.2e-33, 3, 1]
[b1, b2, b3] = [9.6e-11, 1, 3]
# boundary scattering
alpha = 0.1
Lc = 2.4e-3
LL = alpha * Lc
dd = 1
# defect scattering
A = 0
beta = 0
# time-space simulation domain
# isothermal boundary
Th = 101
Tc = 99
dt = 5e-11   # time step
lx = 5e-6    # cell dimensinons
ly = 5e-6
lz = 5e-7
LZ = 4e-5
NS = 80      # cell number
Nph = 4000   # simulated phonon number per cell
N1 = 200000   # rows of the calculating array

# ############################################################
# Example 2:  intrinsic + boundary scattering in GaN bulk,100K
# # physical constants
# KB = 1.380649e-23   # Boltzmann constant, J/K
# hp = 1.0548718e-34  # reduced Planck constant, J·s
# # phonon information
# [D0, E0] = [-2.03779187e-07, 4.73580272e+03]  # TA1
# [C1, D1, E1] = [-1.11995198e-17, 6.16834177e-08, 3.89175960e+03]  # TA2
# [A2, B2, C2, D2, E2] = [1.89042020e-36, -4.69649072e-26, 3.49284971e-16, -1.06582542e-06, 8.37149565e+03]  # LA
# qm = 1.137534e10  # maximum value of wave vector, rad/m
# num_qpoints = 1000
# dq = qm / num_qpoints
# q = np.loadtxt(open('.\\input\\q_GaN.csv', 'rb'), delimiter=',', skiprows=0)
# w = np.loadtxt(open('.\\input\\w_GaN.csv', 'rb'), delimiter=',', skiprows=0)
# # phonon scattering mechanisms
# # intrinsic scattering
# [a1, a2, a3] = [2.2e-33, 3, 1]
# [b1, b2, b3] = [9.6e-11, 1, 3]
# # boundary scattering
# alpha = 0.1
# Lc = 2.4e-3
# LL = alpha * Lc
# dd = 0
# # defect scattering
# A = 0
# beta = 0
# # time-space simulation domain
# # isothermal boundary
# Th = 101
# Tc = 99
# dt = 5e-11   # time step
# lx = 5e-6    # cell dimensinons
# ly = 5e-6
# lz = 5e-7
# LZ = 4e-5
# NS = 80      # cell number
# Nph = 4000   # simulated phonon number per cell
# N1 = 200000   # rows of the calculating array

# ############################################################
# Example 3: intrinsic + defect scattering in GaN bulk,100K
# # physical constants
# KB = 1.380649e-23   # Boltzmann constant, J/K
# hp = 1.0548718e-34  # reduced Planck constant, J·s
# # phonon information
# [D0, E0] = [-2.03779187e-07, 4.73580272e+03]  # TA1
# [C1, D1, E1] = [-1.11995198e-17, 6.16834177e-08, 3.89175960e+03]  # TA2
# [A2, B2, C2, D2, E2] = [1.89042020e-36, -4.69649072e-26, 3.49284971e-16, -1.06582542e-06, 8.37149565e+03]  # LA
# qm = 1.137534e10  # maximum value of wave vector, rad/m
# num_qpoints = 1000
# dq = qm / num_qpoints
# q = np.loadtxt(open('.\\input\\q_GaN.csv', 'rb'), delimiter=',', skiprows=0)
# w = np.loadtxt(open('.\\input\\w_GaN.csv', 'rb'), delimiter=',', skiprows=0)
# # phonon scattering mechanisms
# # intrinsic scattering
# [a1, a2, a3] = [2.2e-33, 3, 1]
# [b1, b2, b3] = [9.6e-11, 1, 3]
# # boundary scattering
# alpha = 0.1
# Lc = 2.4e-3
# LL = alpha * Lc
# dd = 1
# # defect scattering
# A = 6.02e-33
# beta = -1
# # time-space simulation domain
# # isothermal boundary
# Th = 101
# Tc = 99
# dt = 5e-11   # time step
# lx = 5e-6    # cell dimensinons
# ly = 5e-6
# lz = 5e-7
# LZ = 4e-5
# NS = 80      # cell number
# Nph = 4000   # simulated phonon number per cell
# N1 = 200000   # rows of the calculating array

# ############################################################
# Example 4:  intrinsic + boundary + defect scattering in GaN bulk,100K
# # physical constants
# KB = 1.380649e-23   # Boltzmann constant, J/K
# hp = 1.0548718e-34  # reduced Planck constant, J·s
# # phonon information
# [D0, E0] = [-2.03779187e-07, 4.73580272e+03]  # TA1
# [C1, D1, E1] = [-1.11995198e-17, 6.16834177e-08, 3.89175960e+03]  # TA2
# [A2, B2, C2, D2, E2] = [1.89042020e-36, -4.69649072e-26, 3.49284971e-16, -1.06582542e-06, 8.37149565e+03]  # LA
# qm = 1.137534e10  # maximum value of wave vector, rad/m
# num_qpoints = 1000
# dq = qm / num_qpoints
# q = np.loadtxt(open('.\\input\\q_GaN.csv', 'rb'), delimiter=',', skiprows=0)
# w = np.loadtxt(open('.\\input\\w_GaN.csv', 'rb'), delimiter=',', skiprows=0)
# # phonon scattering mechanisms
# # intrinsic scattering
# [a1, a2, a3] = [2.2e-33, 3, 1]
# [b1, b2, b3] = [9.6e-11, 1, 3]
# # boundary scattering
# alpha = 0.1
# Lc = 2.4e-3
# LL = alpha * Lc
# dd = 0
# # defect scattering
# A = 6.02e-33
# beta = -1
# # time-space simulation domain
# # isothermal boundary
# Th = 101
# Tc = 99
# dt = 5e-11   # time step
# lx = 5e-6    # cell dimensinons
# ly = 5e-6
# lz = 5e-7
# LZ = 4e-5
# NS = 80      # cell number
# Nph = 4000   # simulated phonon number per cell
# N1 = 200000   # rows of the calculating array
