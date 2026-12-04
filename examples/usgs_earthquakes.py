"""Read recent earthquakes from a USGS GeoJSON summary feed."""

import json
from datetime import datetime, timezone

from http_json import get_json, source_metadata

FEED = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.geojson"


def main():
    feed = get_json(FEED)
    source = source_metadata(FEED)
    events = []
    for feature in feed["features"][:5]:
        event = feature["properties"]
        longitude, latitude, depth = feature["geometry"]["coordinates"]
        events.append({
            "id": feature["id"],
            "time_utc": datetime.fromtimestamp(event["time"] / 1000, timezone.utc).isoformat(),
            "magnitude": event["mag"],
            "place": event["place"],
            "longitude": longitude,
            "latitude": latitude,
            "depth_km": depth,
            "event_url": event["url"],
        })
    print(json.dumps({**source, "events": events}, indent=2))


if __name__ == "__main__":
    main()
