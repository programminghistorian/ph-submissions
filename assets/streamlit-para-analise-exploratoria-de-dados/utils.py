# Imports
import pandas as pd
import streamlit as st

from config import *

# Functions
@st.dialog(
    title="Do you want to continue the extraction?",
    on_dismiss="ignore",
    dismissible=False
)

def confirm_button(file_name: str, session_variable: str):

    st.write(f"Your file *`{file_name}`* already exists!")

    with st.container(
        border=True,
        horizontal_alignment="center",
        vertical_alignment="center"
    ):

        if st.button("Yes", width="stretch"):
            st.session_state[session_variable] = True
            st.rerun()

        if st.button("No", width="stretch"):
            st.rerun()

@st.cache_data(
    ttl="1h",
    show_spinner="*Loading the sample data (valid for one hour)...*"
)

def load_data(file_path: Path) -> pd.DataFrame:

    df = pd.read_csv(
        filepath_or_buffer=file_path,
        encoding=DEFAULT_ENCODING,
        usecols=TARGETED_COLUMNS
    )

    return df