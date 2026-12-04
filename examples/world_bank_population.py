"""Read historical population estimates for Brazil from the World Bank."""

import json
from urllib.parse import urlencode

from http_json import get_json, source_metadata

INDICATOR = "https://api.worldbank.org/v2/country/BRA/indicator/SP.POP.TOTL"


def main():
    query = urlencode({"format": "json", "date": "2019:2023", "per_page": 5})
    url = f"{INDICATOR}?{query}"
    response = get_json(url)
    source = source_metadata(url)
    if len(response) != 2 or not isinstance(response[1], list):
        raise SystemExit("The World Bank did not return a list of observations.")

    observations = [
        {"year": int(row["date"]), "population": row["value"]}
        for row in reversed(response[1])
    ]
    print(json.dumps({**source, "observations": observations}, indent=2))


if __name__ == "__main__":
    main()
