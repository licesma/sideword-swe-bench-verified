---
style: plain
---

## <module> {doc}

==============
3D scatterplot
==============

Demonstration of a basic scatterplot in 3D.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## randrange {doc}

    Helper function to make an array of random numbers having shape (n, )
    with each number distributed Uniform(vmin, vmax).
    

## <module>#for:m, zlow, zhigh in [('o', -50, -25), ('^', -30, -5)] {lead}
For each set of style and range settings, plot n random points in the box
defined by x in [23, 32], y in [0, 100], z in [zlow, zhigh].
