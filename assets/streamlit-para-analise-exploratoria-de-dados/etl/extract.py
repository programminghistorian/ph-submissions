# Imports
import time
import requests
from typing import Any
from random import randint

# Functions
def format_api(raw_api: str) -> str:
    return raw_api.rstrip("/")

def get_deputies(
    api: str,
    ids_legis: list[str | int] | None = None
) -> list[dict[str, Any]] | str:
    """
    Retrieves deputies from one or more legislative terms, if specified.
    Otherwise, retrieves only those currently in office at the time the
    request is made.
    """

    api = format_api(raw_api=api)

    params: dict[str, Any] = {"itens": 100}
    
    if ids_legis is not None:
        params["idLegislatura"] = ids_legis
    
    pages = 0
    deputies = []
    url = f"{api}/deputados"
        
    while True:

        pages += 1

        params["pagina"] = pages
        
        try:

            res = requests.get(
                url,
                timeout=15,
                params=params,
                headers={"accept": "application/json"},                
            )

            res.raise_for_status()

        except requests.exceptions.HTTPError as error:
            return f"HTTP error while fetching the URL ({url}) — {error}"
        
        except requests.exceptions.InvalidURL as error:
            return f"The provided URL ({url}) is invalid — {error}"

        except requests.exceptions.ConnectionError as error:
            return f"Unable to establish a connection to the API ({url}) — {error}"

        except requests.exceptions.Timeout as error:
            return f"Request timed out ({url}) — {error}"

        except Exception as error:
            return f"""Unexpected error during data extraction — {error}"""

        try:
            data = res.json()

        except requests.exceptions.InvalidJSONError as error:
            return f"Invalid JSON — {error}"

        if "dados" not in data:
            return 'JSON response is missing the "dados" key.'

        if not isinstance(data.get("dados"), list):
            return 'JSON missing a valid list in the "dados" key!'
        
        if not data["dados"]:
            return 'The JSON response contains no data.'
        
        deputies.extend(data["dados"])

        if not any(link["rel"] == "next" for link in data["links"]):
            break

        time.sleep(randint(1,3))

    return deputies

def get_deputies_expenses(
    api: str,
    ids: list[str | int],
    years: list[str | int] | None = None,
    ids_legis: list[str | int] | None = None
) -> dict[str, list[dict[str, Any]]] | str:
    """
    Retrieves deputies' expenses for the specified years or legislative terms.
    """

    if not ids:
        return "Empty IDs!"

    if years is None and ids_legis is None:
        return "You must provide a year or a legislative term!"

    api = format_api(raw_api=api)
    
    ids = list(dict.fromkeys(map(str, ids)))

    params: dict[str, Any] = {"itens": 100}

    if years is not None:
        params["ano"] = years
    
    if ids_legis is not None:
        params["idLegislatura"] = ids_legis

    data = {}
    
    for id in ids:

        url = f"{api}/deputados/{id}/despesas"

        pages = 0
        total_expenses = []
        
        while True:

            pages += 1
            params["pagina"] = pages

            try:

                res = requests.get(
                    url,
                    timeout=15,
                    params=params,
                    headers={"accept": "application/json"},                
                )

                res.raise_for_status()

            except requests.exceptions.HTTPError as error:
                return f"HTTP error while fetching the URL ({url}) — {error}"
            
            except requests.exceptions.InvalidURL as error:
                return f"The provided URL ({url}) is invalid — {error}"

            except requests.exceptions.ConnectionError as error:
                return f"Unable to establish a connection to the API ({url}) — {error}"

            except requests.exceptions.Timeout as error:
                return f"Request timed out ({url}) — {error}"

            except Exception as error:
                return f"""Unexpected error during data extraction — {error}"""

            try:
                data_json = res.json()

            except requests.exceptions.InvalidJSONError as error:
                return f"Invalid JSON — {error}"

            if "dados" not in data_json:
                return 'JSON response is missing the "dados" key.'

            if not isinstance(data_json.get("dados"), list):
                return 'JSON missing a valid list in the "dados" key!'
            
            if not data_json["dados"]:
                return 'The JSON response contains no data.'

            total_expenses.extend(data_json["dados"])

            if not any(link["rel"] == "next" for link in data_json["links"]):
                break

            time.sleep(randint(1, 3))

        data.update({
            str(id): total_expenses
        })

        time.sleep(randint(1,2))

    return data