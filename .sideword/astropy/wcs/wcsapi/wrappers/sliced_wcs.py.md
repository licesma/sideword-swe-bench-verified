---
style: numpy
---

## sanitize_slices {doc}

    Given a slice as input sanitise it to an easier to parse format.format.

    This function returns a list ``ndim`` long containing slice objects (or ints).
    

## sanitize_slices#if:not isinstance(slices, (tuple, list)) {trail}
We just have a single int

## sanitize_slices#if:Ellipsis in slices/assign:e_ind {lead}
Replace the Ellipsis with the correct number of slice(None)s

## combine_slices {doc}

    Given two slices that can be applied to a 1-d array, find the resulting
    slice that corresponds to the combination of both slices. We assume that
    slice2 can be an integer, but slice1 cannot.
    

## SlicedLowLevelWCS {doc}

    A Low Level WCS wrapper which applies an array slice to a WCS.

    This class does not modify the underlying WCS object and can therefore drop
    coupled dimensions as it stores which pixel and world dimensions have been
    sliced out (or modified) in the underlying WCS and returns the modified
    results on all the Low Level WCS methods.

    Parameters
    ----------
    wcs : `~astropy.wcs.wcsapi.BaseLowLevelWCS`
        The WCS to slice.
    slices : `slice` or `tuple` or `int`
        A valid array slice to apply to the WCS.

    

## SlicedLowLevelWCS._wcs {lead}
Here we combine the current slices with the previous slices
to avoid ending up with many nested WCSes

## SlicedLowLevelWCS._pixel_keep {lead}
figure out which pixel dimensions have been kept, then use axis correlation
matrix to figure out which world dims are kept

## SlicedLowLevelWCS._world_keep {lead}
axis_correlation_matrix[world, pixel]

## SlicedLowLevelWCS.dropped_world_dimensions {doc}

        Information describing the dropped world dimensions.
        

## SlicedLowLevelWCS.pixel_to_world_values#if:isinstance(world_arrays, np.ndarray) and not world_arrays.shape {lead}
Detect the case of a length 0 array

## SlicedLowLevelWCS.pixel_to_world_values#if:self._wcs.world_n_dim > 1/assign:world_arrays {lead}
Select the dimensions of the original WCS we are keeping.

## SlicedLowLevelWCS.pixel_to_world_values#if:self._wcs.world_n_dim > 1/if:self.world_n_dim == 1 {lead}
If there is only one world dimension (after slicing) we shouldn't return a tuple.

## SlicedLowLevelWCS.world_to_pixel_values#if:isinstance(pixel_arrays, np.ndarray) and not pixel_arrays.shape {lead}
Detect the case of a length 0 array
