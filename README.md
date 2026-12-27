# cfd-finite-difference-schemes

Python implementations of classic CFD and numerical-PDE schemes: iterative solvers for the 2D Laplace/heat equation, explicit heat conduction, Burgers' equation, the Sod shock tube, Taylor-Green vortex decay, a lattice Boltzmann channel flow, and lid-driven cavity flow.

## Contents

| Topic | Files |
|---|---|
| 2D Laplace / steady heat conduction (iterative solvers) | [`point gauss-seidel.py`](<point gauss-seidel.py>), [`line gauss seidel.py`](<line gauss seidel.py>), [`PSOR.py`](PSOR.py), [`LSOR.py`](LSOR.py), [`ADI.py`](ADI.py), [`ADIOR.py`](ADIOR.py), [`Laplace_2d.py`](Laplace_2d.py) |
| 1D explicit heat conduction | [`AE23B038_Punya Jain_CA1.py`](<AE23B038_Punya Jain_CA1.py>) |
| Burgers' equation | [`Burgers Equation.py`](<Burgers Equation.py>) |
| Sod shock tube (Riemann problem) | [`Shock Tube Problem - Sod's Riemann Problem.py`](<Shock Tube Problem - Sod's Riemann Problem.py>) |
| Taylor-Green vortex decay | [`Taylor-Green Vortex - Decay of Vortices.py`](<Taylor-Green Vortex - Decay of Vortices.py>) |
| Lattice Boltzmann channel flow | [`Simple 2D Lattice Boltzmann Method for Channel Flow .py`](<Simple 2D Lattice Boltzmann Method for Channel Flow .py>) |
| Lid-driven cavity / channel (incompressible Navier-Stokes) | [`AE23B004_Punya Jain_CA3_Lid-Driven.py`](<AE23B004_Punya Jain_CA3_Lid-Driven.py>), [`liod.py`](liod.py), [`lid-driven.py`](lid-driven.py), [`hbrvb.py`](hbrvb.py), [`bgdbdh.py`](bgdbdh.py) (commented-out draft) |

## Requirements

```bash
pip install numpy matplotlib tqdm
```

## Usage

Each file is a standalone script that solves one problem and plots the result:

```bash
python PSOR.py
python "Burgers Equation.py"
```

`lid-driven.py` is a work in progress and currently stops with a `TypeError` in `pressure()`; use `liod.py` or the CA3 script for the lid-driven cavity.

## Author

Punya Malaiya Jain, IIT Madras · https://punya-personal-site.vercel.app

## License

MIT License, see [`LICENSE`](LICENSE). © 2026 Punya Malaiya Jain.
