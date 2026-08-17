---
style: plain
---

## <module> {doc}

Different cubehelix palettes
============================

_thumb: .4, .65


## <module>#assign:f, axes {lead}
Set up the matplotlib figure

## <module>#for:ax, s in zip(axes.flat, np.linspace(0, 3, 10)) {lead}
Rotate the starting point around the cubehelix hue circle

## cmap {lead}
Create a cubehelix colormap to use with kdeplot

## <module>#for:ax, s in zip(axes.flat, np.linspace(0, 3, 10))/assign:x, y {lead}
Generate and plot a random bivariate dataset
