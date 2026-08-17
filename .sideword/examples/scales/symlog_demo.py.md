---
style: plain
---

## <module> {doc}

===========
Symlog Demo
===========

Example use of symlog (symmetric log) axis scaling.


## <module>#call:ax0.xaxis.grid/arg:which {trail}
minor grid on too

## <module>#call:plt.show {post}
\##############################################################################
It should be noted that the coordinate transform used by ``symlog``
has a discontinuous gradient at the transition between its linear
and logarithmic regions. The ``asinh`` axis scale is an alternative
technique that may avoid visual artifacts caused by these discontinuities.

## <module> {post}
\##############################################################################

.. admonition:: References

   - `matplotlib.scale.SymmetricalLogScale`
   - `matplotlib.ticker.SymmetricalLogLocator`
   - `matplotlib.scale.AsinhScale`
