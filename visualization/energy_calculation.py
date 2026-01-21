import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "sensor_data.csv")
STATIC_PATH = os.path.join(BASE_DIR, "..", "backend", "static")

os.makedirs(STATIC_PATH, exist_ok=True)

data = pd.read_csv(DATA_PATH)

LIGHT = 5
AC = 10
VENT = 3

traditional = []
smart = []

for occ in data["occupancy"]:
    traditional.append(LIGHT + AC + VENT)
    smart.append(LIGHT + AC + VENT if occ == 1 else 1)

total_traditional = sum(traditional)
total_smart = sum(smart)

savings = round(((total_traditional - total_smart) / total_traditional) * 100, 2)

plt.figure()
plt.plot(traditional, label="Traditional Building")
plt.plot(smart, label="Smart Building")
plt.legend()
plt.xlabel("Time")
plt.ylabel("Energy Units")
plt.title("Energy Consumption Comparison")
plt.savefig(os.path.join(STATIC_PATH, "energy.png"))
plt.close()

print("Energy savings:", savings)
