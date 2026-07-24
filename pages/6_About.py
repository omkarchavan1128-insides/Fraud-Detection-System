import streamlit as st

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

# ---------------------------------------------------
# Title
# ---------------------------------------------------

st.title("ℹ️ About Fraud Detection System")

st.markdown("---")

# ---------------------------------------------------
# Project Overview
# ---------------------------------------------------

st.header("📌 Project Overview")

st.write("""
The **Credit Card Fraud Detection System** is a Machine Learning application
developed to identify fraudulent credit card transactions.

The application uses a trained **Random Forest Classifier** to analyze
transaction data and classify each transaction as either **Genuine**
or **Fraudulent**.

The project is developed using **Python** and **Streamlit** to provide
an interactive and user-friendly interface.
""")

st.markdown("---")

# ---------------------------------------------------
# Features
# ---------------------------------------------------

st.header("✨ Features")

features = [
    "📊 Interactive Dashboard",
    "💳 Single Transaction Prediction",
    "📂 Batch CSV Prediction",
    "📈 Data Insights",
    "📉 Model Performance Evaluation",
    "📥 Download Prediction Reports",
    "⚡ Fast Machine Learning Predictions",
    "🎨 Modern Streamlit User Interface"
]

for feature in features:
    st.write(feature)

st.markdown("---")

# ---------------------------------------------------
# Dataset
# ---------------------------------------------------

st.header("📁 Dataset")

st.write("""
Dataset Used:

**Credit Card Fraud Detection Dataset**

- Total Transactions : **284,807**
- Fraud Transactions : **492**
- Genuine Transactions : **284,315**

Features:

- Time
- V1 - V28
- Amount
- Class
""")

st.markdown("---")

# ---------------------------------------------------
# Machine Learning Model
# ---------------------------------------------------

st.header("🤖 Machine Learning Model")

st.write("""
Algorithm Used:

✅ Random Forest Classifier

Model Workflow:

1. Data Collection
2. Data Preprocessing
3. Feature Scaling
4. Model Training
5. Fraud Prediction
6. Performance Evaluation
""")

st.markdown("---")

# ---------------------------------------------------
# Technologies
# ---------------------------------------------------

st.header("🛠 Technologies Used")

tech = [
    "Python",
    "Streamlit",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Plotly",
    "Joblib"
]

st.write(tech)

st.markdown("---")

# ---------------------------------------------------
# Folder Structure
# ---------------------------------------------------

st.header("📂 Project Structure")

st.code("""
Fraud-Detection-System/

│── app.py
│── data/
│── models/
│── pages/
│── utils/
│── assets/
│── reports/
""")

st.markdown("---")

# ---------------------------------------------------
# Future Scope
# ---------------------------------------------------

st.header("🚀 Future Enhancements")

future = [
    "Real-time Fraud Detection",
    "Live API Integration",
    "Deep Learning Models",
    "Cloud Deployment",
    "Email Alerts",
    "SMS Notifications",
    "User Authentication",
    "Database Integration",
    "Explainable AI (XAI)"
]

for item in future:
    st.write("✔", item)

st.markdown("---")

# ---------------------------------------------------
# Developer
# ---------------------------------------------------

st.header("👨‍💻 Developer")

st.success("""
Developed as an MSc Data Science Machine Learning Project.

Credit Card Fraud Detection using Machine Learning and Streamlit.
""")

st.markdown("---")

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.markdown(
    """
    <center>
        <h4>💳 Credit Card Fraud Detection System</h4>
        <p>Built with ❤️ using Streamlit & Machine Learning</p>
    </center>
    """,
    unsafe_allow_html=True
)
