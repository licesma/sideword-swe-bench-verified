---
style: numpy
---

## _find_line_box_crossings {doc}

    Find the points where a polyline crosses a bbox, and the crossing angles.

    Parameters
    ----------
    xys : (N, 2) array
        The polyline coordinates.
    bbox : `.Bbox`
        The bounding box.

    Returns
    -------
    list of ((float, float), float)
        Four separate lists of crossings, for the left, right, bottom, and top
        sides of the bbox, respectively.  For each list, the entries are the
        ``((x, y), ccw_angle_in_degrees)`` of the crossing, where an angle of 0
        means that the polyline is moving to the right at the crossing point.

        The entries are computed by linearly interpolating at each crossing
        between the nearest points on either side of the bbox edges.
    

## _find_line_box_crossings#for:sl in [slice(None), slice(None, None, -1)]/assign:us, vs {trail}
"this" coord, "other" coord

## ExtremeFinderSimple {doc}

    A helper class to figure out the range of grid lines that need to be drawn.
    

## ExtremeFinderSimple.__init__ {doc}

        Parameters
        ----------
        nx, ny : int
            The number of samples in each direction.
        

## ExtremeFinderSimple.__call__ {doc}

        Compute an approximation of the bounding box obtained by applying
        *transform_xy* to the box delimited by ``(x1, y1, x2, y2)``.

        The intended use is to have ``(x1, y1, x2, y2)`` in axes coordinates,
        and have *transform_xy* be the transform from axes coordinates to data
        coordinates; this method then returns the range of data coordinates
        that span the actual axes.

        The computation is done by sampling ``nx * ny`` equispaced points in
        the ``(x1, y1, x2, y2)`` box and finding the resulting points with
        extremal coordinates; then adding some padding to take into account the
        finite sampling.

        As each sampling step covers a relative range of *1/nx* or *1/ny*,
        the padding is computed by expanding the span covered by the extremal
        coordinates by these fractions.
        

## ExtremeFinderSimple._add_pad {doc}
Perform the padding mentioned in `__call__`.

## _User2DTransform {doc}
A transform defined by two user-set functions.

## _User2DTransform.__init__ {doc}

        Parameters
        ----------
        forward, backward : callable
            The forward and backward transforms, taking ``x`` and ``y`` as
            separate arguments and returning ``(tr_x, tr_y)``.
        

## _User2DTransform.__init__#call:super().__init__ {lead}
The normal Matplotlib convention would be to take and return an
(N, 2) array but axisartist uses the transposed version.

## _User2DTransform.transform_non_affine#return {lead}
docstring inherited

## _User2DTransform.inverted#return {lead}
docstring inherited

## GridFinder.__init__ {doc}

        transform : transform from the image coordinate (which will be
        the transData of the axes to the world coordinate).

        or transform = (transform_xy, inv_transform_xy)

        locator1, locator2 : grid locator for 1st and 2nd axis.
        

## GridFinder.get_grid_info {doc}

        lon_values, lat_values : list of grid values. if integer is given,
                           rough number of grids in each direction.
        

## GridFinder.get_grid_info#assign:lon_min, lon_max, lat_min, lat_max {lead}
min & max rage of lat (or lon) for each grid line will be drawn.
i.e., gridline of lon=0 will be drawn from lat_min to lat_max.

## GridFinder._get_raw_grid_lines#assign:lons_i/arg:lon_min {trail}
for interpolation

## GridFinder.update_transform {trail}
backcompat alias.

## MaxNLocator.__init__#call:super().__init__ {lead}
trim argument has no effect. It has been left for API compatibility

## MaxNLocator.__call__#return/item:np.array(locs)/arg:locs {trail}
1: factor (see angle_helper)

## FixedLocator.__call__#return/item:len(locs)/arg:locs {trail}
1: factor (see angle_helper)

## FormatterPrettyPrint {lead}
Tick Formatter

## DictFormatter.__init__ {doc}

        format_dict : dictionary for format strings to be used.
        formatter : fall-back formatter
        

## DictFormatter.__call__ {doc}

        factor is ignored if value is found in the dictionary
        
