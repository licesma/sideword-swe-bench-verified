
import cartopy.crs as ccrs
import matplotlib.pyplot as plt

import xarray as xr

url = "https://github.com/rasterio/rasterio/raw/master/tests/data/RGB.byte.tif"
da = xr.open_rasterio(url)

crs = ccrs.UTM("18N")

ax = plt.subplot(projection=crs)
da.plot.imshow(ax=ax, rgb="band", transform=crs)
ax.coastlines("10m", color="r")
plt.show()
