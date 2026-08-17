---
style: plain
---

## <module> {doc}

===============
Demo Agg Filter
===============



## smooth1d#param:x {post}
copied from http://www.scipy.org/Cookbook/SignalSmooth

## BaseFilter.prepare_image#assign:padded_src {lead}
tgt_image = np.zeros([pad*2+ny, pad*2+nx, depth], dtype="d")

## BaseFilter.prepare_image#return {trail}
, tgt_image

## GaussianFilter {doc}
simple gauss filter

## GaussianFilter.process_image#assign:tgt_image {lead}
offsetx, offsety = int(self.offsets[0]), int(self.offsets[1])

## LightFilter {doc}
simple gauss filter

## GrowFilter {doc}
enlarge the area

## FilteredArtistList {doc}

    A simple container to draw filtered artist.
    

## filtered_text#param:ax {post}
mostly copied from contour_demo.py

## filtered_text#assign:delta {lead}
prepare image

## filtered_text#assign:im {lead}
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

## drop_shadow_line#for:l in [l1, l2]/assign:ot {lead}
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

## drop_shadow_patches#assign:gauss {lead}
gauss = GaussianFilter(1.5, offsets=(1,1), )

## light_filter_pie#for:p in pies[0]/call:p.set_rasterized/arg:True {trail}
to support mixed-mode renderers
