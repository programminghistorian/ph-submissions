# Imports
from pathlib import Path

# API
BASE_API = "https://dadosabertos.camara.leg.br/api/v2"
API_DOC = "https://dadosabertos.camara.leg.br/howtouse/2023-12-26-dados-ceap.html"

# DIRS
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
DATA_EXAMPLE_DIR = DATA_DIR / "example"
DATA_OUTPUT_DIR = DATA_DIR / "output"
DATA_RAW_DIR = DATA_DIR / "raw"

# FILES
DEPUTIES_EXAMPLE_FILE_JSON = DATA_EXAMPLE_DIR / "example_deputies.json"
DEPUTIES_EXAMPLE_EXPENSES_FILE_JSON = DATA_EXAMPLE_DIR / "example_deputies_expenses.json"
DATA_EXAMPLE_OUTPUT_FILE = DATA_EXAMPLE_DIR / "example.csv"

DATA_OUTPUT_FILE = DATA_OUTPUT_DIR / "data.csv"

DEPUTIES_RAW_FILE_JSON = DATA_RAW_DIR / "raw_deputies.json"
DEPUTIES_RAW_EXPENSES_FILE_JSON = DATA_RAW_DIR / "raw_deputies_expenses.json"

# ENCODING
DEFAULT_ENCODING = "utf-8"

# COLUMNS OF INTEREST
EXPENSES_COLUMNS = {
    "valorDocumento": "Face value of the document substantiating the expense. Some types of expenses may have entries with negative values; for instance, in the case of airline tickets, this occurs when compensation tickets are issued due to the non-use of a previously purchased ticket.",

    "valorGlosa": "Amount withheld—that is, not covered by the CEAP—for any reason (legal impediment, insufficient documentation, etc.).",
    
    "valorLiquido": "The expense amount actually debited from the Parliamentary Allowance, calculated as the document value (*vlrDocumento*) minus the disallowed amount (*vlrGlosa*). For telephone expenses, this value may be recorded as 0, indicating that the expense was covered by the contract's allowance (included minutes/data)."
}

TARGETED_COLUMNS = [
    "nome",
    "uri",
    "urlFoto",
    
    "siglaUf",
    "siglaPartido",

    "ano",
    "mes",

    "tipoDespesa",
    "nomeFornecedor"
]

TARGETED_COLUMNS.extend(list(EXPENSES_COLUMNS.keys()))