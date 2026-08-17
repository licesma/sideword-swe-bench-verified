---
style: plain
---

## <module> {doc}

================
Simple ImageGrid
================

Align multiple images using `~mpl_toolkits.axes_grid1.axes_grid.ImageGrid`.


## grid#arg:fig {trail}
similar to subplot(111)

## grid#arg:nrows_ncols/item:2~1 {trail}
creates 2x2 grid of axes

## grid#arg:axes_pad {trail}
pad between axes in inch.

## <module>#for:ax, im in zip(grid, [im1, im2, im3, im4])/call:ax.imshow {lead}
Iterating over the grid returns the Axes.
