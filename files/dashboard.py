import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import ast
from datetime import date
from streamlit_autorefresh import st_autorefresh

file_name = r"S:\ip\hospital_monitor.xlsx"

st.set_page_config(layout="wide")

# ================= LOGIN =================
if "login" not in st.session_state:
    st.session_state.login = False

if not st.session_state.login:
    st.title("🔐 Doctor Login")

    user = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if user == "doctor" and password == "1234":
            st.session_state.login = True
            st.rerun()
        else:
            st.error("Invalid Credentials ❌")

    st.stop()

# ================= STYLE =================
st.markdown("""
<style>
body {
    background-color: #f5f7fa;
}
</style>
""", unsafe_allow_html=True)

# ================= HEADER =================
st.title("🏥 ICU Patient Monitoring System")

# Logout
col_l, col_r = st.columns([10,1])
with col_r:
    if st.button("🚪 Logout"):
        st.session_state.login = False
        st.rerun()

# Doctor Info
c1, c2, c3 = st.columns(3)
c1.write("👨‍⚕️ Doctor: Dr. priyanka")
c2.write("🏢 Department: ICU")
c3.write("🕒 Shift: Morning")

# Calendar
st.date_input("📅 Select Date", date.today())

# Auto refresh
st_autorefresh(interval=3000)

# Load Data
try:
    df = pd.read_excel(file_name)
except:
    st.warning("Waiting for data generator...")
    st.stop()

patients = df["PatientID"].unique()

st.subheader("🛏 ICU Overview")

cols = st.columns(5)

for i, p in enumerate(patients):
    latest = df[df["PatientID"] == p].iloc[-1]

    status = "🟢 Stable"
    if latest["SpO2"] < 92 or latest["HeartRate"] > 110:
        status = "🔴 Critical"

    with cols[i]:
        st.markdown(f"### {p}")
        st.write(f"HR: {latest['HeartRate']}")
        st.write(f"SpO2: {latest['SpO2']}")
        st.write(f"Status: {status}")
        st.write(f"Operation: {latest['Operation']}")

        if st.button(f"View {p}"):
            st.session_state["selected"] = p

# Patient Detail
if "selected" in st.session_state:

    patient = st.session_state["selected"]
    st.header(f"📊 Patient Details: {patient}")

    pdf = df[df["PatientID"] == patient]
    latest = pdf.iloc[-1]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Heart Rate", latest["HeartRate"])
    c2.metric("SpO2", latest["SpO2"])
    c3.metric("Temperature", latest["Temperature"])
    c4.metric("Respiration", latest["Respiration"])

    st.write(f"🛠 Operation Status: {latest['Operation']}")
    st.write(f"⏱ Operation Time: {latest['OperationTime']}")

    # ECG
    st.subheader("ECG Monitor")
    ecg = ast.literal_eval(latest["ECG"])

    fig = go.Figure()
    fig.add_trace(go.Scatter(y=ecg, mode='lines', line=dict(color='green', width=2)))
    fig.update_layout(plot_bgcolor='black', paper_bgcolor='white', height=300)

    st.plotly_chart(fig, use_container_width=True)

    # SpO2
    st.subheader("SpO2 Trend")
    st.line_chart(pdf["SpO2"])

    # AI
    st.subheader("🧠 AI Prediction")

    hr = latest["HeartRate"]
    spo2 = latest["SpO2"]
    temp = latest["Temperature"]
    resp = latest["Respiration"]

    score = 0
    if hr > 110: score += 2
    if spo2 < 92: score += 3
    if temp > 38: score += 2
    if resp > 22: score += 1

    if score >= 5:
        st.error("🔴 HIGH RISK")
    elif score >= 3:
        st.warning("🟡 MODERATE RISK")
    else:
        st.success("🟢 STABLE")