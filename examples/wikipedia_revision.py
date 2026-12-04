"""Find the latest revision and a permanent reference for a Wikipedia article."""

import argparse
import json
from urllib.parse import quote

from http_json import get_json, source_metadata

WIKI = "https://en.wikipedia.org"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title", help="English Wikipedia article title")
    args = parser.parse_args()
    title = args.title.strip()
    if not title:
        parser.error("title must contain at least one non-space character")

    url = f"{WIKI}/w/rest.php/v1/page/{quote(title.replace(' ', '_'), safe='')}/bare"
    page = get_json(url)
    source = source_metadata(url)
    revision = page["latest"]
    print(json.dumps({
        **source,
        "title": page["title"],
        "revision_id": revision["id"],
        "revision_time_utc": revision["timestamp"],
        "permalink": f"{WIKI}/wiki/Special:PermanentLink/{revision['id']}",
    }, indent=2))


if __name__ == "__main__":
    main()
