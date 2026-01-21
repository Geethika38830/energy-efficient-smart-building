import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib
import os

# ✅ SAFE PATH HANDLING
base_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(base_dir, "..", "data", "sensor_data.csv")

data = pd.read_csv(data_path)

X = data[["temperature", "co2"]]
y = data["occupancy"]

model = DecisionTreeClassifier()
model.fit(X, y)

model_path = os.path.join(base_dir, "occupancy_model.pkl")
joblib.dump(model, model_path)

print("✅ ML model trained and saved successfully")
