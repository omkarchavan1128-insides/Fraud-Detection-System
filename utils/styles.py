import streamlit as st


def load_css():

    st.markdown(
        """
<style>

body{
background:#0E1117;
}

.block-container{
padding-top:2rem;
}

h1{
color:#00E5FF;
}

.stButton>button{

background:#00E5FF;

color:black;

border-radius:10px;

height:45px;

font-weight:bold;

}

.stMetric{

background:#1c1f26;

padding:10px;

border-radius:10px;

}

</style>
""",
        unsafe_allow_html=True
    )
