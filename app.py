import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Smart Campus Attendance Analytics",
    layout="wide"
)

# =====================
# Load Data
# =====================

df = pd.read_csv("attendance_data.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

model = joblib.load("attendance_model.pkl")

# =====================
# Sidebar
# =====================

st.sidebar.title("Filter Gedung")

building = st.sidebar.selectbox(
    "Pilih Gedung",
    df["building"].unique()
)

filtered = df[df["building"] == building]

# =====================
# KPI
# =====================

total_students = filtered["attendance_count"].sum()

st.title("Smart Campus Attendance Analytics")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Mahasiswa",
        f"{total_students:,}"
    )

with col2:
    st.metric(
        "Jumlah Record",
        len(filtered)
    )

# =====================
# Trend
# =====================

st.subheader("Grafik Tren Kehadiran")

fig, ax = plt.subplots()

ax.plot(
    filtered["timestamp"],
    filtered["attendance_count"]
)

ax.set_xlabel("Waktu")
ax.set_ylabel("Jumlah Mahasiswa")

st.pyplot(fig)

# =====================
# Prediction
# =====================

st.subheader("Prediksi Kepadatan Kampus")

hour_input = st.slider(
    "Pilih Jam",
    0,
    23,
    10
)

prediction = model.predict([[hour_input]])[0]

st.success(
    f"Prediksi jumlah mahasiswa pada jam {hour_input}:00 = {prediction:.0f}"
)