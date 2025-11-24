import streamlit as st
import plotly.express as px
from utils.data_loader import load_dataset

def run():
    st.header("🗺️ Geographic Disease Distribution")
    df = load_dataset()
    if df.empty:
        st.warning("No data loaded.")
        return

    disease = st.selectbox("Select Disease", df['disease'].unique())
    filtered = df[df['disease']==disease]

    fig = px.choropleth(
        filtered,
        locations="country_code",
        color="cases",
        hover_name="country",
        title=f"Geographic Spread of {disease}",
        projection="natural earth"
    )
    st.plotly_chart(fig, width='stretch')

