# Cal-FF map viewer

An unofficial, static map and table viewer for the 2,121 animal-feeding facilities in Stanford RegLab's
[Cal-FF dataset](https://huggingface.co/datasets/reglab/cal-ff) (CC0).

- Filter by animal type, county, ID/ZIP/tract search, footprint, construction year, destruction status,
  permit match and annotations; sort the table; export the filtered rows as CSV.
- Click a point or a table row for that facility's fields.
- Points use the dataset's own latitude/longitude; building polygons are not drawn.
- Permit facility/agency names and parcel numbers are deliberately left out.

`data/facilities.points.json` is generated from the dataset's `facilities.geojson` by `build_points.py`:

    python3 -I build_points.py facilities.geojson data/facilities.points.json

Map: MapLibre GL with the OpenFreeMap basemap (falls back to Carto raster tiles).
Data: RegLab Cal-FF (CC0). This viewer is not affiliated with or endorsed by RegLab.
