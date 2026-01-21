import random
import csv
import time
import os
from datetime import datetime

# ✅ AUTO CREATE DATA FOLDER
base_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(base_dir, "..", "data")
os.makedirs(data_dir, exist_ok=True)

file_path = os.path.join(data_dir, "sensor_data.csv")

with open(file_path, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time", "occupancy", "temperature", "co2"])

    for _ in range(500):
        time_now = datetime.now().strftime("%H:%M")

        # ✅ REALISTIC OCCUPANCY LOGIC
        occupancy = random.randint(0, 1)

        if occupancy == 1:
            # Occupied room
            temperature = random.randint(24, 30)
            co2 = random.randint(700, 1200)
        else:
            # Empty room
            temperature = random.randint(20, 24)
            co2 = random.randint(400, 600)

        writer.writerow([time_now, occupancy, temperature, co2])
        time.sleep(0.05)

print("✅ Sensor data generated successfully with realistic patterns")
