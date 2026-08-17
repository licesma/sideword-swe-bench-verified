---
style: plain
---

## <module> {doc}

==========
Axes Grid2
==========

Grid of images with shared xaxis and yaxis.


## Z {lead}
Prepare images

## grid {lead}
*** Demo 1: colorbar at each axes ***

## grid#arg:fig {trail}
similar to subplot(211)

## <module>#for:i, (ax, z) in enumerate(zip(grid, ZS))/if:i in [1, 2] {lead}
Changing the colorbar ticks

## grid2 {lead}
*** Demo 2: shared colorbar ***

## <module>#call:ax.cax.colorbar {lead}
With cbar_mode="single", cax attribute of all axes are identical.
