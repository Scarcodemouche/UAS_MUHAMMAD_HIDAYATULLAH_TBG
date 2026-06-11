import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

df = pd.read_csv("attendance_data.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

df["hour"] = df["timestamp"].dt.hour

X = df[["hour"]]
y = df["attendance_count"]

model = LinearRegression()

model.fit(X, y)

joblib.dump(model, "attendance_model.pkl")

print("Model berhasil disimpan")