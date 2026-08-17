---
style: plain
---

## <module> {doc}

========================================
Projecting contour profiles onto a graph
========================================

Demonstrates displaying a 3D surface while also projecting contour 'profiles'
onto the 'walls' of the graph.

See contourf3d_demo2 for the filled version.


## <module>#call:ax.plot_surface {lead}
Plot the 3D surface

## <module>#call:ax.contour~1 {lead}
Plot projections of the contours for each dimension.  By choosing offsets
that match the appropriate axes limits, the projected contours will sit on
the 'walls' of the graph.
