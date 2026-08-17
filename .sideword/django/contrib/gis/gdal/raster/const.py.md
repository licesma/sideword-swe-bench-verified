---
style: plain
---

## <module> {doc}

GDAL - Constant definitions


## GDAL_PIXEL_TYPES {lead}
See http://www.gdal.org/gdal_8h.html#a22e22ce0a55036a96f652765793fb7a4

## GDAL_PIXEL_TYPES#key:0 {trail}
Unknown or unspecified type

## GDAL_PIXEL_TYPES#key:1 {trail}
Eight bit unsigned integer

## GDAL_PIXEL_TYPES#key:2 {trail}
Sixteen bit unsigned integer

## GDAL_PIXEL_TYPES#key:3 {trail}
Sixteen bit signed integer

## GDAL_PIXEL_TYPES#key:4 {trail}
Thirty-two bit unsigned integer

## GDAL_PIXEL_TYPES#key:5 {trail}
Thirty-two bit signed integer

## GDAL_PIXEL_TYPES#key:6 {trail}
Thirty-two bit floating point

## GDAL_PIXEL_TYPES#key:7 {trail}
Sixty-four bit floating point

## GDAL_PIXEL_TYPES#key:8 {trail}
Complex Int16

## GDAL_PIXEL_TYPES#key:9 {trail}
Complex Int32

## GDAL_PIXEL_TYPES#key:10 {trail}
Complex Float32

## GDAL_PIXEL_TYPES#key:11 {trail}
Complex Float64

## GDAL_INTEGER_TYPES {lead}
A list of gdal datatypes that are integers.

## GDAL_TO_CTYPES {lead}
Lookup values to convert GDAL pixel type indices into ctypes objects.
The GDAL band-io works with ctypes arrays to hold data to be written
or to hold the space for data to be read into. The lookup below helps
selecting the right ctypes object for a given gdal pixel type.

## GDAL_RESAMPLE_ALGORITHMS {lead}
List of resampling algorithms that can be used to warp a GDALRaster.
