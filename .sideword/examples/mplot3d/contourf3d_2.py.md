---
style: plain
---

## <module> {doc}

======================================
Projecting filled contour onto a graph
======================================

Demonstrates displaying a 3D surface while also projecting filled contour
'profiles' onto the 'walls' of the graph.

See contour3d_demo2 for the unfilled version.


## <module>#call:ax.plot_surface {lead}
Plot the 3D surface

## <module>#call:ax.contourf~1 {lead}
Plot projections of the contours for each dimension.  By choosing offsets
that match the appropriate axes limits, the projected contours will sit on
the 'walls' of the graph
