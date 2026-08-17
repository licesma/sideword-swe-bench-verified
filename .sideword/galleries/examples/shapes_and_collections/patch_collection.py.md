---
style: plain
---

## <module> {doc}

============================
Circles, Wedges and Polygons
============================

This example demonstrates how to use `.collections.PatchCollection`.

See also :doc:`/gallery/shapes_and_collections/artist_reference`, which instead
adds each artist separately to its own axes.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## resolution {trail}
the number of vertices

## <module>#assign:patches~2 {lead}
Some limiting conditions on Wedge

## <module>#assign:patches~2/item:Wedge((.3, .7), .1, 0, 360)/arg:(.3, .7)/item:.3 {trail}
Full circle

## <module>#assign:patches~2/item:Wedge((.7, .8), .2, 0, 360, width=0.05)/arg:(.7, .8)/item:.7 {trail}
Full ring

## <module>#assign:patches~2/item:Wedge((.8, .3), .2, 0, 45)/arg:(.8, .3)/item:.8 {trail}
Full sector

## <module>#assign:patches~2/item:Wedge((.8, .3), .2, 45, 90, width=0.10)/arg:(.8, .3)/item:.8 {trail}
Ring sector

## <module> {post}

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.patches`
   - `matplotlib.patches.Circle`
   - `matplotlib.patches.Wedge`
   - `matplotlib.patches.Polygon`
   - `matplotlib.collections.PatchCollection`
   - `matplotlib.collections.Collection.set_array`
   - `matplotlib.axes.Axes.add_collection`
   - `matplotlib.figure.Figure.colorbar`
