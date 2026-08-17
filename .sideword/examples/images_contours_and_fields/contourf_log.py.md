---
style: plain
---

## <module> {doc}

============================
Contourf and log color scale
============================

Demonstrate use of a log color scale in contourf


## Z1 {lead}
A low hump with a spike coming out.
Needs to have z/colour axis on a log scale, so we see both hump and spike.
A linear scale only shows the spike.

## <module>#assign:z[:5, :5] {lead}
Put in some negative values (lower left corner) to cause trouble with logs:

## <module>#assign:z~2 {lead}
The following is not strictly essential, but it will eliminate
a warning.  Comment it out to see the warning.

## <module>#assign:fig, ax {lead}
Automatic selection of levels works; setting the
log locator tells contourf to use a log scale:

## cbar {lead}
Alternatively, you can manually set the levels
and the norm:
lev_exp = np.arange(np.floor(np.log10(z.min())-1),
                   np.ceil(np.log10(z.max())+1))
levs = np.power(10, lev_exp)
cs = ax.contourf(X, Y, z, levs, norm=colors.LogNorm())

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.contourf` / `matplotlib.pyplot.contourf`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
   - `matplotlib.ticker.LogLocator`
