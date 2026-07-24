import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# ---------------------------------
# Page Configuration
# ---------------------------------
st.set_page_config(
    page_title="Batch Prediction",
    page_icon="📂",
    layout="wide"
)

st.title("📂 Batch Fraud Prediction")
st.markdown("Upload a CSV file containing multiple transactions to predict fraud.")

st.markdown("---")

# ---------------------------------
# Load Model & Scaler
# ---------------------------------
@st.cache_resource
def load_model():
    model = joblib.load("models/fraud_model.pkl")
    scaler = joblib.load("models/scaler.pkl")
    return model, scaler

try:
    model, scaler = load_model()
except Exception as e:
    st.error("❌ Unable to load model files.")
    st.error(e)
    st.stop()

# ---------------------------------
# Upload CSV
# ---------------------------------
uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is None:
    st.info("Please upload a CSV file to continue.")
    st.stop()

# ---------------------------------
# Read CSV
# ---------------------------------
try:
    df = pd.read_csv(uploaded_file)
except Exception:
    st.error("Unable to read uploaded CSV.")
    st.stop()

st.success("Dataset uploaded successfully!")

st.subheader("Dataset Preview")

st.dataframe(
    df.head(),
    use_container_width=True
)

st.markdown("---")

# ---------------------------------
# Validate Required Columns
# ---------------------------------
required_columns = [
    "Time",
    "V1","V2","V3","V4","V5","V6","V7","V8","V9","V10",
    "V11","V12","V13","V14","V15","V16","V17","V18","V19",
    "V20","V21","V22","V23","V24","V25","V26","V27","V28",
    "Amount"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error("Missing Required Columns")
    st.write(missing_columns)
    st.stop()

st.success("All required columns are present.")

st.markdown("---")

# ---------------------------------
# Prepare Data
# ---------------------------------
X = df[required_columns]

scaled_data = scaler.transform(X)

predict_button = st.button(
    "🚀 Run Batch Prediction",
    use_container_width=True
)

if not predict_button:
    st.stop()
# ---------------------------------
# Run Prediction
# ---------------------------------

with st.spinner("Running Batch Prediction..."):

    predictions = model.predict(scaled_data)

    probabilities = model.predict_proba(scaled_data)[:, 1]

# ---------------------------------
# Create Result DataFrame
# ---------------------------------

results = df.copy()

results["Prediction"] = predictions

results["Fraud Probability (%)"] = (probabilities * 100).round(2)

results["Status"] = results["Prediction"].map(
    {
        0: "✅ Genuine",
        1: "🚨 Fraud"
    }
)

st.success("✅ Batch Prediction Completed Successfully!")

st.markdown("---")

# ---------------------------------
# KPI Cards
# ---------------------------------

total = len(results)

fraud = int((results["Prediction"] == 1).sum())

genuine = int((results["Prediction"] == 0).sum())

fraud_rate = (fraud / total) * 100 if total > 0 else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", total)

col2.metric("Fraud", fraud)

col3.metric("Genuine", genuine)

col4.metric("Fraud Rate", f"{fraud_rate:.2f}%")

st.markdown("---")

# ---------------------------------
# Prediction Results
# ---------------------------------

st.subheader("Prediction Results")

st.dataframe(
    results,
    use_container_width=True
)

st.markdown("---")

# ---------------------------------
# Pie Chart
# ---------------------------------

chart_df = pd.DataFrame({
    "Category": ["Genuine", "Fraud"],
    "Count": [genuine, fraud]
})

fig = px.pie(
    chart_df,
    values="Count",
    names="Category",
    hole=0.5,
    title="Fraud vs Genuine"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------------------------
# Bar Chart
# ---------------------------------

bar = px.bar(
    chart_df,
    x="Category",
    y="Count",
    color="Category",
    text="Count",
    title="Prediction Summary"
)

st.plotly_chart(
    bar,
    use_container_width=True
)

st.markdown("---")

# ---------------------------------
# Download Results
# ---------------------------------

csv = results.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Prediction Report",
    data=csv,
    file_name="batch_prediction_report.csv",
    mime="text/csv"
)
