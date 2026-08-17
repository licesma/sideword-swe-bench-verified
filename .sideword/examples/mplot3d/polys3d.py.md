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


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## polygon_under_graph {doc}

    Construct the vertex list which defines the polygon filling the space under
    the (x, y) line graph. This assumes x is in ascending order.
    

## gamma {lead}
verts[i] is a list of (x, y) pairs defining polygon i.
