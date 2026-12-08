# Imports
import pandas as pd
import streamlit as st
import plotly.express as px

from config import *
from etl.transform import table_of_counts_and_percentages, filter_by_subject, calculate_total_expenses, monthly_expenses

# Functions
def render_data_visualization(df: pd.DataFrame):

    with st.expander(
        label="Visualization parameters",
        expanded=False
    ):

        with st.container(
            border=True,
            gap="small",
            horizontal=False,
            horizontal_alignment="center",
            vertical_alignment="center",
            width="stretch"
        ):

            st.checkbox(
                label="Select deputies?",
                value=False,
                width="stretch",
                key="select_deputies_enabling"
            )

            st.multiselect(
                label="Select some deputies",
                options=df["nome"].unique(),
                disabled= not st.session_state["select_deputies_enabling"], # and st.session_state["use_sample"],
                key="name_list"
            )

            if st.session_state["select_deputies_enabling"]:

                names = st.session_state["name_list"]

            else:

                names = None

            st.checkbox(
                label="Expand charts?",
                value=False,
                width="stretch",
                key="expand_charts"
            )

    if not st.session_state["select_deputies_enabling"]:

        with st.container(
            border=True,
            horizontal=False,
            gap="medium",
            horizontal_alignment="center",
            vertical_alignment="center",
            width="stretch"
        ):

            with st.expander(
                label="***Complete dataframe***",
                expanded=st.session_state["expand_charts"],
                width="stretch"
            ):

                st.dataframe(
                    data=df,
                    width="stretch"
                )

            for duo in [
                ["siglaPartido", "Political Party"],
                ["siglaUf", "Federative Unit"],
                ["tipoDespesa", "Expense Type"],
                ["nomeFornecedor", "Supplier"]
            ]:

                col, new_name = duo

                with st.expander(
                    label=f'***About :blue["{col}"]***',
                    expanded=st.session_state["expand_charts"],
                    width="stretch"
                ):

                    with st.container(
                        border=False,
                        gap="medium",
                        horizontal=False
                    ):
        
                        st.dataframe(
                            table_of_counts_and_percentages(
                                data=df,
                                column_to_count=col,
                                axis_new_name=new_name
                            ),
                            width="stretch",
                            hide_index=True
                        )

    if st.session_state["select_deputies_enabling"] and names:

        for i in range(0, len(names), 2):

            cols = st.columns(2, gap="small")

            for j in range(2):

                if i + j >= len(names):
                    continue

                name = names[i + j]

                deputy_df = filter_by_subject(df, name)

                with cols[j]:

                    with st.container(
                        border=True,
                        vertical_alignment="top",
                        height=350,
                        gap="small"
                    ):

                        political_party, image_link, uri = (
                            deputy_df["siglaPartido"].iloc[0],
                            deputy_df["urlFoto"].iloc[0],
                            deputy_df["uri"].iloc[0]
                        )

                        with st.container(horizontal_alignment="center"):

                            st.image(
                                image=image_link,
                                caption=f"[{name} ({political_party})]({uri})",
                                link=image_link,
                                width=180
                            )

                        if (
                            deputy_df.empty
                            or
                            deputy_df[list(EXPENSES_COLUMNS.keys())].isna().all().any()
                        ):
                            st.info("No expense data!")
                            continue

                        with st.expander(
                            label="Financial overview",
                            expanded=st.session_state["expand_charts"],
                            width="stretch"
                        ):

                            metrics = calculate_total_expenses(data=deputy_df)
                            
                            for column, values in metrics.items():

                                with st.container(border=True, gap="xsmall"):

                                    with st.container(
                                        border=False,
                                        horizontal=True,
                                        gap="xxsmall"
                                    ):
                                    
                                        st.write(f":blue[**{column}**]")

                                        st.text(
                                            body="",
                                            help=f"{EXPENSES_COLUMNS.get(column)} Source: {API_DOC}."
                                        )

                                    col1, col2 = st.columns(2)

                                    col1.metric(
                                        ":violet[Positive]",
                                        f":green[{values["Positive"]}]"
                                    )

                                    col2.metric(
                                        ":violet[Negative]",
                                        f":red[{values["Negative"]}]"
                                    )

                                    col3, col4 = st.columns(2)

                                    col3.metric(
                                        ":violet[Balance]",
                                        f":green[{values["Balance"]}]" if "-" not in values["Balance"] else f":red[{values["Balance"]}]"
                                    )
                                    
                                    col4.metric(
                                        ":violet[Absolute Total]",
                                        f":green[{values["Absolute Total"]}]" if "-" not in values["Absolute Total"] else f":red[{values["Absolute Total"]}]"
                                    )

                        with st.expander(
                            label="Expenses per Month",
                            expanded=st.session_state["expand_charts"],
                            width="stretch"
                        ):

                            for column in list(EXPENSES_COLUMNS.keys()):

                                monthly = monthly_expenses(
                                    deputy_df,
                                    expense_column=column
                                )

                                with st.container(
                                    border=True,
                                    horizontal=False,
                                    gap="xxsmall"
                                ):


                                    with st.container(
                                        border=False,
                                        horizontal=True,
                                        gap="xxsmall"
                                    ):
                                    
                                        st.write(f":blue[**{column}**]")

                                        st.text(
                                            body="",
                                            help=f"{EXPENSES_COLUMNS.get(column)} Source: {API_DOC}."
                                        )

                                    fig = px.line(
                                        monthly,
                                        x="Period",
                                        y=[
                                            "Positive",
                                            "Negative",
                                            "Balance",
                                            "Absolute Total"
                                        ],
                                        markers=True,
                                        labels={
                                            "Period": "Period",
                                            "value": "Amount (BRL)",
                                            "variable": "Metric"
                                        }
                                    )

                                    st.plotly_chart(
                                        fig,
                                        width="stretch",
                                        key=f"{name}_fig_{column}"
                                    )

                        with st.expander(
                            label="Top Suppliers",
                            expanded=st.session_state["expand_charts"],
                            width="stretch"
                        ):

                            st.dataframe(
                                table_of_counts_and_percentages(
                                    data=deputy_df,
                                    column_to_count="nomeFornecedor",
                                    axis_new_name="Supplier"
                                ),
                                width="stretch",
                                hide_index=True
                            )

                        with st.expander(
                            label="Expenses Types",
                            expanded=st.session_state["expand_charts"],
                            width="stretch"
                        ):

                            st.dataframe(
                                table_of_counts_and_percentages(
                                    data=deputy_df,
                                    column_to_count="tipoDespesa",
                                    axis_new_name="Expense Type"
                                ),
                                width="stretch",
                                hide_index=True
                            )

def render_main_section():

    if st.session_state["use_sample"]:

        render_data_visualization(df=st.session_state["sample_data"])

    else:

        if st.session_state["data"] is None:

            st.info(
                body="To proceed with the analysis, you first need to extract and transform the data (or use the sample CSV)."
            )

        elif st.session_state["data"].empty:

            st.warning(
                body="The Dataframe is empty!"
            )

        else:

            render_data_visualization(df=st.session_state["data"])
