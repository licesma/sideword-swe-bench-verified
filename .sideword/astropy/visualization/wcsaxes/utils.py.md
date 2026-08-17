---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## select_step_degree#param:dv {post}
Modified from axis_artist, supports astropy.units

## get_coord_meta#assign:frame {lead}
Add dummy data to the frame to determine the longitude wrap angle and the units

## transform_contour_set_inplace {doc}

    Transform a contour set in-place using a specified
    :class:`matplotlib.transform.Transform`.

    Using transforms with the native Matplotlib contour/contourf can be slow if
    the transforms have a non-negligible overhead (which is the case for
    WCS/SkyCoord transforms) since the transform is called for each individual
    contour line. It is more efficient to stack all the contour lines together
    temporarily and transform them in one go.
    

## transform_contour_set_inplace#assign:all_paths {lead}
The contours are represented as paths grouped into levels. Each can have
one or more paths. The approach we take here is to stack the vertices of
all paths and transform them in one go. The pos_level list helps us keep
track of where the set of segments for each overall contour level ends.
The pos_segments list helps us keep track of where each segmnt ends for
each contour level.

## transform_contour_set_inplace#for:collection in cset.collections/assign:pos {lead}
The last item in pos isn't needed for np.split and in fact causes
issues if we keep it because it will cause an extra empty array to be
returned.

## transform_contour_set_inplace#assign:pos_level~2 {lead}
As above the last item isn't needed

## transform_contour_set_inplace#assign:vertices~1 {lead}
Stack all the segments into a single (n, 2) array

## transform_contour_set_inplace#assign:vertices~2 {lead}
Transform all coordinates in one go

## transform_contour_set_inplace#assign:vertices~3 {lead}
Split up into levels again

## transform_contour_set_inplace#for:ilevel, vert in enumerate(vertices) {lead}
Now re-populate the segments in the line collections
