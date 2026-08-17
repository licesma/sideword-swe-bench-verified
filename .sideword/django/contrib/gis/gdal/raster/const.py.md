---
style: plain
---

## <module> {doc}

GDAL - Constant definitions


## GDAL_PIXEL_TYPES {lead}
See https://www.gdal.org/gdal_8h.html#a22e22ce0a55036a96f652765793fb7a4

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

## GDAL_COLOR_TYPES {lead}
See https://www.gdal.org/gdal_8h.html#ace76452d94514561fffa8ea1d2a5968c

## GDAL_COLOR_TYPES#key:0 {trail}
Undefined, default value, i.e. not known

## GDAL_COLOR_TYPES#key:1 {trail}
Greyscale

## GDAL_COLOR_TYPES#key:2 {trail}
Paletted

## GDAL_COLOR_TYPES#key:3 {trail}
Red band of RGBA image

## GDAL_COLOR_TYPES#key:4 {trail}
Green band of RGBA image

## GDAL_COLOR_TYPES#key:5 {trail}
Blue band of RGBA image

## GDAL_COLOR_TYPES#key:6 {trail}
Alpha (0=transparent, 255=opaque)

## GDAL_COLOR_TYPES#key:7 {trail}
Hue band of HLS image

## GDAL_COLOR_TYPES#key:8 {trail}
Saturation band of HLS image

## GDAL_COLOR_TYPES#key:9 {trail}
Lightness band of HLS image

## GDAL_COLOR_TYPES#key:10 {trail}
Cyan band of CMYK image

## GDAL_COLOR_TYPES#key:11 {trail}
Magenta band of CMYK image

## GDAL_COLOR_TYPES#key:12 {trail}
Yellow band of CMYK image

## GDAL_COLOR_TYPES#key:13 {trail}
Black band of CMLY image

## GDAL_COLOR_TYPES#key:14 {trail}
Y Luminance

## GDAL_COLOR_TYPES#key:15 {trail}
Cb Chroma

## GDAL_COLOR_TYPES#key:16 {trail}
Cr Chroma, also GCI_Max

## VSI_FILESYSTEM_PREFIX {lead}
GDAL virtual filesystems prefix.

## VSI_MEM_FILESYSTEM_BASE_PATH {lead}
Fixed base path for buffer-based GDAL in-memory files.

## VSI_TAKE_BUFFER_OWNERSHIP {lead}
Should the memory file system take ownership of the buffer, freeing it when
the file is deleted? (No, GDALRaster.__del__() will delete the buffer.)

## VSI_DELETE_BUFFER_ON_READ {lead}
Should a VSI file be removed when retrieving its buffer?
