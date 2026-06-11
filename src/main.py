import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from battery_model import TheveninBattery
from soc_estimator import SOCEstimator
from metrics import calculate_rmse


def main():
    import os
    import pandas as pd

    file_path = "../data/B0025_cycle1.csv"

    print("Loading file:")
    print(os.path.abspath(file_path))

    data = pd.read_csv(file_path)

    data = pd.read_csv(file_path)

    current = data["current"].values
    voltage = data["voltage"].values
    time = data["time"].values

    dt = np.mean(np.diff(time))

    print("Average dt =", dt)


    charge_removed_ah = np.sum(current) * dt / 3600

    print("Charge removed (Ah):", charge_removed_ah)
    print("Voltage min:", voltage.min())
    print("Voltage max:", voltage.max())

    print("Current min:", current.min())
    print("Current max:", current.max())

    time = data["time"].values

    dt = np.mean(np.diff(time))

    print("Average dt =", dt)

    soc_estimator = SOCEstimator(
        capacity_ah=1.847
    )
    print("dt =", dt)
    print("capacity =", soc_estimator.capacity_ah)

    soc = soc_estimator.coulomb_counting(
        current,
        dt
    )

    battery = TheveninBattery(
        r0=0.05,
        r1=0.03,
        c1=1000
    )

    predicted_voltage, vc = battery.simulate(
        current,
        soc,
        dt
    )
    print("Initial SOC:", soc[0])
    print("Final SOC:", soc[-1])
    print("Minimum SOC:", np.min(soc))
    print("Maximum SOC:", np.max(soc))
    measured_voltage = voltage

    rmse = calculate_rmse(
        measured_voltage,
        predicted_voltage
    )

    print(
        f"Voltage RMSE = {rmse:.4f} V"
    )

    time = np.arange(
        len(current)
    )

    plt.figure(figsize=(8, 5))
    plt.figure(figsize=(12, 6))

    plt.plot(
        time,
        current
    )

    plt.xlabel("Time (s)")
    plt.ylabel("Current (A)")
    plt.title("Current Profile")

    plt.savefig(
        "../results/current_profile.png"
    )

    plt.close()

    plt.figure(figsize=(8, 5))

    plt.plot(
        time,
        measured_voltage,
        label="Measured"
    )

    plt.plot(
        time,
        predicted_voltage,
        label="Predicted"
    )

    plt.xlabel("Time (s)")
    plt.ylabel("Voltage (V)")
    plt.legend()

    plt.title(
        "Voltage Comparison"
    )

    plt.savefig(
        "../results/voltage_comparison.png"
    )

    plt.close()

    plt.figure(figsize=(8, 5))

    plt.plot(
        time,
        soc * 100
    )

    plt.xlabel("Time (s)")
    plt.ylabel("SOC (%)")

    plt.title(
        "SOC Estimation"
    )

    plt.savefig(
        "../results/soc_estimation.png"
    )
    error = measured_voltage - predicted_voltage

    plt.figure(figsize=(8, 5))
    plt.plot(error)
    plt.xlabel("Sample")
    plt.ylabel("Voltage Error (V)")
    plt.title("Prediction Error")
    plt.savefig("../results/error_plot.png")
    plt.close()


if __name__ == "__main__":
    main()