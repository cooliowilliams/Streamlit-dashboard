import streamlit as st
import pandas as pd
from pathlib import Path

def load_dataset():
    csv_path = Path("data") / "malaria_typhoid_nigeria_kenya_2020_2025.csv"
    
    if not csv_path.exists():
        st.error(f"CSV file not found: {csv_path}")
        return pd.DataFrame()

    try:
        df = pd.read_csv(csv_path)
        df.columns = df.columns.str.strip()
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'], errors='coerce')
        return df
    except Exception as e:
        st.error(f"Error reading CSV: {e}")
        return pd.DataFrame()

