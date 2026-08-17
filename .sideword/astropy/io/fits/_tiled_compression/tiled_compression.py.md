---
style: numpy
---

## <module> {doc}

This module contains low level helper functions for compressing and
decompressing buffer for the Tiled Table Compression algorithms as specified in
the FITS 4 standard.


## _decompress_tile {doc}

    Decompress the buffer of a tile using the given compression algorithm.

    Parameters
    ----------
    buf
        The compressed buffer to be decompressed.
    algorithm
        A supported decompression algorithm.
    settings
        Any parameters for the given compression algorithm
    

## _compress_tile {doc}

    Compress the buffer of a tile using the given compression algorithm.

    Parameters
    ----------
    buf
        The decompressed buffer to be compressed.
    algorithm
        A supported compression algorithm.
    settings
        Any parameters for the given compression algorithm
    

## _header_to_settings {doc}

    Extract the settings which are constant given a header
    

## _update_tile_settings {doc}

    Update the settings with tile-specific settings
    

## _update_tile_settings#if:compression_type in ("PLIO_1", "RICE_1", "RICE_ONE")/assign:settings["tilesize"] {lead}
We have to calculate the tilesize from the shape of the tile not the
header, so that it's correct for edge tiles etc.

## _update_tile_settings#if:compression_type in ("PLIO_1", "RICE_1", "RICE_ONE")/elif:compression_type == "HCOMPRESS_1"/assign:shape_2d {lead}
HCOMPRESS requires 2D tiles, so to find the shape of the 2D tile we
need to ignore all length 1 tile dimensions
Also cfitsio expects the tile shape in C order

## _finalize_array {doc}

    Convert a buffer to an array.

    This is a helper function which takes a raw buffer (as output by .decode)
    and translates it into a numpy array with the correct dtype, endianness and
    shape.
    

## _finalize_array#if:algorithm.startswith("GZIP") or algorithm == "NOCOMPRESS"/assign:tile_bytesize {lead}
This algorithm is taken from fitsio
https://github.com/astropy/astropy/blob/a8cb1668d4835562b89c0d0b3448ac72ca44db63/cextern/cfitsio/lib/imcompress.c#L6345-L6388

## _finalize_array#if:algorithm.startswith("GZIP") or algorithm == "NOCOMPRESS"/if:tile_bytesize == tile_size * 2/else/assign:dtype {lead}
Just return the raw bytes

## _finalize_array#if:algorithm.startswith("GZIP") or algorithm == "NOCOMPRESS"/else/if:algorithm in ("RICE_1", "RICE_ONE", "PLIO_1") and tile_size < len( tile_buffer ) {lead}
For RICE_1 compression the tiles that are on the edge can end up
being padded, so we truncate excess values

## _finalize_array#if:algorithm.startswith("GZIP") or algorithm == "NOCOMPRESS"/else/if:tile_buffer.data.format == "b"/assign:tile_data {lead}
NOTE: this feels like a Numpy bug - need to investigate

## _check_compressed_header#param:header {post}
NOTE: this could potentially be moved up into CompImageHDU, e.g. in a
_verify method.

## _check_compressed_header#for:kw in ["ZNAXIS", "ZVAL1", "ZVAL2", "ZBLANK", "BLANK"] {lead}
Check for overflows which might cause issues when calling C code

## _check_compressed_header#for:kw in ["ZSCALE", "ZZERO", "TZERO1", "TSCAL1"] {lead}
Validate data types

## _check_compressed_header#for:kw in ["TFIELDS", "PCOUNT"] + [ f"NAXIS{idx + 1}" for idx in range(header["NAXIS"]) ] {lead}
Check values

## _check_compressed_header#expr:header["ZNAXIS"] {lead}
Check that certain keys are present

## _get_compression_setting#param:header {post}
Settings for the various compression algorithms are stored in pairs of
keywords called ZNAME? and ZVAL? - a given compression setting could be
in any ZNAME? so we need to check through all the possible ZNAMEs which
one matches the required setting.

