---
style: plain
---

## <module> {doc}

PostGIS to GDAL conversion constant definitions


## GDAL_TO_POSTGIS {lead}
Lookup to convert pixel type values from GDAL to PostGIS

## POSTGIS_TO_GDAL {lead}
Lookup to convert pixel type values from PostGIS to GDAL

## POSTGIS_HEADER_STRUCTURE {lead}
Struct pack structure for raster header, the raster header has the
following structure:

Endianness, PostGIS raster version, number of bands, scale, origin,
skew, srid, width, and height.

Scale, origin, and skew have x and y values. PostGIS currently uses
a fixed endianness (1) and there is only one version (0).

## GDAL_TO_STRUCT {lead}
Lookup values to convert GDAL pixel types to struct characters. This is
used to pack and unpack the pixel values of PostGIS raster bands.

## STRUCT_SIZE {lead}
Size of the packed value in bytes for different numerical types.
This is needed to cut chunks of band data out of PostGIS raster strings
when decomposing them into GDALRasters.
See https://docs.python.org/library/struct.html#format-characters

## STRUCT_SIZE#key:b {trail}
Signed char

## STRUCT_SIZE#key:B {trail}
Unsigned char

## STRUCT_SIZE#key:? {trail}
_Bool

## STRUCT_SIZE#key:h {trail}
Short

## STRUCT_SIZE#key:H {trail}
Unsigned short

## STRUCT_SIZE#key:i {trail}
Integer

## STRUCT_SIZE#key:I {trail}
Unsigned Integer

## STRUCT_SIZE#key:l {trail}
Long

## STRUCT_SIZE#key:L {trail}
Unsigned Long

## STRUCT_SIZE#key:f {trail}
Float

## STRUCT_SIZE#key:d {trail}
Double

## BANDTYPE_PIXTYPE_MASK {lead}
Pixel type specifies type of pixel values in a band. Storage flag specifies
whether the band data is stored as part of the datum or is to be found on the
server's filesystem. There are currently 11 supported pixel value types, so 4
bits are enough to account for all. Reserve the upper 4 bits for generic
flags.
See https://trac.osgeo.org/postgis/wiki/WKTRaster/RFC/RFC1_V0SerialFormat#Pixeltypeandstorageflag
