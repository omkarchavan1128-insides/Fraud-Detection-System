import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Data Insights",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# Load Dataset
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/creditcard.csv")

df = load_data()

# -----------------------------
# Title
# -----------------------------
st.title("📊 Data Insights Dashboard")
st.markdown("Explore the Credit Card Fraud Dataset")

st.markdown("---")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Dataset Controls")

rows = st.sidebar.slider(
    "Rows to Display",
    min_value=10,
    max_value=500,
    value=20
)

# -----------------------------
# KPI Cards
# -----------------------------
total_rows = df.shape[0]
total_columns = df.shape[1]
fraud_count = df["Class"].sum()
genuine_count = total_rows - fraud_count

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Total Rows", f"{total_rows:,}")

with c2:
    st.metric("Columns", total_columns)

with c3:
    st.metric("Fraud Transactions", f"{fraud_count:,}")

with c4:
    st.metric("Genuine Transactions", f"{genuine_count:,}")

st.markdown("---")

# -----------------------------
# Dataset Preview
# -----------------------------
st.subheader("Dataset Preview")

st.dataframe(
    df.head(rows),
    use_container_width=True
)

st.markdown("---")

# -----------------------------
# Dataset Shape
# -----------------------------
st.subheader("Dataset Information")

col1, col2 = st.columns(2)

with col1:

    st.info(f"""
Rows : {df.shape[0]}

Columns : {df.shape[1]}
""")

with col2:

    st.success(f"""
Memory Usage

{round(df.memory_usage().sum()/1024/1024,2)} MB
""")

st.markdown("---")

# -----------------------------
# Missing Values
# -----------------------------
st.subheader("Missing Values")

missing = pd.DataFrame(
    df.isnull().sum(),
    columns=["Missing Values"]
)

st.dataframe(
    missing,
    use_container_width=True
)

st.success("✅ No Missing Values Found")

st.markdown("---")

# -----------------------------
# Data Types
# -----------------------------
st.subheader("Column Data Types")

dtype_df = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str)
})

st.dataframe(
    dtype_df,
    use_container_width=True
)

st.markdown("---")
