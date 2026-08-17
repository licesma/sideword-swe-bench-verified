---
style: plain
---

## <module> {doc}

=============================================
Generate polygons to fill under 3D line graph
=============================================

Demonstrate how to create polygons which fill the space under a line
graph. In this example polygons are semi-transparent, creating a sort
of 'jagged stained glass' effect.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## polygon_under_graph {doc}

    Construct the vertex list which defines the polygon filling the space under
    the (xlist, ylist) line graph.  Assumes the xs are in ascending order.
    

## verts {lead}
Make verts a list, verts[i] will be a list of (x,y) pairs defining polygon i

## xs {lead}
Set up the x sequence

## zs {lead}
The ith polygon will appear on the plane y = zs[i]
