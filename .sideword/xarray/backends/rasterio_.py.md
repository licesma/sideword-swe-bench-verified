---
style: numpy
---

## RASTERIO_LOCK {lead}
TODO: should this be GDAL_LOCK instead?

## RasterioArrayWrapper {doc}
A wrapper around rasterio dataset objects

## RasterioArrayWrapper.__init__#assign:riods {lead}
cannot save riods as an attribute: this would break pickleability

## RasterioArrayWrapper._get_indexer {doc}
 Get indexer for rasterio array.

        Parameter
        ---------
        key: tuple of int

        Returns
        -------
        band_key: an indexer for the 1st dimension
        window: two tuples. Each consists of (start, stop).
        squeeze_axis: axes to be squeezed
        np_ind: indexer for loaded numpy array

        See also
        --------
        indexing.decompose_indexer
        

## RasterioArrayWrapper._get_indexer#assign:band_key~1 {lead}
bands cannot be windowed but they can be listed

## RasterioArrayWrapper._get_indexer#if:isinstance(band_key, slice) {lead}
bands (axis=0) cannot be windowed but they can be listed

## RasterioArrayWrapper._get_indexer#assign:band_key~2 {lead}
be sure we give out a list

## RasterioArrayWrapper._get_indexer#if:isinstance(band_key, list) {trail}
if band_key is not a scalar

## RasterioArrayWrapper._get_indexer#assign:window {lead}
but other dims can only be windowed

## RasterioArrayWrapper._get_indexer#for:i, (k, n) in enumerate(zip(key[1:], self.shape[1:]))/if:isinstance(k, slice)/assign:start, stop, step {lead}
step is always positive. see indexing.decompose_indexer

## RasterioArrayWrapper._get_indexer#for:i, (k, n) in enumerate(zip(key[1:], self.shape[1:]))/if:isinstance(k, slice)/elif:is_scalar(k)/call:squeeze_axis.append {lead}
windowed operations will always return an array
we will have to squeeze it later

## RasterioArrayWrapper._get_indexer#if:isinstance(key[1], np.ndarray) and isinstance(key[2], np.ndarray)/assign:np_inds[-2:] {lead}
do outer-style indexing

## RasterioArrayWrapper._getitem#if:not band_key or any(start == stop for (start, stop) in window)/assign:shape {lead}
no need to do IO

## _parse_envi {doc}
Parse ENVI metadata into Python data structures.

    See the link for information on the ENVI header file format:
    http://www.harrisgeospatial.com/docs/enviheaderfiles.html

    Parameters
    ----------
    meta : dict
        Dictionary of keys and str values to parse, as returned by the rasterio
        tags(ns='ENVI') call.

    Returns
    -------
    parsed_meta : dict
        Dictionary containing the original keys and the parsed values

    

## open_rasterio {doc}
Open a file with rasterio (experimental).

    This should work with any file that rasterio can open (most often:
    geoTIFF). The x and y coordinates are generated automatically from the
    file's geoinformation, shifted to the center of each pixel (see
    `"PixelIsArea" Raster Space
    <http://web.archive.org/web/20160326194152/http://remotesensing.org/geotiff/spec/geotiff2.5.html#2.5.2>`_
    for more information).

    You can generate 2D coordinates from the file's attributes with::

        from affine import Affine
        da = xr.open_rasterio('path_to_file.tif')
        transform = Affine.from_gdal(*da.attrs['transform'])
        nx, ny = da.sizes['x'], da.sizes['y']
        x, y = np.meshgrid(np.arange(nx)+0.5, np.arange(ny)+0.5) * transform


    Parameters
    ----------
    filename : str, rasterio.DatasetReader, or rasterio.WarpedVRT
        Path to the file to open. Or already open rasterio dataset.
    parse_coordinates : bool, optional
        Whether to parse the x and y coordinates out of the file's
        ``transform`` attribute or not. The default is to automatically
        parse the coordinates only if they are rectilinear (1D).
        It can be useful to set ``parse_coordinates=False``
        if your files are very large or if you don't need the coordinates.
    chunks : int, tuple or dict, optional
        Chunk sizes along each dimension, e.g., ``5``, ``(5, 5)`` or
        ``{'x': 5, 'y': 5}``. If chunks is provided, it used to load the new
        DataArray into a dask array.
    cache : bool, optional
        If True, cache data loaded from the underlying datastore in memory as
        NumPy arrays when accessed to avoid reading from the underlying data-
        store multiple times. Defaults to True unless you specify the `chunks`
        argument to use dask, in which case it defaults to False.
    lock : False, True or threading.Lock, optional
        If chunks is provided, this argument is passed on to
        :py:func:`dask.array.from_array`. By default, a global lock is
        used to avoid issues with concurrent access to the same file when using
        dask's multithreaded backend.

    Returns
    -------
    data : DataArray
        The newly created DataArray.
    

## open_rasterio#if:riods.count < 1 {lead}
Get bands

## open_rasterio#if:riods.transform.is_rectilinear {lead}
Get coordinates

## open_rasterio#if:riods.transform.is_rectilinear/assign:parse {lead}
1d coordinates

## open_rasterio#if:riods.transform.is_rectilinear/if:parse/assign:x, _ {lead}
xarray coordinates are pixel centered

## open_rasterio#if:riods.transform.is_rectilinear/else/assign:parse {lead}
2d coordinates

## open_rasterio#assign:attrs {lead}
Attributes

## open_rasterio#assign:attrs["transform"] {lead}
Affine transformation matrix (always available)
This describes coefficients mapping pixel coordinates to CRS
For serialization store as tuple of 6 floats, the last row being
always (0, 0, 1) per definition (see
https://github.com/sgillies/affine)

## open_rasterio#if:hasattr(riods, "crs") and riods.crs/try {lead}
CRS is a dict-like object specific to rasterio
If CRS is not None, we convert it back to a PROJ4 string using
rasterio itself

## open_rasterio#if:hasattr(riods, "res")/assign:attrs["res"] {lead}
(width, height) tuple of pixels in units of CRS

## open_rasterio#if:hasattr(riods, "is_tiled")/assign:attrs["is_tiled"] {lead}
Is the TIF tiled? (bool)
We cast it to an int for netCDF compatibility

## open_rasterio#if:hasattr(riods, "nodatavals")/assign:attrs["nodatavals"] {lead}
The nodata values for the raster bands

## open_rasterio#if:hasattr(riods, "scales")/assign:attrs["scales"] {lead}
The scale values for the raster bands

## open_rasterio#if:hasattr(riods, "offsets")/assign:attrs["offsets"] {lead}
The offset values for the raster bands

## open_rasterio#if:hasattr(riods, "descriptions") and any(riods.descriptions)/assign:attrs["descriptions"] {lead}
Descriptions for each dataset band

## open_rasterio#if:hasattr(riods, "units") and any(riods.units)/assign:attrs["units"] {lead}
A list of units string for each dataset band

## open_rasterio#assign:parsers {lead}
Parse extra metadata from tags, if supported

## open_rasterio#if:driver in parsers/for:k, v in meta.items()/if:isinstance(v, (list, np.ndarray)) and len(v) == riods.count {lead}
Add values as coordinates if they match the band count,
as attributes otherwise

## open_rasterio#assign:data~2 {lead}
this lets you write arrays loaded with rasterio

## open_rasterio#if:chunks is not None/try {lead}
augment the token with the file modification time

## open_rasterio#if:chunks is not None/try/except:OSError/assign:mtime {lead}
the filename is probably an s3 bucket rather than a regular file

## open_rasterio#assign:result._file_obj {lead}
Make the file closeable
