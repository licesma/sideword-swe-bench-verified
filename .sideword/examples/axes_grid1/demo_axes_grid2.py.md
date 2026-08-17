---
style: plain
---

## <module> {doc}

===============
Demo Axes Grid2
===============

Grid of images with shared xaxis and yaxis.


## get_demo_image#return {lead}
z is a numpy array of 15x15

## <module>#assign:Z, extent {lead}
Prepare images

## grid {lead}
*** Demo 1: colorbar at each axes ***

## grid#arg:fig {trail}
similar to subplot(211)

## <module>#for:ax, z in zip(grid, ZS)~2/call:ax.cax.toggle_label/arg:True {post}
axis = ax.cax.axis[ax.cax.orientation]
axis.label.set_text("counts s$^{-1}$")
axis.label.set_size(10)
axis.major_ticklabels.set_size(6)

## <module>#call:grid[1].cax.set_xticks {lead}
Changing the colorbar ticks

## grid2 {lead}
*** Demo 2: shared colorbar ***

## <module>#call:ax.cax.colorbar {lead}
With cbar_mode="single", cax attribute of all axes are identical.
