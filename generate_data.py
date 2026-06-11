import pandas as pd
import random
from datetime import datetime, timedelta

buildings = [
    "Fakultas Sains dan Teknologi",
    "Perpustakaan",
    "Auditorium"
]

start_time = datetime(2025, 1, 1, 7, 0, 0)

data = []

for i in range(100):
    timestamp = start_time + timedelta(minutes=i)

    for building in buildings:
        attendance = random.randint(20, 300)

        data.append([
            timestamp,
            building,
            attendance
        ])

df = pd.DataFrame(
    data,
    columns=[
        "timestamp",
        "building",
        "attendance_count"
    ]
)

df.to_csv("attendance_data.csv", index=False)

print("Data berhasil dibuat")
print(df.head())