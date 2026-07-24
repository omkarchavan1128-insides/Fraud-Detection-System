import streamlit as st

st.set_page_config(
    page_title="Fraud Detection System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CSS ----------
st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

.title{
    text-align:center;
    color:#00E5FF;
    font-size:45px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:white;
    font-size:20px;
}

.card{
    background:#1c1f26;
    padding:25px;
    border-radius:15px;
    border:1px solid #2c313a;
    box-shadow:0px 0px 15px rgba(0,229,255,0.2);
}

.metric{
    text-align:center;
    font-size:28px;
    color:#00E5FF;
    font-weight:bold;
}

.footer{
    text-align:center;
    color:gray;
    padding-top:20px;
}

</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/2092/2092663.png",
    width=120
)

st.sidebar.title("🛡️ Fraud Detection")

st.sidebar.success("Navigation")

st.sidebar.info("""
Use the sidebar to navigate through

• Dashboard

• Prediction

• Batch Prediction

• Data Insights

• Model Performance

• About
""")

# ---------- Home ----------

st.markdown("<div class='title'>💳 Fraud Detection System</div>",
unsafe_allow_html=True)

st.markdown("<div class='subtitle'>Machine Learning based Credit Card Fraud Detection</div>",
unsafe_allow_html=True)

st.write("")

col1,col2,col3=st.columns(3)

with col1:
    st.markdown("""
    <div class='card'>
        <div class='metric'>⚡ Fast</div>
        <br>
        Predict fraud within milliseconds.
    </div>
    """,unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
        <div class='metric'>🤖 AI Powered</div>
        <br>
        Random Forest Machine Learning Model.
    </div>
    """,unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='card'>
        <div class='metric'>📈 Analytics</div>
        <br>
        Interactive Dashboard & Insights.
    </div>
    """,unsafe_allow_html=True)

st.write("")
st.write("")

st.image(
"https://images.unsplash.com/photo-1556740749-887f6717d7e4?w=1200",
use_container_width=True
)

st.markdown("---")

st.header("Project Overview")

st.write("""
This project detects fraudulent credit card transactions using
Machine Learning.

### Features

✔ Dashboard

✔ Single Prediction

✔ Batch Prediction

✔ Data Visualization

✔ Fraud Analytics

✔ Feature Importance

✔ Confusion Matrix

✔ ROC Curve

✔ Download Prediction Report

✔ Modern Interactive UI
""")

st.markdown("---")

st.header("Workflow")

st.write("""
Transaction Data

⬇

Data Cleaning

⬇

Feature Scaling

⬇

Random Forest Model

⬇

Fraud Prediction

⬇

Dashboard & Reports
""")

st.markdown("---")

st.markdown(
"<div class='footer'>Developed by Omkar | Streamlit </div>",
unsafe_allow_html=True
)
