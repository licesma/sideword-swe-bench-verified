---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## ROUND_TRIP_RTOL {lead}
Tolerance for WCS round-tripping, relative to the scale size

## DISCONT_FACTOR {lead}
Tolerance for discontinuities relative to the median

## get_lon_lat_path {doc}

    Draw a curve, taking into account discontinuities.

    Parameters
    ----------
    lon_lat : ndarray
        The longitude and latitude values along the curve, given as a (n,2)
        array.
    pixel : ndarray
        The pixel coordinates corresponding to ``lon_lat``
    lon_lat_check : ndarray
        The world coordinates derived from converting from ``pixel``, which is
        used to ensure round-tripping.
    

## get_lon_lat_path#param:lon_lat {post}
In some spherical projections, some parts of the curve are 'behind' or
'in front of' the plane of the image, so we find those by reversing the
transformation and finding points where the result is not consistent.

## get_lon_lat_path#assign:scale_size {lead}
Define the relevant scale size using the separation between the first two points

## get_lon_lat_path#assign:mask {lead}
Mask values with invalid pixel positions

## get_lon_lat_path#assign:codes {lead}
We can now start to set up the codes for the Path.

## get_lon_lat_path#assign:codes[1:][mask[:-1]] {lead}
Also need to move to point *after* a hidden value

## get_lon_lat_path#assign:step {lead~1}
We now go through and search for discontinuities in the curve that would
be due to the curve going outside the field of view, invalid WCS values,
or due to discontinuities in the projection.

## get_lon_lat_path#assign:step {lead~2}
We start off by pre-computing the step in pixel coordinates from one
point to the next. The idea is to look for large jumps that might indicate
discontinuities.

## get_lon_lat_path#assign:discontinuous {lead}
We search for discontinuities by looking for places where the step
is larger by more than a given factor compared to the median
discontinuous = step > DISCONT_FACTOR * np.median(step)

## get_lon_lat_path#assign:codes[2:][discontinuous] {lead}
Skip over discontinuities

## get_lon_lat_path#if:step[0] > DISCONT_FACTOR * step[1] {lead}
The above missed the first step, so check that too

## get_lon_lat_path#assign:path {lead}
Create the path

## get_gridline_path {doc}

    Draw a grid line.

    Parameters
    ----------
    world : ndarray
        The longitude and latitude values along the curve, given as a (n,2)
        array.
    pixel : ndarray
        The pixel coordinates corresponding to ``lon_lat``
    

## get_gridline_path#assign:mask {lead}
Mask values with invalid pixel positions

## get_gridline_path#assign:codes {lead}
We can now start to set up the codes for the Path.

## get_gridline_path#assign:codes[1:][mask[:-1]] {lead}
Also need to move to point *after* a hidden value

## get_gridline_path#assign:path {lead~1}
We now go through and search for discontinuities in the curve that would
be due to the curve going outside the field of view, invalid WCS values,
or due to discontinuities in the projection.

## get_gridline_path#assign:path {lead~2}
Create the path
