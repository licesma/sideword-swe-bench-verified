---
style: plain
---

## <module> {doc}

================
Marker reference
================

Matplotlib supports multiple categories of markers which are selected using
the ``marker`` parameter of plot commands:

- `Unfilled markers`_
- `Filled markers`_
- `Markers created from TeX symbols`_
- `Markers created from Paths`_

For a list of all markers see also the `matplotlib.markers` documentation.

For example usages see
:doc:`/gallery/lines_bars_and_markers/scatter_star_poly`.

.. redirect-from:: /gallery/shapes_and_collections/marker_path


## <module>#assign:fig, axs~1 {lead}
\##############################################################################
Unfilled markers
================
Unfilled markers are single-colored.

## unfilled_markers {lead}
Filter out filled markers and marker settings that do nothing.

## <module>#assign:fig, axs~2 {lead}
\##############################################################################
Filled markers
==============

## <module>#assign:fig, ax~1 {lead}
\##############################################################################
.. _marker_fill_styles:

Marker fill styles
------------------
The edge color and fill color of filled markers can be specified separately.
Additionally, the ``fillstyle`` can be configured to be unfilled, fully
filled, or half-filled in various directions. The half-filled styles use
``markerfacecoloralt`` as secondary fill color.

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
Markers created from TeX symbols
================================

Use :doc:`MathText </tutorials/text/mathtext>`, to use custom marker symbols,
like e.g. ``"$\u266B$"``. For an overview over the STIX font symbols refer
to the `STIX font table <http://www.stixfonts.org/allGlyphs.html>`_.
Also see the :doc:`/gallery/text_labels_and_annotations/stix_fonts_demo`.

## <module>#for:y, marker in enumerate(markers)/call:ax.text {lead}
Escape dollars so that the text is written "as is", not as mathtext.

## <module>#import:matplotlib.path {lead}
\##############################################################################
Markers created from Paths
==========================

Any `~.path.Path` can be used as a marker. The following example shows two
simple paths *star* and *circle*, and a more elaborate path of a circle with
a cut-out star.

## cut_star {lead}
concatenate the circle with an internal cutout of the star

## common_style {lead}
\##############################################################################
Advanced marker modifications with transform
============================================

Markers can be modified by passing a transform to the MarkerStyle
constructor. Following example shows how a supplied rotation is applied to
several marker shapes.

## <module>#import:matplotlib.markers~2 {lead}
\##############################################################################
Setting marker cap style and join style
=======================================

Markers have default cap and join styles, but these can be
customized when creating a MarkerStyle.

## <module>#assign:fig, ax~6 {lead}
\##############################################################################
Modifying the join style:
