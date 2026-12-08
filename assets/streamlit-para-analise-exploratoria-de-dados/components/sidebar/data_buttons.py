# Imports
import time
import shutil
import streamlit as st
from pathlib import Path

from config import *
from utils import load_data

# Functions
def render_data_buttons():

    if st.button(
        label="Load data",
        width="stretch",
        disabled= not DATA_OUTPUT_FILE.exists()
    ):

        if st.session_state["use_sample"]:
            
            st.toast(
                body=":red[Disable the sample data first!]",
                duration="infinite",
                icon="⚠️"
            )

        else:

            try:

                st.session_state["data"] = load_data(DATA_OUTPUT_FILE)

            except (
                OSError,
                UnicodeDecodeError,
                ValueError
            ) as error:

                st.toast(
                    body=f""":red[Error reading the CSV file:]
                    {error}
                    """,
                    duration="infinite",
                    icon="⚠️"
                )

    sample_button_label = "Use sample" if not st.session_state["use_sample"] else "Disable sample"

    if st.button(
        label=f"{sample_button_label}",
        width="stretch"
    ):

        st.session_state["use_sample"] = not st.session_state["use_sample"]

        if st.session_state["sample_data"] is None or st.session_state["sample_data"].empty:

            try:

                st.session_state["sample_data"] = load_data(DATA_EXAMPLE_OUTPUT_FILE)

            except (
                OSError,
                UnicodeDecodeError,
                ValueError
            ) as error:

                st.toast(
                    body=f""":red[Error reading the CSV file:]
                    {error}
                    """,
                    duration="infinite",
                    icon="⚠️"
                )

        st.rerun()

    if st.button(
        label="Delete your data",
        type="primary",
        width="stretch"
    ):

        if (
            DEPUTIES_RAW_FILE_JSON.exists()
            or
            DEPUTIES_RAW_EXPENSES_FILE_JSON.exists()
            or
            DATA_OUTPUT_FILE.exists()
        ):

            try:
                
                shutil.rmtree(DATA_OUTPUT_DIR)
                shutil.rmtree(DATA_RAW_DIR)

                st.toast(
                    body=":green[Data deleted successfully!]",
                    duration="short"
                )

                time.sleep(2)

                st.rerun()

            except Exception as error:

                st.toast(
                    body=f":red[Error deleting data]: {error}",
                    duration="infinite"
                )

        else:

            st.toast(
                body="You have no data!",
                duration=3
            )
