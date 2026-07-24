import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import os

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Fraud Prediction",
    page_icon="💳",
    layout="wide"
)

st.title("💳 Credit Card Fraud Prediction")
st.markdown("Upload a CSV file to detect fraudulent transactions.")

st.markdown("---")

# -----------------------------
# Model Paths
# -----------------------------
MODEL_PATH = "models/fraud_model.pkl"
SCALER_PATH = "models/scaler.pkl"

# -----------------------------
# Load Model
# -----------------------------
@st.cache_resource
def load_model():
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler

try:
    model, scaler = load_model()

except Exception as e:
    st.error("❌ Model files not found.")
    st.error(e)
    st.stop()

# -----------------------------
# Upload CSV
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload Transaction CSV",
    type=["csv"]
)

if uploaded_file is None:
    st.info("Please upload a CSV file.")
    st.stop()

# -----------------------------
# Read Dataset
# -----------------------------
try:
    df = pd.read_csv(uploaded_file)

except Exception as e:
    st.error("Unable to read CSV.")
    st.stop()

st.success("Dataset Uploaded Successfully")

st.write("### Preview")

st.dataframe(df.head())

st.markdown("---")

# -----------------------------
# Validate Columns
# -----------------------------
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

if len(missing_columns) > 0:

    st.error("Missing Required Columns")

    st.write(missing_columns)

    st.stop()

st.success("All Required Columns Found")

st.markdown("---")

# -----------------------------
# Prepare Features
# -----------------------------
X = df[required_columns]

scaled_data = scaler.transform(X)

# Prediction button
predict_button = st.button(
    "🚀 Predict Fraud",
    use_container_width=True
)

if not predict_button:
    st.stop()
# -----------------------------
# Make Prediction
# -----------------------------

predictions = model.predict(scaled_data)

probabilities = model.predict_proba(scaled_data)[:, 1]

# -----------------------------
# Add Results
# -----------------------------

results = df.copy()

results["Prediction"] = predictions

results["Fraud Probability (%)"] = (probabilities * 100).round(2)

results["Status"] = results["Prediction"].map({
    0: "✅ Genuine",
    1: "🚨 Fraud"
})

st.success("Prediction Completed Successfully!")

st.markdown("---")

# -----------------------------
# Metrics
# -----------------------------

total = len(results)

fraud = (results["Prediction"] == 1).sum()

genuine = (results["Prediction"] == 0).sum()

c1, c2, c3 = st.columns(3)

c1.metric("Total", total)

c2.metric("Fraud", fraud)

c3.metric("Genuine", genuine)

st.markdown("---")

# -----------------------------
# Results Table
# -----------------------------

st.subheader("Prediction Results")

st.dataframe(results, use_container_width=True)

st.markdown("---")

# -----------------------------
# Pie Chart
# -----------------------------

chart = pd.DataFrame({
    "Category": ["Genuine", "Fraud"],
    "Count": [genuine, fraud]
})

fig = px.pie(
    chart,
    values="Count",
    names="Category",
    hole=0.5,
    title="Fraud Detection Result"
)

st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Download Button
# -----------------------------

csv = results.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download Prediction Report",
    csv,
    "Prediction_Report.csv",
    "text/csv"
)
