"""Shared HTTP settings for the examples."""

import json
from datetime import datetime, timezone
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


def source_metadata(url):
    """Identify a response and record when it was retrieved."""
    return {"source_url": url, "retrieved_at_utc": datetime.now(timezone.utc).isoformat()}
