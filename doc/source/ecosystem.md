# Using tile providers with other libraries

The examples below use the same OpenStreetMap basemap. Run this setup
first, then choose the example for the library you use.

```python
import xyzservices.providers as xyz

provider = xyz.OpenStreetMap.Mapnik
```

## contextily

Pass the provider as `source` to add tiles to a Matplotlib `Axes`. The
limits below are in Web Mercator meters and cover central London.

```python
import contextily as cx
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.set_xlim(-20000, 0)
ax.set_ylim(6700000, 6720000)
cx.add_basemap(ax, source=provider, zoom=10)
plt.show()
```

## GeoPandas

Pass the provider as `tiles` to `explore()` to put a GeoDataFrame on an
interactive map.

```python
import geopandas as gpd

london = gpd.GeoDataFrame(
    geometry=gpd.points_from_xy([-0.1], [51.5]), crs="EPSG:4326"
)
london.explore(tiles=provider, zoom_start=10)
```

## Folium

Pass the provider as `tiles` when creating a map. Save the result to share
an interactive HTML map.

```python
import folium

m = folium.Map(location=(51.5, -0.1), zoom_start=10, tiles=provider)
m.save("london.html")
```

## ipyleaflet

In a Jupyter notebook, use `basemap` to set the background of the map widget.

```python
from ipyleaflet import Map

Map(center=(51.5, -0.1), zoom=10, basemap=provider)
```

## leafmap

Pass the provider as `basemap` with the ipyleaflet backend.

```python
from leafmap import Map

Map(center=(51.5, -0.1), zoom=10, basemap=provider)
```

## geemap

Pass the provider to `add_basemap()` on the ipyleaflet backend.
This example skips Earth Engine initialization because it only uses XYZ tiles.

```python
from geemap import Map

m = Map(center=(51.5, -0.1), zoom=10, ee_initialize=False, layers=())
m.add_basemap(provider)
m
```

## Bokeh

Use Mercator axes for a tile plot. The axis ranges below are in Web Mercator
meters and cover central London.

```python
from bokeh.plotting import figure, show

p = figure(x_axis_type="mercator", y_axis_type="mercator",
           x_range=(-20000, 0), y_range=(6700000, 6720000))
p.add_tile(provider)
show(p)
```

## HoloViews

With the Bokeh backend, pass the provider to `Tiles`.

```python
import holoviews as hv

hv.extension("bokeh")
hv.Tiles(provider)
```

## GeoViews

With the Bokeh backend, pass the provider to `WMTS`.

```python
import geoviews as gv

gv.extension("bokeh")
gv.WMTS(provider)
```

## HERE Map Widget for Jupyter

Pass the provider as `basemap`. Set the `LS_API_KEY` environment variable
to your HERE API key before running this example in a notebook.

```python
import os

from here_map_widget import Map

Map(api_key=os.environ["LS_API_KEY"], center=(51.5, -0.1), zoom=10, basemap=provider)
```

## Greppo

Pass the provider to `base_layer()`. Save the setup and this example in
`app.py`, then run `greppo serve app.py`. Greppo 0.0.33 requires a Python
version earlier than 3.14.

```python
from greppo import app

app.base_layer(provider=provider)
```

## Cartopy

Use `build_url()` to pass an XYZ URL template to `GoogleTiles` and add
the provider's attribution to the figure.

```python
import cartopy.crs as ccrs
import matplotlib.pyplot as plt
from cartopy.io.img_tiles import GoogleTiles

tiles = GoogleTiles(url=provider.build_url())
fig, ax = plt.subplots(subplot_kw={"projection": tiles.crs})
ax.set_extent((-0.2, 0, 51.45, 51.55), crs=ccrs.PlateCarree())
ax.add_image(tiles, 10)
fig.text(0.99, 0.01, provider.attribution, ha="right")
plt.show()
```

## Plotly

Use `build_url()` and the provider's attribution to configure a raster
layer below the traces on a MapLibre map.

```python
import plotly.graph_objects as go

fig = go.Figure(go.Scattermap(lat=[51.5], lon=[-0.1]))
fig.update_layout(
    map=dict(
        style="white-bg",
        center=dict(lat=51.5, lon=-0.1),
        zoom=10,
        layers=[
            dict(
                below="traces",
                sourcetype="raster",
                source=[provider.build_url()],
                sourceattribution=provider.html_attribution,
            )
        ],
    )
)
fig.show()
```
