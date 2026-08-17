---
style: numpy
---

## <module> {doc}

Module for parsing astronomical object names to extract embedded coordinates
eg: '2MASS J06495091-0737408'.


## _sexagesimal#assign:sign, h, m, s, frac {lead}
convert matched regex groups to sexigesimal array

## search {doc}
Regex match for coordinates in name.

## search#assign:match {lead}
extract the coordinate data from name

## to_ra_dec_angles {doc}
get RA in hourangle and DEC in degrees by parsing name.

## to_skycoord {doc}
Convert to `name` to `SkyCoords` object.

## shorten {doc}
Produce a shortened version of the full object name.

    The shortened name is built from the prefix (usually the survey name) and RA (hour,
    minute), DEC (deg, arcmin) parts.
    e.g.: '2MASS J06495091-0737408' --> '2MASS J0649-0737'

    Parameters
    ----------
    name : str
        Full object name with J-coords embedded.

    Returns
    -------
    shortName: str
    
