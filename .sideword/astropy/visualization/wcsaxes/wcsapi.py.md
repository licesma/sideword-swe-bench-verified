---
style: plain
---

## <module> {lead}
Functions/classes for WCSAxes related to APE14 WCSes

## transform_coord_meta_from_wcs#for:idx in range(wcs.world_n_dim)/if:is_fits_wcs {lead}
For FITS-WCS, for backward-compatibility, we need to make sure that we
provide aliases based on CTYPE for the name.

## transform_coord_meta_from_wcs#assign:fallback_labels {lead}
If the world axis has a name use it, else display the world axis physical type.

## transform_coord_meta_from_wcs#if:frame_class is RectangularFrame/for:i, spine_name in enumerate("bltr")/if:inv_all_corr[i % 2] {lead}
If all the axes we have are correlated with each other and we
have inverted the axes, then we need to reverse the index so we
put the 'y' on the left.

## transform_coord_meta_from_wcs#if:frame_class is RectangularFrame/if:len(world_map) == 2 {lead}
In the special and common case where the frame is rectangular and
we are dealing with 2-d WCS (after slicing), we show all ticks on
all axes for backward-compatibility.

## transform_coord_meta_from_wcs#if:frame_class is RectangularFrame/elif:frame_class is RectangularFrame1D/for:i, spine_name in enumerate("bt")/assign:pos~1 {lead}
Here we are iterating over the correlated axes in world axis order.
We want to sort the correlated axes by their partial derivatives,
so we put the most rapidly changing world axis on the bottom.

## transform_coord_meta_from_wcs#if:frame_class is RectangularFrame/elif:frame_class is RectangularFrame1D/for:i, spine_name in enumerate("bt")/assign:order/arg:derivs[pos] {trail}
Sort largest to smallest

## transform_coord_meta_from_wcs#if:frame_class is RectangularFrame/elif:frame_class is RectangularFrame1D/if:len(world_map) == 1 {lead}
In the special and common case where the frame is rectangular and
we are dealing with 2-d WCS (after slicing), we show all ticks on
all axes for backward-compatibility.

## apply_slices {doc}

    Take the input WCS and slices and return a sliced WCS for the transform and
    a mapping of world axes in the sliced WCS to the input WCS.
    

## apply_slices#assign:world_map {lead}
world_map is the index of the world axis in the input WCS for a given
axis in the transform_wcs

## WCSWorld2PixelTransform {doc}

    WCS transformation from world to pixel coordinates.
    

## WCSWorld2PixelTransform.transform#assign:world {lead}
Convert to a list of arrays

## WCSWorld2PixelTransform.inverted {doc}

        Return the inverse of the transform.
        

## WCSPixel2WorldTransform {doc}

    WCS transformation from pixel to world coordinates.
    

## WCSPixel2WorldTransform.transform#assign:pixel {lead}
Convert to a list of arrays

## WCSPixel2WorldTransform.inverted {doc}

        Return the inverse of the transform.
        
