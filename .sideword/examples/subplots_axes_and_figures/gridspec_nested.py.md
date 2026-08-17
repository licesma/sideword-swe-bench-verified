---
style: plain
---

## <module> {doc}

================
Nested Gridspecs
================

GridSpecs can be nested, so that a subplot from a parent GridSpec can
set the position for a nested grid of subplots.

Note that the same functionality can be achieved more directly with
`~.FigureBase.subfigures`; see
:doc:`/gallery/subplots_axes_and_figures/subfigures`.



## fig {lead}
gridspec inside gridspec

## gs01 {lead}
the following syntax does the same as the GridSpecFromSubplotSpec call above:
