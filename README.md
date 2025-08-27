I. PURPOSE 

The Python code is developed for investigating phonon thermal transport via the proposed phonon Monte Carlo (MC) simulation framework. The advantage is to decouple and quantitatively evaluate the respective contributions of intrinsic phonon-phonon scattering, boundary scattering, and defect scattering mechanisms to phonon thermal transport in practical material systems.

II. CODE

A. Disclaimer

Our code repository is open-source, free of charge, and provided "as is" without any warranty. It is developed in Python and has been uploaded to GitHub. The authors disclaim all liability for any damages arising from its use under any circumstances. Upon using this code to produce any publication or teaching material, please cite it as
"Yaohua Shi, Yanhui Feng, Yingning Qiu, and Hao Wang, this paper (2025)."

B. Structure

Our code repository is organized into three subdirectories: src, input, and result. The input directory contains discretized phonon data, including wave vectors, frequencies, and group velocities. The result directory stores output data from steady-state simulations, such as temperature and heat flux.

C. Script

The src directory should contain:

  	Main.py: The main program is designed for numerically simulating the entire phonon thermal transport process.

  	Config.py: Configure simulation parameters, including spatiotemporal domain, boundary conditions, material phonon information, scattering mechanisms, and so on.

  	Isoth.py: Simulate the isothermal boundary.

  	Move.py: Simulate phonon movement and boundary scattering process.

  	Scatt.py: Simulate intrinsic and defect scattering processes.

  	Tem.py: Calculate equivalent local temperature.

  	Fig.py: Visualize steady-state temperature and heat flux distributions.

III. INSTALL AND RUN

This section aims to guide users on how to configure the environment, install, and run our code.

A. Install

  	Operating system: Windows.

  	Compilation environment: Python 3.10+.

  	Python standard libraries: numpy, multiprocessing, random, math, bisect, matplotlib, os.

After ensuring the above software environment is installed, create a new Python project and copy all script files from the src directory of our code repository into this project. This completes the code installation.

B. Run

1.	Copy the input and result directories from our code repository into the newly created Python project.
2.	Configure the simulation parameters in Config.py and set the output results path in Main.py.
3.	Run Main.py to execute the simulation.
4.	Visualize the simulation results using Fig.py.

C. Examples

Four examples are provided, including phonon thermal transport simulations of bulk GaN at 100 K under the following conditions: 1) intrinsic scattering only, 2) intrinsic + boundary scattering, 3) intrinsic + defect scattering, 4) intrinsic + boundary + defect scattering.

The configurations in Config.py contain pre-defined parameter sets for these four examples, and corresponding simulation results are available in the result directory of our code repository. The steady-state temperature and heat flux distributions are typically averaged over multiple time steps to reduce statistical uncertainty. 

It should be noted that all simulations in this study were performed on a 32-core computer. The typical computation time for a single simulation case to reach steady state from initial conditions ranges from 10 to 30 hours. To improve computational efficiency, if multiple simulation cases differ only in the scattering mechanisms considered (e.g., the provided four examples), subsequent simulations can be initialized using the steady-state phonon distribution obtained from a previous simulation, thereby reducing convergence time.
