---
style: plain
---

## <module> {doc}

============
Asinh Demo
============

Illustration of the `asinh <.scale.AsinhScale>` axis scaling,
which uses the transformation

.. math::

    a \\rightarrow a_0 \\sinh^{-1} (a / a_0)

For coordinate values close to zero (i.e. much smaller than
the "linear width" :math:`a_0`), this leaves values essentially unchanged:

.. math::

    a \\rightarrow a + \\mathcal{O}(a^3)

but for larger values (i.e. :math:`|a| \\gg a_0`, this is asymptotically

.. math::

    a \\rightarrow a_0 \\, \\mathrm{sgn}(a) \\ln |a| + \\mathcal{O}(1)

As with the `symlog <.scale.SymmetricalLogScale>` scaling,
this allows one to plot quantities
that cover a very wide dynamic range that includes both positive
and negative values. However, ``symlog`` involves a transformation
that has discontinuities in its gradient because it is built
from *separate* linear and logarithmic transformations.
The ``asinh`` scaling uses a transformation that is smooth
for all (finite) values, which is both mathematically cleaner
and reduces visual artifacts associated with an abrupt
transition between linear and logarithmic regions of the plot.

.. note::
   `.scale.AsinhScale` is experimental, and the API may change.

See `~.scale.AsinhScale`, `~.scale.SymmetricalLogScale`.


## x {lead}
Prepare sample values for variations on y=x graph:

## fig1 {lead}
\##############################################################################
Compare "symlog" and "asinh" behaviour on sample y=x graph,
where there is a discontinuous gradient in "symlog" near y=2:

## fig2 {lead}
\##############################################################################
Compare "asinh" graphs with different scale parameter "linear_width":

## fig3 {lead}
\##############################################################################
Compare "symlog" and "asinh" scalings
on 2D Cauchy-distributed random numbers,
where one may be able to see more subtle artifacts near y=2
due to the gradient-discontinuity in "symlog":

## <module> {post}
\##############################################################################

.. admonition:: References

   - `matplotlib.scale.AsinhScale`
   - `matplotlib.ticker.AsinhLocator`
   - `matplotlib.scale.SymmetricalLogScale`
