---
style: numpy
---

## <module>#import:copy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module includes helper functions for array operations.


## NoOverlapError {doc}
Raised when determining the overlap of non-overlapping arrays.

## PartialOverlapError {doc}
Raised when arrays only partially overlap.

## _round {doc}
Always round up.

    ``np.round`` cannot be used here, because it rounds .5 to the nearest
    even number.
    

## _offset {doc}
Offset by 0.5 for an even array.

    For an array with an odd number of elements, the center is
    symmetric, e.g. for 3 elements, it's center +/-1 elements, but for
    four elements it's center -2 / +1
    This function introduces that offset.
    

## overlap_slices {doc}

    Get slices for the overlapping part of a small and a large array.

    Given a certain position of the center of the small array, with
    respect to the large array, tuples of slices are returned which can be
    used to extract, add or subtract the small array at the given
    position. This function takes care of the correct behavior at the
    boundaries, where the small array is cut of appropriately.
    Integer positions are at the pixel centers.

    Parameters
    ----------
    large_array_shape : tuple or int
        The shape of the large array (for 1D arrays, this can be an
        `int`).
    small_array_shape : tuple or int
        The shape of the small array (for 1D arrays, this can be an
        `int`).  See the ``mode`` keyword for additional details.
    position : tuple of numbers or number
        The position of the small array's center with respect to the
        large array.  The pixel coordinates should be in the same order
        as the array shape.  Integer positions are at the pixel centers.
        For any axis where ``small_array_shape`` is even, the position
        is rounded up, e.g. extracting two elements with a center of
        ``1`` will define the extracted region as ``[0, 1]``.
    mode : {'partial', 'trim', 'strict'}, optional
        In ``'partial'`` mode, a partial overlap of the small and the
        large array is sufficient.  The ``'trim'`` mode is similar to
        the ``'partial'`` mode, but ``slices_small`` will be adjusted to
        return only the overlapping elements.  In the ``'strict'`` mode,
        the small array has to be fully contained in the large array,
        otherwise an `~astropy.nddata.utils.PartialOverlapError` is
        raised.  In all modes, non-overlapping arrays will raise a
        `~astropy.nddata.utils.NoOverlapError`.

    Returns
    -------
    slices_large : tuple of slices
        A tuple of slice objects for each axis of the large array, such
        that ``large_array[slices_large]`` extracts the region of the
        large array that overlaps with the small array.
    slices_small : slice
        A tuple of slice objects for each axis of the small array, such
        that ``small_array[slices_small]`` extracts the region that is
        inside the large array.
    

## overlap_slices#assign:edges_min {lead}
Get edge coordinates

## overlap_slices#assign:slices_large {lead}
Set up slices

## extract_array#if:(extracted_array.shape != shape) and (mode == 'partial') {lead}
Extracting on the edges is presumably a rare case, so treat special here

## add_array#if:all(large_shape > small_shape for (large_shape, small_shape) in zip(array_large.shape, array_small.shape)) {lead}
Check if large array is really larger

## subpixel_indices#assign:fractions {lead}
Get decimal points

## block_reduce#for:i in range(data.ndim) {lead}
trim data if necessary

## Cutout2D.__init__#if:isinstance(position, SkyCoord)/assign:position/arg:position {trail}
(x, y)

## Cutout2D.__init__#if:isinstance(size, u.Quantity) {lead}
special handling for a scalar Quantity

## Cutout2D.__init__#for:axis, side in enumerate(size) {lead}
``size`` can have a mixture of int and Quantity (and even units),
so evaluate each axis separately

## Cutout2D.__init__#for:axis, side in enumerate(size)/if:not isinstance(side, u.Quantity)/assign:shape[axis]/arg:np.round(size[axis])/arg:size[axis] {trail}
pixels

## Cutout2D.__init__#assign:pos_yx {lead}
reverse position because extract_array and overlap_slices
use (y, x), but keep the input position

## Cutout2D.input_position_cutout {trail}
(x, y)

## Cutout2D._origin_original_true {lead}
the true origin pixel of the cutout array, including any
filled cutout values

## Cutout2D.to_original_position {doc}

        Convert an ``(x, y)`` position in the cutout array to the original
        ``(x, y)`` position in the original large array.

        Parameters
        ----------
        cutout_position : tuple
            The ``(x, y)`` pixel position in the cutout array.

        Returns
        -------
        original_position : tuple
            The corresponding ``(x, y)`` pixel position in the original
            large array.
        

## Cutout2D.to_cutout_position {doc}

        Convert an ``(x, y)`` position in the original large array to
        the ``(x, y)`` position in the cutout array.

        Parameters
        ----------
        original_position : tuple
            The ``(x, y)`` pixel position in the original large array.

        Returns
        -------
        cutout_position : tuple
            The corresponding ``(x, y)`` pixel position in the cutout
            array.
        

## Cutout2D.plot_on_original {doc}

        Plot the cutout region on a matplotlib Axes instance.

        Parameters
        ----------
        ax : `matplotlib.axes.Axes` instance, optional
            If `None`, then the current `matplotlib.axes.Axes` instance
            is used.

        fill : bool, optional
            Set whether to fill the cutout patch.  The default is
            `False`.

        kwargs : optional
            Any keyword arguments accepted by `matplotlib.patches.Patch`.

        Returns
        -------
        ax : `matplotlib.axes.Axes` instance
            The matplotlib Axes instance constructed in the method if
            ``ax=None``.  Otherwise the output ``ax`` is the same as the
            input ``ax``.
        

## Cutout2D._calc_center {doc}

        Calculate the center position.  The center position will be
        fractional for even-sized arrays.  For ``mode='partial'``, the
        central position is calculated for the valid (non-filled) cutout
        values.
        

## Cutout2D._calc_bbox {doc}

        Calculate a minimal bounding box in the form ``((ymin, ymax),
        (xmin, xmax))``.  Note these are pixel locations, not slice
        indices.  For ``mode='partial'``, the bounding box indices are
        for the valid (non-filled) cutout values.
        

## Cutout2D._calc_bbox#return {lead}
(stop - 1) to return the max pixel location, not the slice index

## Cutout2D.origin_original {doc}

        The ``(x, y)`` index of the origin pixel of the cutout with
        respect to the original array.  For ``mode='partial'``, the
        origin pixel is calculated for the valid (non-filled) cutout
        values.
        

## Cutout2D.origin_cutout {doc}

        The ``(x, y)`` index of the origin pixel of the cutout with
        respect to the cutout array.  For ``mode='partial'``, the origin
        pixel is calculated for the valid (non-filled) cutout values.
        

## Cutout2D.position_original {doc}

        The ``(x, y)`` position index (rounded to the nearest pixel) in
        the original array.
        

## Cutout2D.position_cutout {doc}

        The ``(x, y)`` position index (rounded to the nearest pixel) in
        the cutout array.
        

## Cutout2D.center_original {doc}

        The central ``(x, y)`` position of the cutout array with respect
        to the original array.  For ``mode='partial'``, the central
        position is calculated for the valid (non-filled) cutout values.
        

## Cutout2D.center_cutout {doc}

        The central ``(x, y)`` position of the cutout array with respect
        to the cutout array.  For ``mode='partial'``, the central
        position is calculated for the valid (non-filled) cutout values.
        

## Cutout2D.bbox_original {doc}

        The bounding box ``((ymin, ymax), (xmin, xmax))`` of the minimal
        rectangular region of the cutout array with respect to the
        original array.  For ``mode='partial'``, the bounding box
        indices are for the valid (non-filled) cutout values.
        

## Cutout2D.bbox_cutout {doc}

        The bounding box ``((ymin, ymax), (xmin, xmax))`` of the minimal
        rectangular region of the cutout array with respect to the
        cutout array.  For ``mode='partial'``, the bounding box indices
        are for the valid (non-filled) cutout values.
        
