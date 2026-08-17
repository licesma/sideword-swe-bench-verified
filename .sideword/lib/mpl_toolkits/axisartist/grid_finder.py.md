---
style: plain
---

## ExtremeFinderSimple {lead}
extremes finder

## ExtremeFinderSimple.__call__ {doc}

        get extreme values.

        x1, y1, x2, y2 in image coordinates (0-based)
        nx, ny : number of division in each axis
        

## ExtremeFinderSimple._add_pad {doc}
 a small amount of padding is added because the current
        clipping algorithms seems to fail when the gridline ends at
        the bbox boundary.
        

## GridFinderBase.__init__ {doc}

        the transData of the axes to the world coordinate.
        locator1, locator2 : grid locator for 1st and 2nd axis.

        Derived must define "transform_xy, inv_transform_xy"
        (may use update_transform)
        

## GridFinderBase.get_grid_info {doc}

        lon_values, lat_values : list of grid values. if integer is given,
                           rough number of grids in each direction.
        

## GridFinderBase.get_grid_info#assign:lon_min, lon_max, lat_min, lat_max {lead}
min & max rage of lat (or lon) for each grid line will be drawn.
i.e., gridline of lon=0 will be drawn from lat_min to lat_max.

## GridFinderBase._get_raw_grid_lines#assign:lons_i/arg:lon_min {trail}
for interpolation

## GridFinder.__init__ {doc}

        transform : transform from the image coordinate (which will be
        the transData of the axes to the world coordinate.

        or transform = (transform_xy, inv_transform_xy)

        locator1, locator2 : grid locator for 1st and 2nd axis.
        

## MaxNLocator.__init__#call:mticker.MaxNLocator.__init__ {lead}
trim argument has no effect. It has been left for API compatibility

## FormatterPrettyPrint {lead}
Tick Formatter

## DictFormatter.__init__ {doc}

        format_dict : dictionary for format strings to be used.
        formatter : fall-back formatter
        

## DictFormatter.__call__ {doc}

        factor is ignored if value is found in the dictionary
        
