# Tallinn stop codes

Interactive map of Tallinn public transport stops (bus, trolleybus, tram) with the code each stop uses on the live info boards:

`https://ee-tallinn-sign-parser.thoreb.com/InfoBoard/?stopId=<code>`

Map: https://mattias-j-t.github.io/transport/ (append `#1322` to open a specific stop)

## Data

- Stops: [transport.tallinn.ee/data/stops.txt](https://transport.tallinn.ee/data/stops.txt). The info board `stopId` is the `SiriID` column.
- Lines per stop: [transport.tallinn.ee/data/routes.txt](https://transport.tallinn.ee/data/routes.txt)
- Map tiles: Esri World Street Map, map library: Leaflet

By default the map shows stops in Tallinn and stops served by Tallinn city lines. The checkbox adds the rest of Harju county.

## Build

```
curl -O https://transport.tallinn.ee/data/stops.txt -O https://transport.tallinn.ee/data/routes.txt
python3 build.py
```

`build.py` reads both files and writes `index.html` from `template.html`. A GitHub Actions workflow does this weekly and commits the result if the data changed.
