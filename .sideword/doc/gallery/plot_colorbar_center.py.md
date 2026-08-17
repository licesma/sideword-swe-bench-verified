---
style: plain
---

## <module> {doc}

==================
Centered colormaps
==================

xarray's automatic colormaps choice



## ds {lead}
Load the data

## <module>#call:air.plot~1 {lead}
The first plot (in kelvins) chooses "viridis" and uses the data's min/max

## airc {lead}
The second plot (in celsius) now chooses "BuRd" and centers min/max around 0

## <module>#call:air.plot~2 {lead}
The center doesn't have to be 0

## <module>#call:airc.plot~2 {lead}
Or it can be ignored

## <module>#call:plt.tight_layout {lead}
Make it nice
