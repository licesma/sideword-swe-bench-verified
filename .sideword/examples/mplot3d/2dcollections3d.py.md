---
style: plain
---

## <module> {doc}

=======================
Plot 2D data on 3D plot
=======================

Demonstrates using ax.plot's zdir keyword to plot 2D data on
selective axes of a 3D plot.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## x {lead}
Plot a sin curve using the x and y axes.

## colors {lead}
Plot scatterplot data (20 2D points per colour) on the x and z axes.

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#call:ax.scatter {lead}
By using zdir='y', the y value of these points is fixed to the zs value 0
and the (x,y) points are plotted on the x and z axes.

## <module>#call:ax.legend {lead}
Make legend, set axes limits and labels

## <module>#call:ax.view_init {lead}
Customize the view angle so it's easier to see that the scatter points lie
on the plane y=0
