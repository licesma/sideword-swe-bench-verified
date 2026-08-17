---
style: plain
---

## pack {doc}

    Pack data into hex string with little endian format.
    

## unpack {doc}

    Unpack little endian hexlified binary string into a list.
    

## chunk {doc}

    Split a string into two parts at the input index.
    

## get_pgraster_srid {doc}

    Extract the SRID from a PostGIS raster string.
    

## get_pgraster_srid#return {lead}
The positional arguments here extract the hex-encoded srid from the
header of the PostGIS raster string. This can be understood through
the POSTGIS_HEADER_STRUCTURE constant definition in the const module.

## from_pgraster {doc}

    Convert a PostGIS HEX String into a dictionary.
    

## from_pgraster#assign:header, data {lead}
Split raster header from data

## from_pgraster#assign:bands {lead}
Parse band data

## from_pgraster#while:data/assign:pixeltype, data {lead}
Get pixel type for this band

## from_pgraster#while:data/assign:has_nodata {lead}
Subtract nodata byte from band nodata value if it exists

## from_pgraster#while:data/assign:pixeltype~2 {lead}
Convert datatype from PostGIS to GDAL & get pack type and size

## from_pgraster#while:data/assign:nodata, data {lead}
Parse band nodata value. The nodata value is part of the
PGRaster string even if the nodata flag is True, so it always
has to be chunked off the data string.

## from_pgraster#while:data/assign:band, data {lead}
Chunk and unpack band data (pack size times nr of pixels)

## from_pgraster#while:data/if:has_nodata~2 {lead}
If the nodata flag is True, set the nodata value.

## from_pgraster#while:data/call:bands.append {lead}
Append band data to band list

## from_pgraster#while:data/call:pixeltypes.append {lead}
Store pixeltype of this band in pixeltypes array

## from_pgraster#if:len(set(pixeltypes)) != 1 {lead}
Check that all bands have the same pixeltype.
This is required by GDAL. PostGIS rasters could have different pixeltypes
for bands of the same raster.

## to_pgraster {doc}

    Convert a GDALRaster into PostGIS Raster format.
    

## to_pgraster#if:rast is None or rast == '' {lead}
Return if the raster is null

## to_pgraster#assign:rasterheader {lead}
Prepare the raster header data as a tuple. The first two numbers are
the endianness and the PostGIS Raster Version, both are fixed by
PostGIS at the moment.

## to_pgraster#assign:result {lead}
Hexlify raster header

## to_pgraster#for:band in rast.bands/assign:structure {lead}
The PostGIS raster band header has exactly two elements, a 8BUI byte
and the nodata value.

The 8BUI stores both the PostGIS pixel data type and a nodata flag.
It is composed as the datatype integer plus 64 as a flag for existing
nodata values:
8BUI_VALUE = PG_PIXEL_TYPE (0-11) + FLAG (0 or 64)

For example, if the byte value is 71, then the datatype is
71-64 = 7 (32BSI) and the nodata value is True.

## to_pgraster#for:band in rast.bands/assign:pixeltype {lead}
Get band pixel type in PostGIS notation

## to_pgraster#for:band in rast.bands/if:band.nodata_value is not None {lead}
Set the nodata flag

## to_pgraster#for:band in rast.bands/assign:bandheader {lead}
Pack band header

## to_pgraster#for:band in rast.bands/assign:band_data_hex {lead}
Hexlify band data

## to_pgraster#for:band in rast.bands/assign:result {lead}
Add packed header and band data to result

## to_pgraster#return {lead}
Cast raster to string before passing it to the DB
