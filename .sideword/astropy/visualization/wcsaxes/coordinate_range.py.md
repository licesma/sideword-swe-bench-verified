---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## LONLAT {lead}
Algorithm inspired by PGSBOX from WCSLIB by M. Calabretta

## find_coordinate_range {doc}

    Find the range of coordinates to use for ticks/grids.

    Parameters
    ----------
    transform : func
        Function to transform pixel to world coordinates. Should take two
        values (the pixel coordinates) and return two values (the world
        coordinates).
    extent : iterable
        The range of the image viewport in pixel coordinates, given as [xmin,
        xmax, ymin, ymax].
    coord_types : list of str
        Whether each coordinate is a ``'longitude'``, ``'latitude'``, or
        ``'scalar'`` value.
    coord_units : list of `astropy.units.Unit`
        The units for each coordinate.
    coord_wraps : list of `astropy.units.Quantity`
        The wrap angles for longitudes.
    

## find_coordinate_range#import:. {lead}
Sample coordinates on a NX x NY grid.

## find_coordinate_range#for:coord_index, coord_type in enumerate(coord_types)/if:coord_type in LONLAT~1/assign:wjump~1 {lead}
Iron out coordinates along first row

## find_coordinate_range#for:coord_index, coord_type in enumerate(coord_types)/if:coord_type in LONLAT~1/assign:wjump~2 {lead}
Now iron out coordinates along all columns, starting with first row.

## find_coordinate_range#for:coord_index, coord_type in enumerate(coord_types)/if:coord_type in LONLAT~2 {lead}
Check if range is smaller when normalizing to the range 0 to 360

## find_coordinate_range#for:coord_index, coord_type in enumerate(coord_types)/if:coord_type in LONLAT~3 {lead}
Check if range is smaller when normalizing to the range -180 to 180
