import streamlit as st
from prophet import Prophet
import plotly.express as px
from utils.data_loader import load_dataset

def run():
    st.header("🔮 Disease Forecasting")
    df = load_dataset()
    if df.empty:
        st.warning("No data loaded.")
        return

    disease = st.selectbox("Select Disease", df['disease'].unique())
    country = st.selectbox("Select Country", df['country'].unique())

    filtered = df[(df['disease']==disease) & (df['country']==country)]
    if filtered.shape[0] < 2:
        st.warning("Not enough data to forecast.")
        return

    data = filtered[['date', 'cases']].rename(columns={'date':'ds','cases':'y'})
    model = Prophet()
    model.fit(data)

    future = model.make_future_dataframe(periods=60)
    forecast = model.predict(future)

    fig = px.line(forecast, x='ds', y='yhat', title=f"Forecasting Future {disease} Cases in {country}")
    st.plotly_chart(fig, width='stretch')
