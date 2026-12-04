"""Shared HTTP settings for the examples."""

import json
from urllib.request import Request, urlopen

USER_AGENT = "osint-api-examples/0.1 (https://github.com/Permyak/osint-api-examples)"


def get_json(url):
    request = Request(
        url, headers={"Accept": "application/json", "User-Agent": USER_AGENT}
    )
    try:
        with urlopen(request, timeout=15) as response:
            return json.load(response)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Could not read {url}: {error}") from None
