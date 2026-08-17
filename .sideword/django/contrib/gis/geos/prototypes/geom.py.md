---
style: plain
---

## c_uchar_p {lead}
This is the return type used by binary output (WKB, HEX) routines.

## geos_char_p {lead}
We create a simple subclass of c_char_p here because when the response
type is set to c_char_p, you get a _Python_ string and there's no way
to access the string's address inside the error checking function.
In other words, you can't free the memory allocated inside GEOS.  Previously,
the return type would just be omitted and the integer address would be
used -- but this allows us to be specific in the function definition and
keeps the reference so it may be free'd.

## BinConstructor {lead}
\### ctypes factory classes ###

## BinConstructor {doc}
Generates a prototype for binary construction (HEX, WKB) GEOS routines.

## BinOutput {lead}
HEX & WKB output

## BinOutput {doc}
Generates a prototype for the routines that return a sized string.

## GeomOutput {doc}
For GEOS routines that return a geometry.

## IntFromGeom {doc}
Argument is a geometry, return type is an integer.

## StringFromGeom {doc}
Argument is a Geometry, return type is a string.

## from_hex {lead~1}
\### ctypes prototypes ###

## from_hex {lead~2}
Deprecated creation routines from WKB, HEX, WKT

## to_hex {lead}
Deprecated output routines

## geos_normalize {lead}
The GEOS geometry type, typeid, num_coordinates and number of geometries

## create_point {lead}
Geometry creation factories

## create_polygon {lead}
Polygon and collection creation routines are special and will not
have their argument types defined.

## get_extring {lead}
Ring routines

## get_geomn {lead}
Collection Routines

## geom_clone {lead}
Cloning

## destroy_geom {lead}
Destruction routine.

## geos_get_srid {lead}
SRID routines
