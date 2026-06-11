import zipfile

with zipfile.ZipFile("2. BatteryAgingARC_25_26_27_28_P1.zip", "r") as zip_ref:
    zip_ref.extractall("battery_data")
from scipy.io import loadmat
import pandas as pd

mat = loadmat(
    "battery_data/B0025.mat",
    squeeze_me=True,
    struct_as_record=False
)

battery = mat["B0025"]

for cycle in battery.cycle:

    if cycle.type == "discharge":

        data = cycle.data

        df = pd.DataFrame({
            "time": data.Time,
            "current": -data.Current_measured,
            "voltage": data.Voltage_measured,
            "temperature": data.Temperature_measured,
            "capacity": data.Capacity
        })
        print("Saved rows:", len(df))
        df.to_csv(
            "B0025_cycle1.csv",
            index=False
        )

        break
print(df.head())
print("Saved successfully")