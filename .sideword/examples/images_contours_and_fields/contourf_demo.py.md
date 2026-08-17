---
style: plain
---

## <module> {doc}

=============
Contourf demo
=============

How to use the `.axes.Axes.contourf` method to create filled contour plots.


## <module>#assign:Z[-nr // 6:, -nc // 6:] {lead}
put NaNs in one corner:

## <module>#assign:Z[-nr // 6:, -nc // 6:] {post}
contourf will convert these to masked

## <module>#assign:Z[:nr // 6, :nc // 6] {lead}
mask another corner:

## interior {lead}
mask a circle in the middle:

## <module>#assign:fig1, ax2 {lead}
\############################################################################
Automatic contour levels
------------------------
We are using automatic selection of contour levels; this is usually not such
a good idea, because they don't occur on nice boundaries, but we do it here
for purposes of illustration.

## CS2 {lead}
Note that in the following, we explicitly pass in a subset of the contour
levels used for the filled contours.  Alternatively, we could pass in
additional levels to provide extra resolution, or leave out the *levels*
keyword argument to use all of the original levels.

## cbar {lead}
Make a colorbar for the ContourSet returned by the contourf call.

## <module>#call:cbar.add_lines {lead}
Add the contour line levels to the colorbar

## <module>#assign:fig2, ax2 {lead}
\############################################################################
Explicit contour levels
-----------------------
Now make a contour plot with the levels specified, and with the colormap
generated automatically from a list of colors.

## <module>#call:CS3.cmap.set_under {lead}
Our data range extends outside the range of levels; make
data below the lowest contour level yellow, and above the
highest level cyan:

## <module>#call:fig2.colorbar {lead}
Notice that the colorbar gets all the information it
needs from the ContourSet object, CS3.

## extends {lead}
\############################################################################
Extension settings
------------------
Illustrate all 4 possible "extend" settings:

## cmap#arg:under {post}
Note: contouring simply excludes masked or nan regions, so
instead of using the "bad" colormap value for them, it draws
nothing at all in them.  Therefore, the following would have
no effect:
cmap.set_bad("red")

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.contour` / `matplotlib.pyplot.contour`
   - `matplotlib.axes.Axes.contourf` / `matplotlib.pyplot.contourf`
   - `matplotlib.axes.Axes.clabel` / `matplotlib.pyplot.clabel`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.colors.Colormap`
   - `matplotlib.colors.Colormap.set_bad`
   - `matplotlib.colors.Colormap.set_under`
   - `matplotlib.colors.Colormap.set_over`
