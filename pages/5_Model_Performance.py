import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="Model Performance",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Model Performance Dashboard")

st.markdown("Evaluate the trained Fraud Detection model.")

st.markdown("---")

# ---------------------------------------------------
# Load Dataset
# ---------------------------------------------------

@st.cache_data
def load_dataset():
    return pd.read_csv("data/creditcard.csv")

# ---------------------------------------------------
# Load Model
# ---------------------------------------------------

@st.cache_resource
def load_model():

    model = joblib.load("models/fraud_model.pkl")

    scaler = joblib.load("models/scaler.pkl")

    return model, scaler

try:

    df = load_dataset()

    model, scaler = load_model()

except Exception as e:

    st.error(e)

    st.stop()

# ---------------------------------------------------
# Prepare Data
# ---------------------------------------------------

X = df.drop("Class", axis=1)

y = df["Class"]

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)

X_test_scaled = scaler.transform(X_test)

# ---------------------------------------------------
# Prediction
# ---------------------------------------------------

prediction = model.predict(X_test_scaled)

# ---------------------------------------------------
# Metrics
# ---------------------------------------------------

accuracy = accuracy_score(
    y_test,
    prediction
)

precision = precision_score(
    y_test,
    prediction
)

recall = recall_score(
    y_test,
    prediction
)

f1 = f1_score(
    y_test,
    prediction
)

# ---------------------------------------------------
# KPI Cards
# ---------------------------------------------------

st.subheader("Performance Metrics")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Accuracy",
        f"{accuracy*100:.2f}%"
    )

with c2:
    st.metric(
        "Precision",
        f"{precision*100:.2f}%"
    )

with c3:
    st.metric(
        "Recall",
        f"{recall*100:.2f}%"
    )

with c4:
    st.metric(
        "F1 Score",
        f"{f1*100:.2f}%"
    )

st.markdown("---")

# ---------------------------------------------------
# Metric Chart
# ---------------------------------------------------

metric_df = pd.DataFrame({

    "Metric": [

        "Accuracy",

        "Precision",

        "Recall",

        "F1 Score"

    ],

    "Value": [

        accuracy,

        precision,

        recall,

        f1

    ]

})

fig = px.bar(

    metric_df,

    x="Metric",

    y="Value",

    text="Value",

    title="Model Evaluation Metrics"

)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.markdown("---")
