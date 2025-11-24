import streamlit as st
import plotly.express as px
from utils.data_loader import load_dataset

def run():
    st.header("📈 Disease Trends Explorer")
    df = load_dataset()
    if df.empty:
        st.warning("No data loaded.")
        return

    disease = st.selectbox("Select Disease", df['disease'].unique())
    country = st.selectbox("Select Country", df['country'].unique())

    filtered = df[(df['disease']==disease) & (df['country']==country)]

    fig = px.line(
        filtered,
        x="date",
        y="cases",
        title=f"{disease} Cases Over Time in {country}"
    )
    st.plotly_chart(fig, width='stretch')
