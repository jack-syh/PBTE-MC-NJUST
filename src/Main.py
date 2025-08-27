# Phonon Monte Carlo Simulation for phonon thermal transport
# Update time: 2025.8.28
# Designer: Yaohua Shi
# ###################################################################
import numpy as np
import multiprocessing as mp
import os
from Tem import et, tem
from Isoth import isoth
from Move import move
from Scatt import scatt
from Config import KB, hp, Th, Tc, lx, ly, lz, Nph, NS, N1

if __name__ == '__main__':
    num_cores = mp.cpu_count()  # multiprocessing number
    phonon_isoth = np.zeros((Nph, 12))  # isothermal boundary array
    phonon = np.zeros((N1, 12))  # calcualating array
    Ep = et(Th) / Nph  # energy of one simulated phonon
    # storing temperature and heat flux
    Tdt = np.zeros(NS)
    Tdt += Tc
    FLdt = np.zeros(NS)
    cyc = 0  # cycle count
    # ####################################################################################
    while True:
        Ei = np.zeros(NS)
        Ti = np.zeros(NS)
        FLi = np.zeros(NS)
        # isothermal boundary
        pool = mp.Pool(num_cores)
        R1 = pool.map(isoth, phonon_isoth)
        pool.close()
        pool.join()
        phonon_isoth = np.array(R1)
        ii = 0
        for j in range(N1):
            if phonon[j, 2] == 0:
                phonon[j] = phonon_isoth[ii]
                ii += 1
            if ii == Nph:
                break
        # phonon movement and boundary scattering process
        pool = mp.Pool(num_cores)
        R2 = pool.map(move, phonon)
        pool.close()
        pool.join()
        phonon = np.array(R2)
        # Calculate equivalent local temperature of cells
        for j in range(N1):
            if phonon[j, 2] != 0:
                jj = int(phonon[j, 10] // lz)
                phonon[j, 0] = jj
                Ei[jj] += Ep
        pool = mp.Pool(num_cores)
        R3 = pool.map(tem, Ei)
        pool.close()
        pool.join()
        Ti = np.array(R3)
        Tdt = np.vstack((Tdt, Ti))
        for j in range(N1):
            if phonon[j, 2] != 0:
                phonon[j, 11] = Ti[int(phonon[j, 0])]
        # Simulate intrinsic and defect scattering processes
        pool = mp.Pool(num_cores)
        R4 = pool.map(scatt, phonon)
        pool.close()
        pool.join()
        phonon = np.array(R4)
        # Calculate heat flux
        for i in range(N1):
            if phonon[i, 2] != 0:
                FLi[int(phonon[i, 0])] += Ep * phonon[i, 5] * phonon[i, 7]
        FLi = FLi / (lx * ly * lz)
        FLdt = np.vstack((FLdt, FLi))
        cyc += 1
        # ########################################################################
        # determine whether a steady state is reached and store the simulation results
        if cyc > 1000:
            num_dt = 1000
            FL_ave = np.zeros(NS)
            for i in range(num_dt):
                FL_ave += FLdt[cyc - num_dt + i]
            FL_ave = FL_ave / num_dt
            if (max(FL_ave) - sum(FL_ave) / NS) / (sum(FL_ave) / NS) < 0.05 and (min(FL_ave) - sum(FL_ave) / NS) / (
                    sum(FL_ave) / NS) < 0.05:
                filename1 = 'FL1.csv'
                res1 = os.path.join(".\\result", filename1)
                np.savetxt(res1, FLdt[cyc - num_dt:], fmt='%.18e', delimiter=',')
                filename2 = 'T1.csv'
                res2 = os.path.join(".\\result", filename2)
                np.savetxt(res2, Tdt[cyc - num_dt:], fmt='%.5f', delimiter=',')
                break
