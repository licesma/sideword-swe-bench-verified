---
style: plain
---

## <module> {doc}

=================================
Scatter plots with custom symbols
=================================

.. redirect-from:: /gallery/lines_bars_and_markers/scatter_symbol
.. redirect-from:: /gallery/lines_bars_and_markers/scatter_piecharts


## <module>#import:matplotlib.pyplot {lead}
\#############################################################################
Using TeX symbols
-----------------
An easy way to customize scatter symbols is passing a TeX symbol name
enclosed in $-signs as a marker. Below we use ``marker=r'$\clubsuit$'``.

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#assign:rx, ry {lead~1}
\#############################################################################
Using a custom path
-------------------
Alternatively, one can also pass a custom path of N vertices as a Nx2 array
of x, y values as *marker*.

## <module>#assign:rx, ry {lead~2}
unit area ellipse
