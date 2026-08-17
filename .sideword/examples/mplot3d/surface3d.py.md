---
style: plain
---

## <module> {doc}

=====================
3D surface (colormap)
=====================

Demonstrates plotting a 3D surface colored with the coolwarm colormap.
The surface is made opaque by using ``antialiased=False``.

Also demonstrates using the `.LinearLocator` and custom formatting for the
z axis tick labels.


## X {lead}
Make data.

## surf {lead}
Plot the surface.

## <module>#call:ax.set_zlim {lead}
Customize the z axis.

## <module>#call:ax.zaxis.set_major_formatter {lead}
A StrMethodFormatter is used automatically

## <module>#call:fig.colorbar {lead}
Add a color bar which maps values to colors.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.pyplot.subplots`
   - `matplotlib.axis.Axis.set_major_formatter`
   - `matplotlib.axis.Axis.set_major_locator`
   - `matplotlib.ticker.LinearLocator`
   - `matplotlib.ticker.StrMethodFormatter`
