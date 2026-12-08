# Imports
import json
import pandas as pd
from pathlib import Path
from config import DEFAULT_ENCODING

# Functions
def save_json(
    data: dict | list,
    file: Path,
    file_encoding: str = DEFAULT_ENCODING
) -> bool | str:

    if not isinstance(file, Path):
        return "The Python object is not an instance of Path."
    
    try:

        with open(file, 'w', encoding=file_encoding) as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        return True
    
    except (OSError, TypeError, ValueError) as error:
        return f"Error saving JSON file {file} — {error}"

def read_json(
    file: Path,
    file_encoding: str = DEFAULT_ENCODING
) -> dict | list | str:

    if not isinstance(file, Path):
        return "The Python object is not an instance of Path."
    
    try:

        with open(file, 'r', encoding=file_encoding) as f:
            res = json.load(f)

        return res
    
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as error:
        return f"Error reading JSON file {file} — {error}"

def save_csv(
    data: pd.DataFrame,
    file: Path,
    file_encoding: str = DEFAULT_ENCODING
) -> bool | str:

    try:
        data.to_csv(file, index=False, encoding=file_encoding)
        return True

    except (OSError, UnicodeEncodeError, ValueError) as error:
        return f"Error saving the CSV file {file} — {error}"