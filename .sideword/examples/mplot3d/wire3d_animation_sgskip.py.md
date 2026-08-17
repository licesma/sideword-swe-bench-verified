---
style: plain
---

## <module> {doc}

==========================
Rotating 3D wireframe plot
==========================

A very simple 'animation' of a 3D plot.  See also rotate_axes3d_demo.

(This example is skipped when building the documentation gallery because it
intentionally takes a long time to run)


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## generate {doc}

    Generates Z data for the points in the X, Y meshgrid and parameter phi.
    

## xs {lead}
Make the X, Y meshgrid.

## <module>#call:ax.set_zlim {lead}
Set the z axis limits so they aren't recalculated each frame.

## wframe {lead}
Begin plotting.

## <module>#for:phi in np.linspace(0, 180. / np.pi, 100)/if:wframe {lead}
If a line collection is already remove it before drawing.

## Z {lead}
Plot the new wireframe and pause briefly before continuing.
