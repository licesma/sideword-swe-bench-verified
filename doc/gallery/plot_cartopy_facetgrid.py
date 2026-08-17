

import cartopy.crs as ccrs
import matplotlib.pyplot as plt

import xarray as xr

ds = xr.tutorial.load_dataset("air_temperature")
air = ds.air.isel(time=[0, 724]) - 273.15

map_proj = ccrs.LambertConformal(central_longitude=-95, central_latitude=45)

p = air.plot(
    transform=ccrs.PlateCarree(),
    col="time",
    col_wrap=1,
    aspect=ds.dims["lon"] / ds.dims["lat"],
    subplot_kws={"projection": map_proj},
)

for ax in p.axes.flat:
    ax.coastlines()
    ax.set_extent([-160, -30, 5, 75])
    ax.set_aspect("equal")

plt.show()
