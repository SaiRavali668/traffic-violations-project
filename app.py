import streamlit as st
import pandas as pd

# Page Configuration (small clean layout)
st.set_page_config(page_title="Traffic Violations Dashboard", layout="wide")

# Load cleaned dataset
@st.cache_data
def load_data():
    df = pd.read_csv(r"D:\Traffic_Violations_Project\data\cleaned_traffic_violations.csv", low_memory=False)
    return df

df = load_data()

# Title
st.title("🚦 Traffic Violations Insight System Dashboard")

# Sidebar Filters (Project Guideline Requirement)
st.sidebar.header("🔍 Filter Data")

# Gender Filter
if "Gender" in df.columns:
    gender_filter = st.sidebar.multiselect(
        "Select Gender",
        options=df["Gender"].dropna().unique(),
        default=df["Gender"].dropna().unique()
    )
    df = df[df["Gender"].isin(gender_filter)]

# Race Filter
if "Race" in df.columns:
    race_filter = st.sidebar.multiselect(
        "Select Race",
        options=df["Race"].dropna().unique(),
        default=df["Race"].dropna().unique()
    )
    df = df[df["Race"].isin(race_filter)]

# Vehicle Type Filter
if "VehicleType" in df.columns:
    vehicle_filter = st.sidebar.multiselect(
        "Select Vehicle Type",
        options=df["VehicleType"].dropna().unique(),
        default=df["VehicleType"].dropna().unique()
    )
    df = df[df["VehicleType"].isin(vehicle_filter)]

# Date Filter
if "Date Of Stop" in df.columns:
    df["Date Of Stop"] = pd.to_datetime(df["Date Of Stop"], errors="coerce")
    date_range = st.sidebar.date_input(
        "Select Date Range",
        [df["Date Of Stop"].min(), df["Date Of Stop"].max()]
    )
    if len(date_range) == 2:
        start_date, end_date = date_range
        df = df[(df["Date Of Stop"] >= pd.to_datetime(start_date)) &
                (df["Date Of Stop"] <= pd.to_datetime(end_date))]

# Summary Metrics (Must for Evaluation)
st.subheader("📌 Key Metrics")
col1, col2, col3 = st.columns(3)

col1.metric("Total Violations", len(df))

if "Accident" in df.columns:
    accidents = (df["Accident"] == "Yes").sum()
    col2.metric("Accident Cases", accidents)

if "Alcohol" in df.columns:
    alcohol_cases = (df["Alcohol"] == "Yes").sum()
    col3.metric("Alcohol Related Cases", alcohol_cases)

# Data Preview Table (Table format requirement)
st.subheader("📄 Data Preview (Table Format)")
st.dataframe(df.head(100), use_container_width=True)

# Charts Section (Small Graphs – as you requested)
st.subheader("📊 Visual Analysis")

col4, col5 = st.columns(2)

# Top Violation Types
if "Violation Type" in df.columns:
    with col4:
        st.write("Top Violation Types")
        st.bar_chart(df["Violation Type"].value_counts().head(10))

# Vehicle Distribution
if "VehicleType" in df.columns:
    with col5:
        st.write("Vehicle Type Distribution")
        st.bar_chart(df["VehicleType"].value_counts().head(10))

# Gender Distribution
if "Gender" in df.columns:
    st.write("Gender Distribution")
    st.bar_chart(df["Gender"].value_counts())

# Race Distribution
if "Race" in df.columns:
    st.write("Race Distribution")
    st.bar_chart(df["Race"].value_counts())

# Monthly Trend (EDA Requirement)
if "Date Of Stop" in df.columns:
    df["Month"] = df["Date Of Stop"].dt.to_period("M")
    st.subheader("📅 Monthly Violation Trend")
    st.line_chart(df["Month"].value_counts().sort_index())