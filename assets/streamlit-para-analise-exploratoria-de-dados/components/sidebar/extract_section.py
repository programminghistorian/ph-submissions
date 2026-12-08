# Imports
import inspect
import streamlit as st
from datetime import date

from config import *
from utils import confirm_button
from etl.load import save_json, read_json
from etl.extract import get_deputies, get_deputies_expenses

# Functions
def render_extract_section():

    with st.expander(
        label="Extract",
        width="stretch",
        expanded=False
    ):

        # General parameter
        st.text_input(
            label="Insert API",
            value=BASE_API,
            key="api",
            width="stretch"
        )

        #####################
        # DETAILED SETTINGS #
        #####################

        with st.expander(
            label="Detailed settings",
            expanded=False,
            width="stretch"
        ):

            # The deputies' expander
            with st.expander(
                label="*Regarding the extraction of deputies*",
                expanded=False,
                width="stretch"
            ):

                with st.container(
                    border=False,
                    gap="small",
                    vertical_alignment="center",
                    horizontal_alignment="center",
                    width="stretch"
                ):

                    # Inputs
                    st.checkbox(
                        label="Extract by Legislature?",
                        value=False,
                        key="dep_legis_enabling",
                        width="stretch"
                    )

                    dep_selected_legis = st.multiselect(
                        "Select one or more Legislatures",
                        options=list(range(53, 58)),
                        width="stretch",
                        key="dep_selected_legis",
                        disabled= not st.session_state["dep_legis_enabling"]
                    )

                    st.checkbox(
                        label="Convert to range?",
                        value=False,
                        width="stretch",
                        key="dep_convert_legis_to_period",
                        disabled= not st.session_state["dep_legis_enabling"]
                    )

                    # Creating the variables
                    dep_selected_legis = sorted(
                        st.session_state["dep_selected_legis"]
                    ) if st.session_state["dep_selected_legis"] else None

                    # Ensuring it is "None" if the input is not enabled
                    if not st.session_state["dep_legis_enabling"]:
                        dep_selected_legis = None
                        
                    # Converting to a period
                    if st.session_state["dep_convert_legis_to_period"]:

                        if st.session_state["dep_legis_enabling"]:

                            if dep_selected_legis:

                                dep_selected_legis = list(
                                    range(
                                        dep_selected_legis[0],
                                        dep_selected_legis[-1] + 1
                                    )
                                )

                            else:

                                st.toast(
                                    body=":red[Insert some legislatures!]",
                                    duration="infinite",
                                    icon="⚠️"
                                )

            # The deputies' expenses expander
            with st.expander(
                label="*Regarding the extraction of deputies' expenses*",
                expanded=False,
                width="stretch"
            ):

                with st.container(
                    border=False,
                    gap="small",
                    vertical_alignment="center",
                    horizontal_alignment="center",
                    width="stretch"
                ):

                    # Legislature parameters
                    st.checkbox(
                        label="Extract by Legislature?",
                        value=False,
                        width="stretch",
                        key="dep_exp_legis_enabling"
                    )

                    st.multiselect(
                        "Select one or more Legislatures",
                        options=list(range(53, 58)),
                        width="stretch",
                        disabled= not st.session_state["dep_exp_legis_enabling"],
                        key="dep_exp_selected_legis"
                    )

                    # Year parameters
                    st.checkbox(
                        label="Extract by Years?",
                        value=False,
                        width="stretch",
                        key="dep_exp_years_enabling"
                    )

                    st.multiselect(
                        "Select one or more Years",
                        options=list(
                            range(
                                2008,
                                date.today().year + 1
                            )
                        ),
                        width="stretch",
                        disabled= not st.session_state["dep_exp_years_enabling"],
                        key="dep_exp_selected_years"
                    )

                    # Ensuring XOR logic
                    can_convert = (
                        st.session_state["dep_exp_legis_enabling"]
                        != st.session_state["dep_exp_years_enabling"]
                    )

                    if st.session_state["dep_exp_legis_enabling"] and st.session_state["dep_exp_years_enabling"]:
                    
                        st.toast(
                            body=":red[You can use only parameter in deputies' expenses!]",
                            duration="infinite",
                            icon="⚠️"
                        )

                    st.checkbox(
                        label="Convert to range?",
                        value=False,
                        width="stretch",
                        disabled= not can_convert,
                        key="dep_exp_convert_to_period"
                    )

                    # Creating the variables
                    dep_exp_selected_legis = sorted(
                        st.session_state["dep_exp_selected_legis"]
                    ) if st.session_state["dep_exp_selected_legis"] and st.session_state["dep_exp_legis_enabling"] else None

                    dep_exp_selected_years = sorted(
                            st.session_state["dep_exp_selected_years"]
                        ) if st.session_state["dep_exp_selected_years"] and st.session_state["dep_exp_years_enabling"] else None

                    # Ensuring it is "None" if the input is not enabled
                    if not st.session_state["dep_exp_selected_legis"]:
                        dep_exp_selected_legis = None

                    if not st.session_state["dep_exp_selected_years"]:
                        dep_exp_selected_years = None

                    # Converting to a period
                    if st.session_state["dep_exp_convert_to_period"]:

                        if st.session_state["dep_exp_legis_enabling"]:

                            if dep_exp_selected_legis:

                                dep_exp_selected_legis = list(
                                    range(
                                        dep_exp_selected_legis[0],
                                        dep_exp_selected_legis[-1] + 1
                                    )
                                )

                            else:

                                st.toast(
                                    body=":red[Insert some legislatures!]",
                                    duration="infinite",
                                    icon="⚠️"
                                )

                        if st.session_state["dep_exp_years_enabling"]:
                        
                            if dep_exp_selected_years:

                                dep_exp_selected_years = list(
                                    range(
                                        dep_exp_selected_years[0],
                                        dep_exp_selected_years[-1] + 1
                                    )
                                )

                            else:

                                st.toast(
                                    body=":red[Insert some year!]",
                                    duration="infinite",
                                    icon="⚠️"
                                )

        ###########
        # BUTTONS #
        ###########

        with st.container(
            border=True,
            vertical_alignment="center",
            horizontal_alignment="right",
            horizontal=True,
            width="stretch"
        ):

            dep_enabling = (
                # Checkboxes and selections must be consistent
                (st.session_state["dep_legis_enabling"] and not dep_selected_legis)
            )

            st.text(
                body="",
                text_alignment="center",
                help=f":small[*{inspect.getdoc(get_deputies)}*]"
            )

            if st.button(
                label="Extract deputies",
                width="stretch",
                disabled=dep_enabling,
                type="primary"
            ):

                if DEPUTIES_RAW_FILE_JSON.exists():

                    if not st.session_state["confirm_deps_extraction"]:
                    
                        confirm_button(
                            file_name=DEPUTIES_RAW_FILE_JSON.name,
                            session_variable="confirm_deps_extraction"
                        )

                else:

                    st.session_state["confirm_deps_extraction"] = True

            if st.session_state["confirm_deps_extraction"]:

                # Ensures the loop without re-downloading
                st.session_state["confirm_deps_extraction"] = None

                with st.spinner(
                    text="Extracting deputies...",
                    show_time=True,
                    width="stretch"
                ):

                    deputies = get_deputies(
                        api=st.session_state["api"],
                        ids_legis=dep_selected_legis
                    )

                    if isinstance(deputies, str):

                        st.toast(
                            body=deputies,
                            duration="infinite",
                            icon="⚠️"
                        )

                    else:

                        res = save_json(data=deputies, file=DEPUTIES_RAW_FILE_JSON)

                        if isinstance(res, bool) and res:
                
                            st.toast(
                                body=":green[Deputies extracted with sucess!]",
                                duration="short",
                                icon="✅"
                            )

                        else:
                
                            st.toast(
                                body=f"""Error saving the file:
                                - Error: :red[{res}]
                                """,
                                duration="infinite",
                                icon="⚠️"
                            )

        # Extract deputies' expenses container
        with st.container(
            border=True,
            vertical_alignment="center",
            horizontal_alignment="right",
            horizontal=True,
            width="stretch"
        ):

            # Determining whether the button should be enabled or not                        
            dep_exp_enabling = (

                # The two checkboxes cannot have the same state
                st.session_state["dep_exp_legis_enabling"]
                == st.session_state["dep_exp_years_enabling"]

                # Legislature: checkboxes and selections must be consistent
                or (
                    st.session_state["dep_exp_legis_enabling"]
                    != bool(dep_exp_selected_legis)
                )

                # Years: checkboxes and selections must be consistent
                or (
                    st.session_state["dep_exp_years_enabling"]
                    != bool(dep_exp_selected_years)
                )
            )

            st.text(
                body="",
                text_alignment="center",
                help=f":small[*{inspect.getdoc(get_deputies_expenses)}*]"
            )

            if st.button(
                label="Extract deputies expenses",
                width="stretch",
                disabled=dep_exp_enabling,
                type="primary"
            ):

                if not DEPUTIES_RAW_FILE_JSON.exists():
            
                    st.toast(
                        body=f":red[The deputies must be extracted before!]",
                        duration="infinite",
                        icon="⚠️"
                    )

                else:

                    if DEPUTIES_RAW_EXPENSES_FILE_JSON.exists():

                        if not st.session_state["confirm_deps_exp_extraction"]:
                        
                            confirm_button(
                                file_name=DEPUTIES_RAW_EXPENSES_FILE_JSON.name,
                                session_variable="confirm_deps_exp_extraction"
                            )

                    else:

                        st.session_state["confirm_deps_exp_extraction"] = True

                if st.session_state["confirm_deps_exp_extraction"]:

                    # Ensures the loop without re-downloading
                    st.session_state["confirm_deps_exp_extraction"] = None

                    deputies = read_json(file=DEPUTIES_RAW_FILE_JSON)

                    with st.spinner(
                        text="Extracting expenses...",
                        show_time=True,
                        width="stretch"
                    ):

                        ids = [deputy.get("id") for deputy in deputies]

                        deputies_expenses = get_deputies_expenses(
                            api=BASE_API,
                            ids=ids,
                            years=st.session_state["dep_exp_selected_years"]
                        )

                        if isinstance(deputies_expenses, str):

                            st.toast(
                                body=deputies_expenses,
                                duration="infinite",
                                icon="⚠️"
                            )

                        else:
                                
                            res = save_json(
                                data=deputies_expenses,
                                file=DEPUTIES_RAW_EXPENSES_FILE_JSON
                            )

                            if isinstance(res, bool) and res:
                                
                                st.toast(
                                    body=":green[Deputies expenses extracted with sucess!]",
                                    duration="short",
                                    icon="✅"
                                )

                            else:

                                st.toast(
                                    body=f"""Error saving the file:
                                    - Error: :red[{res}]
                                    """,
                                    duration="infinite",
                                    icon="⚠️"
                                )