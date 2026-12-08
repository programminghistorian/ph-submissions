# Imports
import streamlit as st

from config import *
from components.main import render_main_section
from components.sidebar.extract_section import render_extract_section
from components.sidebar.transform_section import render_transform_section
from components.sidebar.data_buttons import render_data_buttons

# Creating dirs
DATA_DIR.mkdir(parents=True, exist_ok=True)
DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)
DATA_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Page configuration
st.set_page_config(
    page_title="Streamlit for Exploratory Analysis",
    initial_sidebar_state="expanded",
    layout="wide"
)

# Checks
defaults = {
    "use_sample": False,

    "data": None,
    "sample_data": None,

    "confirm_deps_extraction": None,
    "confirm_deps_exp_extraction": None,
    "confirm_transformation": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Sidebar
with st.sidebar:

    if not st.session_state["use_sample"]:

        render_extract_section()
        
        render_transform_section()

        st.divider()
    
    render_data_buttons()

# Main
render_main_section()