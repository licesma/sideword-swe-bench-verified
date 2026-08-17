---
style: plain
---

## <module> {doc}

==============
Demo Axes Grid
==============

Grid of 2x2 images with a single colorbar or with one colorbar per axes.


## Z {lead}
(15, 15) array

## grid {lead}
A grid of 2x2 images with 0.05 inch pad between images and only the
lower-left axes is labeled.

## grid#arg:fig {trail}
similar to fig.add_subplot(141).

## <module>#call:grid.axes_llc.set_xticks~1 {lead}
This only affects axes in first column and second row as share_all=False.

## <module>#assign:grid~2 {lead}
A grid of 2x2 images with a single colorbar

## <module>#assign:grid~2/arg:fig {trail}
similar to fig.add_subplot(142).

## <module>#call:grid.axes_llc.set_xticks~2 {lead}
This affects all axes as share_all = True.

## <module>#assign:grid~3 {lead}
A grid of 2x2 images. Each image has its own colorbar.

## <module>#assign:grid~3/arg:fig {trail}
similar to fig.add_subplot(143).

## <module>#call:grid.axes_llc.set_xticks~3 {lead}
This affects all axes because we set share_all = True.

## <module>#assign:grid~4 {lead}
A grid of 2x2 images. Each image has its own colorbar.

## <module>#assign:grid~4/arg:fig {trail}
similar to fig.add_subplot(144).

## limits {lead}
Use a different colorbar range every time

## <module>#call:grid.axes_llc.set_xticks~4 {lead}
This affects all axes because we set share_all = True.
