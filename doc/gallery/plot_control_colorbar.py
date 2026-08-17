import matplotlib.pyplot as plt

import xarray as xr

air_temp = xr.tutorial.load_dataset("air_temperature")
air2d = air_temp.air.isel(time=500)

f, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(14, 4))

levels = [245, 250, 255, 260, 265, 270, 275, 280, 285, 290, 310, 340]

air2d.plot(ax=ax1, levels=levels)
air2d.plot(ax=ax2, levels=levels, cbar_kwargs={"ticks": levels})
air2d.plot(
    ax=ax3, levels=levels, cbar_kwargs={"ticks": levels, "spacing": "proportional"}
)

plt.tight_layout()
plt.show()
