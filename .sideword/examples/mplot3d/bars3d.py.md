---
style: plain
---

## <module> {doc}

========================================
Create 2D bar graphs in different planes
========================================

Demonstrates making a 3D plot which has 2D bar graphs projected onto
planes y=0, y=1, etc.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## xs {lead}
Generate the random data for the y=k 'layer'.

## cs {lead}
You can provide either a single color or an array with the same length as
xs and ys. To demonstrate this, we color the first bar of each set cyan.

## <module>#for:c, k in zip(colors, yticks)/call:ax.bar {lead}
Plot the bar graph given by xs and ys on the plane y=k with 80% opacity.

## <module>#call:ax.set_yticks {lead}
On the y axis let's only label the discrete values that we have data for.
