# Imports
import streamlit as st

from config import *
from etl.load import save_csv
from utils import confirm_button
from etl.transform import create_df

# Functions
def render_transform_section():

    with st.expander(
        label="Transform",
        width="stretch",
        expanded=False
    ):

        transf_button_enabling = (
            not DEPUTIES_RAW_FILE_JSON.exists()
            or
            not DEPUTIES_RAW_EXPENSES_FILE_JSON.exists()
        )

        with st.container(
            border=True,
            vertical_alignment="center",
            horizontal_alignment="right",
            horizontal=True,
            width="stretch"
        ):
            
            st.text(
                body="",
                text_alignment="center",
                help=f":small[*You must extract the deputies and their expenses first!*]"
            )

            if st.button(
                label="Transform raw data to CSV",
                width="stretch",
                disabled=transf_button_enabling,
                type="primary"
            ):

                if DATA_OUTPUT_FILE.exists():

                    if not st.session_state["confirm_transformation"]:
                    
                        confirm_button(
                            file_name=DATA_OUTPUT_FILE.name,
                            session_variable="confirm_transformation"
                        )

                else:

                    st.session_state["confirm_transformation"] = True

            if st.session_state["confirm_transformation"]:

                st.session_state["confirm_transformation"] = None
                
                df = create_df(
                    raw_deputies_file=DEPUTIES_RAW_FILE_JSON,
                    raw_expenses_file=DEPUTIES_RAW_EXPENSES_FILE_JSON
                )

                with st.spinner():

                    res = save_csv(data=df, file=DATA_OUTPUT_FILE)

                    if isinstance(res, bool) and res:

                        st.toast(
                            body=":green[The file was saved successfully!]",
                            duration="short",
                            icon="✅"
                        )

                    else:

                        st.toast(
                            body=f"{res}",
                            duration="infinite"
                        )