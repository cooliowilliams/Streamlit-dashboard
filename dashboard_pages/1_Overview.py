import streamlit as st
from utils.data_loader import load_dataset

def run():
    st.header("Overview: Malaria & Typhoid (Nigeria & Kenya, 2020–2025)")
    df = load_dataset()

    if df.empty:
        st.warning("No data loaded. Check your CSV.")
        return

    # Show dataset preview
    st.subheader("Dataset Preview")
    st.dataframe(df.head(10))

    # Key metrics
    total_cases = int(df['cases'].sum())
    total_deaths = int(df['deaths'].sum())
    cfr = (total_deaths / total_cases * 100) if total_cases > 0 else 0

    st.subheader("Key Metrics (2020–2025)")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Cases", f"{total_cases:,}")
    col2.metric("Total Deaths", f"{total_deaths:,}")
    col3.metric("Case Fatality Rate", f"{cfr:.2f}%")