## decompress_hdu_section {doc}

    Decompress the data in a `~astropy.io.fits.CompImageHDU`.

    Parameters
    ----------
    hdu : `astropy.io.fits.CompImageHDU`
        Input HDU to decompress the data for.

    Returns
    -------
    data : `numpy.ndarray`
        The decompressed data array.
    

## decompress_hdu_section#assign:compressed_data_column {lead}
NOTE: in the following and below we convert the column to a Numpy array
for performance reasons, as accessing rows from a FITS_rec column is
otherwise slow.

## decompress_hdu_section#if:tuple(buffer_shape) == tuple(data_shape) {lead}
If all the data is requested, read in all the heap.

## decompress_hdu_section#for:row_index, tile_slices in _iter_array_tiles( data_shape, tile_shape, first_tile_index, last_tile_index )/assign:actual_tile_shape {lead}
For tiles near the edge, the tile shape from the header might not be
correct so we have to pass the shape manually.

## decompress_hdu_section#for:row_index, tile_slices in _iter_array_tiles( data_shape, tile_shape, first_tile_index, last_tile_index )/if:compressed_data_column[row_index][0] == 0/assign:cdata {lead}
When quantizing floating point data, sometimes the data will not
quantize efficiently. In these cases the raw floating point data can
be losslessly GZIP compressed and stored in the `GZIP_COMPRESSED_DATA`
column.

## decompress_hdu_section#for:row_index, tile_slices in _iter_array_tiles( data_shape, tile_shape, first_tile_index, last_tile_index )/if:compressed_data_column[row_index][0] == 0/else/if:compression_type == "GZIP_2"/assign:tile_data {lead}
Decompress with GZIP_1 just to find the total number of
elements in the uncompressed data.
TODO: find a way to avoid doing this for all tiles

## compress_hdu {doc}

    Compress the data in a `~astropy.io.fits.CompImageHDU`.

    The input HDU is expected to have a uncompressed numpy array as it's
    ``.data`` attribute.

    Parameters
    ----------
    hdu : `astropy.io.fits.CompImageHDU`
        Input HDU to compress the data for.

    Returns
    -------
    nbytes : `int`
        The number of bytes of the heap.
    heap : `bytes`
        The bytes of the FITS table heap.
    

## compress_hdu#assign:tile_shape {lead}
TODO: This implementation is memory inefficient as it generates all the
compressed bytes before forming them into the heap, leading to 2x the
potential memory usage. Directly storing the compressed bytes into an
expanding heap would fix this.

## compress_hdu#for:irow, tile_slices in _iter_array_tiles(data_shape, tile_shape)/if:data.dtype.kind == "f" and quantize/assign:nan_mask {lead}
If there are any NaN values in the data, we should reset them to
a value that will not affect the quantization (an already existing
data value in the array) and we can then reset this after quantization
to ZBLANK and set the appropriate header keyword

## compress_hdu#for:irow, tile_slices in _iter_array_tiles(data_shape, tile_shape)/if:data.dtype.kind == "f" and quantize/if:any_nan/assign:data {lead}
Note that we need to copy here to avoid modifying the input array.

## compress_hdu#for:irow, tile_slices in _iter_array_tiles(data_shape, tile_shape)/if:data.dtype.kind == "f" and quantize/try/except:QuantizationFailedException/if:any_nan/assign:data[nan_mask] {lead}
reset NaN values since we will losslessly compress.

## compress_hdu#for:irow, tile_slices in _iter_array_tiles(data_shape, tile_shape)/if:data.dtype.kind == "f" and quantize/try/else/if:any_nan/assign:data[nan_mask] {lead}
For now, we just use the default ZBLANK value and assume
this is the same for all tiles. We could generalize this
to allow different ZBLANK values (for example if the data
includes this value by chance) and to allow different values
per tile, which is allowed by the FITS standard.

## compress_hdu#if:compression_type == "PLIO_1"~1 {lead}
For PLIO_1, the size of each heap element is a factor of two lower than
the real size - not clear if this is deliberate or bug somewhere.

## compress_hdu#if:compression_type == "PLIO_1"~2 {lead}
For PLIO_1, it looks like the compressed data is always stored big endian
