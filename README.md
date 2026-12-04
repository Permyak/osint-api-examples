# OSINT API Examples

Small Python examples for open-source intelligence (OSINT) and public-data research. Each example asks one question, makes one read-only HTTPS request, and prints JSON with a reference back to the source.

## Run the examples

Use Python 3.10 or later. No packages, API keys, or accounts are required.

| Research question | Command | API documentation |
| --- | --- | --- |
| What earthquakes of magnitude 2.5 or greater did USGS report worldwide in the past day? | `python3 examples/usgs_earthquakes.py` | [USGS GeoJSON feeds](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) |
| What was Brazil's population from 2019 to 2023 according to the World Bank? | `python3 examples/world_bank_population.py` | [World Bank Indicators API](https://datahelpdesk.worldbank.org/knowledgebase/articles/898581-api-basic-call-structures) |
| Which revision of Wikipedia's Apollo 11 article is current? | `python3 examples/wikipedia_revision.py "Apollo 11"` | [MediaWiki REST API](https://www.mediawiki.org/wiki/API:REST_API/Reference#Get_page) |

The earthquake sample prints up to five records from a live feed. The article sample includes a permanent link to the reported revision. The population sample preserves missing values as JSON `null`. The output includes the request URL and UTC retrieval timestamp so you can keep both with your findings.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) to add an example or correct an existing one. The example code is under the [MIT License](LICENSE). Data remains subject to each provider's terms.
