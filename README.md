# Tallinn stop codes

Interactive map of Tallinn public transport stops (bus, trolleybus, tram) with the code each stop uses on the live info boards:

`https://ee-tallinn-sign-parser.thoreb.com/InfoBoard/?stopId=<code>`

Map: https://mattias-j-t.github.io/transport/ (append `#1322` to open a specific stop)

## Data

- Stops: [transport.tallinn.ee/data/stops.txt](https://transport.tallinn.ee/data/stops.txt). The info board `stopId` is the `SiriID` column.
- Lines per stop: [transport.tallinn.ee/data/routes.txt](https://transport.tallinn.ee/data/routes.txt)
- Map tiles: Esri World Street Map, map library: Leaflet

By default the map shows stops in Tallinn and stops served by Tallinn city lines. The checkbox adds the rest of Harju county.

## Which boards show data

Only stops with a physical info board get departures from the board server; for other codes the page stays blank (the server sends only heartbeats). `boards.json` lists the codes that returned data in a scan on 2026-12-14, made with `scan_boards.py`. On the map those stops are drawn larger, and a checkbox hides the rest.

## Build

```
curl -O https://transport.tallinn.ee/data/stops.txt -O https://transport.tallinn.ee/data/routes.txt
python3 build.py
```

`build.py` reads both files and writes `index.html` from `template.html`. A GitHub Actions workflow downloads the stop data and rebuilds weekly and commits the result if the data changed.
