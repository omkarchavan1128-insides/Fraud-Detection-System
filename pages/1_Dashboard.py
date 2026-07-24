import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.loader import load_dataset
from utils.styles import load_css

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

load_css()

# ----------------------------
# Load Dataset
# ----------------------------
@st.cache_data
def get_data():
    return load_dataset()

df = get_data()

# ----------------------------
# Title
# ----------------------------
st.title("📊 Fraud Detection Dashboard")
st.markdown("### Credit Card Fraud Analytics")

st.markdown("---")

# ----------------------------
# Sidebar
# ----------------------------
st.sidebar.header("Dashboard Filters")

show_rows = st.sidebar.slider(
    "Rows to Display",
    100,
    len(df),
    1000
)

fraud_filter = st.sidebar.selectbox(
    "Transaction Type",
    ["All", "Fraud", "Genuine"]
)

# ----------------------------
# Filter Data
# ----------------------------
filtered_df = df.copy()

if fraud_filter == "Fraud":
    filtered_df = filtered_df[filtered_df["Class"] == 1]

elif fraud_filter == "Genuine":
    filtered_df = filtered_df[filtered_df["Class"] == 0]

filtered_df = filtered_df.head(show_rows)

# ----------------------------
# KPI Calculations
# ----------------------------
total_transactions = len(filtered_df)

fraud_transactions = len(filtered_df[filtered_df["Class"] == 1])

genuine_transactions = len(filtered_df[filtered_df["Class"] == 0])

fraud_rate = (
    fraud_transactions / total_transactions * 100
    if total_transactions > 0
    else 0
)

# ----------------------------
# KPI Cards
# ----------------------------
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Transactions",
        value=f"{total_transactions:,}"
    )

with col2:
    st.metric(
        label="Fraud Transactions",
        value=f"{fraud_transactions:,}"
    )

with col3:
    st.metric(
        label="Genuine Transactions",
        value=f"{genuine_transactions:,}"
    )

with col4:
    st.metric(
        label="Fraud %",
        value=f"{fraud_rate:.2f}%"
    )

st.markdown("---")

# ----------------------------
# Dataset Summary
# ----------------------------
st.subheader("Dataset Summary")

left, right = st.columns(2)

with left:

    st.info(f"""
Dataset Shape

Rows : {df.shape[0]}

Columns : {df.shape[1]}
""")

with right:

    st.success(f"""
Missing Values

{df.isnull().sum().sum()}
""")

st.markdown("---")

# ----------------------------
# Fraud Distribution Pie Chart
# ----------------------------
st.subheader("Fraud vs Genuine Transactions")

pie = px.pie(
    filtered_df,
    names="Class",
    hole=0.5,
    color="Class",
    title="Fraud Distribution",
    color_discrete_map={
        0: "green",
        1: "red"
    }
)

pie.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

st.plotly_chart(
    pie,
    use_container_width=True
)

st.markdown("---")

# ----------------------------
# Amount Distribution
# ----------------------------
st.subheader("Transaction Amount Distribution")

hist = px.histogram(
    filtered_df,
    x="Amount",
    nbins=60,
    title="Amount Histogram"
)

hist.update_layout(
    bargap=0.1
)

st.plotly_chart(
    hist,
    use_container_width=True
)

st.markdown("---")
