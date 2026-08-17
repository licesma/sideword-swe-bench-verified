---
style: numpy
---

## <module> {doc}

==========
AGG filter
==========

Most pixel-based backends in Matplotlib use `Anti-Grain Geometry (AGG)`_ for
rendering. You can modify the rendering of Artists by applying a filter via
`.Artist.set_agg_filter`.

.. _Anti-Grain Geometry (AGG): http://agg.sourceforge.net/antigrain.com


## smooth1d#assign:s {lead}
copied from https://scipy-cookbook.readthedocs.io/items/SignalSmooth.html

## GaussianFilter {doc}
Simple Gaussian filter.

## LightFilter {doc}
Apply LightSource filter

## LightFilter.__init__ {doc}

        Parameters
        ----------
        sigma : float
            sigma for gaussian filter
        fraction: number, default: 1
            Increases or decreases the contrast of the hillshade.
            See `matplotlib.colors.LightSource`

        

## GrowFilter {doc}
Enlarge the area.

## FilteredArtistList {doc}
A simple container to filter multiple artists at once.

## filtered_text#param:ax {post}
mostly copied from contour_demo.py

## filtered_text#assign:delta {lead}
prepare image

## filtered_text#call:ax.imshow {lead}
draw

## filtered_text#assign:cl {lead}
contour label

## filtered_text#assign:cl/arg:CS {trail}
label every second level

## filtered_text#import:matplotlib.patheffects {lead}
change clabel color to black

## filtered_text#for:t in cl/call:t.set_path_effects {lead}
to force TextPath (i.e., same font in all backends)

## filtered_text#assign:white_glows {lead}
Add white glows to improve visibility of labels.

## drop_shadow_line#param:ax {post}
copied from examples/misc/svg_filter_line.py

## drop_shadow_line#assign:l1, {lead}
draw lines

## drop_shadow_line#for:l in [l1, l2]/assign:xx {lead}
draw shadows with same lines with slight offset.

## drop_shadow_line#for:l in [l1, l2]/assign:transform {lead}
offset transform

## drop_shadow_line#for:l in [l1, l2]/call:shadow.set_zorder {lead}
adjust zorder of the shadow lines so that it is drawn below the
original lines

## drop_shadow_line#for:l in [l1, l2]/call:shadow.set_rasterized/arg:True {trail}
to support mixed-mode renderers

## drop_shadow_patches#assign:N {lead}
Copied from barchart_demo.py

## drop_shadow_patches#assign:ind/arg:N {trail}
the x locations for the groups

## drop_shadow_patches#assign:width {trail}
the width of the bars

## light_filter_pie#for:p in pies[0]/call:p.set_rasterized/arg:True {trail}
to support mixed-mode renderers
