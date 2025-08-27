# Visualize simulation results.
import numpy as np
import matplotlib.pyplot as plt
from Config import Th, Tc, lz, LZ, NS
import os

plt.rcParams['font.family'] = ['Arial']
plt.rcParams['font.size'] = 10.5
plt.rcParams['font.style'] = 'normal'
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['mathtext.default'] = 'regular'

FL = np.loadtxt(open('.\\result\\FL1.csv', 'rb'), delimiter=',', skiprows=0)
T = np.loadtxt(open('.\\result\\T1.csv', 'rb'), delimiter=',', skiprows=0)
FL_ave = np.zeros(NS)
T_ave = np.zeros(NS)
z = np.arange(0, NS, 1) * lz + 0.5 * lz
num_dt = FL.shape[0]
for i in range(num_dt):
    FL_ave += FL[i]
    T_ave += T[i]
FL_ave = FL_ave / num_dt
T_ave = T_ave / num_dt

fig, axes = plt.subplots(2, 1, figsize=(6, 6))
# temperature distribution
axes[0].scatter(z, T_ave, color='k', marker='o', s=2)
axes[0].set_ylabel('Temperature(K)', labelpad=1)
axes[0].set_xlabel('Position-Z(m)', labelpad=1)
axes[0].set_xlim(0, LZ)
axes[0].set_ylim(Tc, Th)
axes[0].set_yticks([99, 100, 101])  # 指定刻度位置
# heat flux distribution
axes[1].scatter(z, FL_ave, color='k', marker='o', s=2)
axes[1].set_ylabel('Heat flux($W·m^{-2}$)', labelpad=1)
axes[1].set_xlabel('Position-Z(m)', labelpad=1)
axes[1].set_xlim(0, LZ)
axes[1].set_ylim(0.5 * sum(FL_ave) / NS, 1.5 * sum(FL_ave) / NS)
plt.tight_layout(pad=0.75, w_pad=0.75, h_pad=0.5)
# plt.savefig('.\\result\\1.tiff', dpi=300, bbox_inches='tight')
plt.show()

# effective thermal conductivity
keff = (NS-2)*lz*sum(FL_ave) / (NS*(T_ave[0]-T_ave[NS-1]))
print('effective thermal conductivity:', keff)

