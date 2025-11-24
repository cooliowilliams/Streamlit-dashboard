import streamlit as st
from pathlib import Path
import importlib.util

# ---------------- Page config ----------------
st.set_page_config(
    page_title="Disease Trends Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Disease Trends Dashboard")
st.write("Visualize Malaria & Typhoid trends in Nigeria and Kenya (2020–2025)")

# ---------------- Sidebar navigation ----------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Overview", "Trends", "Geography", "Forecasting"])

# ---------------- Page loader ----------------
def load_page(page_file_name: str):
    page_path = Path(__file__).parent / "dashboard_pages" / page_file_name

    if not page_path.exists():
        st.error(f"Page file not found: `{page_file_name}`")
        st.info(f"Expected location: `{page_path.resolve()}`")
        return

    module_name = f"pages_module_{page_file_name.replace('.', '_')}"
    spec = importlib.util.spec_from_file_location(module_name, page_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    if hasattr(module, "run"):
        module.run()
    else:
        st.warning(f"`{page_file_name}` is loaded but has no `run()` function.")

# ---------------- Routing ----------------
if page == "Overview":
    load_page("1_Overview.py")
elif page == "Trends":
    load_page("2_Trends.py")
elif page == "Geography":
    load_page("3_Geographical_Analysis.py")
elif page == "Forecasting":
    load_page("4_Forecasting.py")
