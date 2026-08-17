---
style: plain
---

## <module> {doc}

===========================
Animate a 3D wireframe plot
===========================

A very simple "animation" of a 3D plot.  See also :doc:`rotate_axes3d_sgskip`.

(This example is skipped when building the documentation gallery because it
intentionally takes a long time to run.)


## xs {lead}
Make the X, Y meshgrid.

## <module>#call:ax.set_zlim {lead}
Set the z axis limits, so they aren't recalculated each frame.

## wframe {lead}
Begin plotting.

## <module>#for:phi in np.linspace(0, 180. / np.pi, 100)/if:wframe {lead}
If a line collection is already remove it before drawing.

## Z {lead}
Generate data.

## <module>#for:phi in np.linspace(0, 180. / np.pi, 100)/assign:wframe {lead}
Plot the new wireframe and pause briefly before continuing.
