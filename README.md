# Battery State Estimation and Lithium-Ion Cell Modeling

## Overview

This project implements a lithium-ion battery equivalent-circuit model using Python and validates the model against NASA battery aging datasets.

The project demonstrates battery state estimation concepts commonly used in Battery Management Systems (BMS), including:

* State of Charge (SOC) estimation
* Equivalent Circuit Modeling (ECM)
* Thevenin battery modeling
* Dynamic RC network simulation
* Experimental data validation
* Voltage prediction error analysis

## Dataset

NASA Ames Prognostics Center of Excellence Battery Dataset

Battery used:

* B0025

## Methodology

### 1. State of Charge Estimation

SOC was estimated using Coulomb Counting:

SOC(t) = SOC0 − (1/Q)∫I(t)dt

### 2. Battery Model

A first-order Thevenin equivalent circuit model was implemented consisting of:

* Open Circuit Voltage (OCV)
* Internal resistance (R0)
* RC polarization branch (R1-C1)

### 3. Validation

Model predictions were compared with experimental voltage measurements from the NASA battery dataset.

Performance was evaluated using Root Mean Square Error (RMSE).

## Results

* Dataset: NASA B0025
* Samples: 641
* Battery Capacity: 1.847 Ah
* Charge Removed: 1.936 Ah
* Initial SOC: 100%
* Final SOC: 0%
* Voltage RMSE: 0.25 V

## Technologies

* Python
* NumPy
* Pandas
* SciPy
* Matplotlib

## Author

Ajmal Navas
