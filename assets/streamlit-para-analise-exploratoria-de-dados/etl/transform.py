# Imports
import math
import pandas as pd
from pathlib import Path
from etl.load import read_json
from config import EXPENSES_COLUMNS

# Functions
def format_brl(value: int | float) -> str:
    if not math.isfinite(value):
        return "N/A"

    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def create_df(
    raw_deputies_file: Path,
    raw_expenses_file: Path
) -> pd.DataFrame:

    df_deputies = pd.read_json(raw_deputies_file)
    expenses = read_json(raw_expenses_file)

    df_expenses = pd.DataFrame(
        [
            {"id": int(id), **expense}
            for id, expenses_list in expenses.items()
            for expense in expenses_list
        ]
    )
    
    df = df_deputies.merge(df_expenses, on="id", how="left")

    return df

def table_of_counts_and_percentages(
    data: pd.DataFrame,
    column_to_count: str,
    axis_new_name: str | None = None
) -> pd.DataFrame:

    counts = (
        data[column_to_count]
        .value_counts()
        .rename_axis(axis_new_name)
        .reset_index(name="Count")
    )

    counts["Percentage"] = (
        counts["Count"] / counts["Count"].sum() * 100
    ).round(2)

    counts["Count"] = counts["Count"].apply(
        lambda x: f"{x:,}".replace(",", ".")
    )

    counts["Percentage"] = counts["Percentage"].apply(
        lambda x: f"{x:.2f}%"
    )

    return counts

def filter_by_subject(
    data: pd.DataFrame,
    subject_name: str,
    subject_column: str = "nome"
) -> pd.DataFrame:

    return data.loc[data[subject_column] == subject_name].copy()

def monthly_expenses(
    data: pd.DataFrame,
    expense_column: str
) -> pd.DataFrame:

    df = data.copy()

    df[expense_column] = pd.to_numeric(
        df[expense_column],
        errors="coerce"
    )

    df["Positive"] = df[expense_column].clip(lower=0)
    df["Negative"] = df[expense_column].clip(upper=0)
    df["Absolute"] = df[expense_column].abs()

    monthly = (
        df.groupby(["ano", "mes"])[
            [expense_column, "Positive", "Negative", "Absolute"]
        ]
        .sum()
        .reset_index()
        .sort_values(["ano", "mes"])
    )

    monthly = monthly.rename(
        columns={
            expense_column: "Balance",
            "Absolute": "Absolute Total"
        }
    )

    monthly["Period"] = pd.to_datetime(
        dict(
            year=monthly["ano"].astype(int),
            month=monthly["mes"].astype(int),
            day=1
        )
    )

    return monthly

def calculate_total_expenses(
    data: pd.DataFrame,
    expense_columns: list[str] = EXPENSES_COLUMNS,
    format_to_brl: bool = True
) -> dict[str, dict[str, float | int | str]]:

    results = {}

    for column in expense_columns:
        values = pd.to_numeric(data[column], errors="coerce")

        positive = values[values > 0].sum()
        negative = values[values < 0].sum()
        balance = values.sum()
        absolute = values.abs().sum()

        metrics = {
            "Positive": positive,
            "Negative": negative,
            "Balance": balance,
            "Absolute Total": absolute
        }

        if format_to_brl:
            metrics = {
                key: format_brl(value)
                for key, value in metrics.items()
            }

        results[column] = metrics

    return results