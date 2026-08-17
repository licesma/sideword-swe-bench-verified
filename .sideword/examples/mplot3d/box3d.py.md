---
style: plain
---

## <module> {doc}

===================
3D box surface plot
===================

Given data on a gridded volume ``X``, ``Y``, ``Z``, this example plots the
data values on the volume surfaces.

The strategy is to select the data from each surface and plot
contours separately using `.axes3d.Axes3D.contourf` with appropriate
parameters *zdir* and *offset*.


## <module>#assign:Nx, Ny, Nz {lead}
Define dimensions

## data {lead}
Create fake data

## fig {lead}
Create a figure with 3D ax

## _ {lead}
Plot contour surfaces

## C {post}
--

## <module>#assign:xmin, xmax {lead}
Set limits of the plot from coord limits

## edges_kw {lead}
Plot edges

## <module>#call:ax.set~2 {lead}
Set labels and zticks

## <module>#call:ax.view_init {lead}
Set distance and angle view

## <module>#call:fig.colorbar {lead}
Colorbar

## <module>#call:plt.show {lead}
Show Figure
