
import matplotlib.pyplot as plt

import xarray as xr

ds = xr.tutorial.load_dataset("air_temperature")
air = ds.air - 273.15

f, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 4), sharey=True)

isel_lats = [10, 15, 20]

air.isel(time=0, lat=isel_lats).plot.line(ax=ax1, hue="lat")
ax1.set_ylabel("°C")

air.isel(lon=30, lat=isel_lats).plot.line(ax=ax2, x="time", add_legend=False)
ax2.set_ylabel("")

plt.tight_layout()
plt.show()
