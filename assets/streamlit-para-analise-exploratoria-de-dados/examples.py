# Imports
from config import *
from etl.transform import create_df
from etl.load import read_json, save_json, save_csv
from etl.extract import get_deputies, get_deputies_expenses

# Creating dirs
DATA_DIR.mkdir(parents=True, exist_ok=True)
DATA_EXAMPLE_DIR.mkdir(parents=True, exist_ok=True)

# Extracting the data (56th Legislature / 2019-2023)
ids_legis = [56]
years = [2023]

# Complete ETL
if not DEPUTIES_EXAMPLE_FILE_JSON.exists():

    deputies = get_deputies(
        api=BASE_API,
        ids_legis=ids_legis
    )

    if not isinstance(deputies, str):

        res = save_json(
            data=deputies,
            file=DEPUTIES_EXAMPLE_FILE_JSON
        )

        if isinstance(res, str):
            print(res)

    else:

        print(
            f"""
            Regarding the deputies:
            
            {deputies}
            """
        )

if not DEPUTIES_EXAMPLE_EXPENSES_FILE_JSON.exists():

    if DEPUTIES_EXAMPLE_FILE_JSON.exists():
    
        deputies = read_json(file=DEPUTIES_EXAMPLE_FILE_JSON)
        
        ids = [deputy.get("id") for deputy in deputies]

        deputies_expenses = get_deputies_expenses(
            api=BASE_API,
            ids=ids,
            years=years
        )

        if not isinstance(deputies_expenses, str):
                
            res = save_json(
                data=deputies_expenses,
                file=DEPUTIES_EXAMPLE_EXPENSES_FILE_JSON
            )

            if isinstance(res, str):
                print(res)

        else:

            print(
                f"""
                Regarding the expenses of the deputies:
                
                {deputies_expenses}
                """
            )

if (
    DEPUTIES_EXAMPLE_FILE_JSON.exists()
    and
    DEPUTIES_EXAMPLE_EXPENSES_FILE_JSON.exists()
):

    df = create_df(
        raw_deputies_file=DEPUTIES_EXAMPLE_FILE_JSON,
        raw_expenses_file=DEPUTIES_EXAMPLE_EXPENSES_FILE_JSON
    )

    save_csv(
        data=df,
        file=DATA_EXAMPLE_OUTPUT_FILE
    )