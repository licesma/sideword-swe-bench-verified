---
style: plain
---

## <module> {doc}

================
Marker Reference
================

Reference for filled-, unfilled- and custom marker types with Matplotlib.

For a list of all markers see the `matplotlib.markers` documentation. Also
refer to the :doc:`/gallery/lines_bars_and_markers/marker_fillstyle_reference`
and :doc:`/gallery/shapes_and_collections/marker_path` examples.


## points#arg:3 {trail}
Draw 3 points for each line

## <module>#assign:fig, axes~1 {lead}
\##############################################################################
Filled and unfilled-marker types
================================

Plot all un-filled markers

## unfilled_markers {lead}
Filter out filled markers and marker settings that do nothing.

## <module>#assign:fig, axes~2 {lead}
\##############################################################################
Plot all filled markers.

## <module>#assign:fig, ax {lead}
\##############################################################################
Custom Markers with MathText
============================

Use :doc:`MathText </tutorials/text/mathtext>`, to use custom marker symbols,
like e.g. ``"$\u266B$"``. For an overview over the STIX font symbols refer
to the `STIX font table <http://www.stixfonts.org/allGlyphs.html>`_.
Also see the :doc:`/gallery/text_labels_and_annotations/stix_fonts_demo`.

## <module>#for:y, marker in enumerate(markers)/call:ax.text {lead}
Escape dollars so that the text is written "as is", not as mathtext.
