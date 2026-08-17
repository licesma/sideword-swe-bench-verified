---
style: plain
---

## GDALRaster {doc}

    Wrap a raster GDAL Data Source object.
    

## GDALRaster.__init__#if:isinstance(ds_input, str) and json_regex.match(ds_input) {lead}
Preprocess json inputs. This converts json strings to dictionaries,
which are parsed below the same way as direct dictionary inputs.

## GDALRaster.__init__#if:isinstance(ds_input, str) {lead}
If input is a valid file path, try setting file as source.

## GDALRaster._ptr {lead}
GDALOpen will auto-detect the data source type.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, bytes)/assign:self._write {lead}
Create a new raster in write mode.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, bytes)/assign:size {lead}
Get size of buffer.

## GDALRaster._ds_input {lead}
Pass data to ctypes, keeping a reference to the ctypes object so
that the vsimem file remains available until the GDALRaster is
deleted.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, bytes)/assign:vsi_path {lead}
Create random name to reference in vsimem filesystem.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, bytes)/call:capi.create_vsi_file_from_mem_buffer {lead}
Create vsimem file from buffer.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, bytes)/try {lead}
Open the new vsimem file as a GDALRaster.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, bytes)/try/except:GDALException/call:capi.unlink_vsi_file {lead}
Remove the broken file from the VSI filesystem.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/assign:self._write {lead}
A new raster needs to be created in write mode

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/assign:driver {lead}
Create driver (in memory by default)

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/if:driver.name != 'MEM' and 'name' not in ds_input {lead}
For out of memory drivers, check filename argument

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/if:'width' not in ds_input or 'height' not in ds_input {lead}
Check if width and height where specified

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/if:'srid' not in ds_input {lead}
Check if srid was specified

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/assign:papsz_options~1 {lead}
Create null terminated gdal options array.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/assign:papsz_options~2 {lead}
Convert papszlist to ctypes array.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/assign:self._ptr {lead}
Create GDAL Raster

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/for:i, band_input in enumerate(ds_input.get('bands', [])) {lead}
Set band data if provided

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/for:i, band_input in enumerate(ds_input.get('bands', []))/if:'nodata_value' in band_input/if:band.nodata_value is not None and ( 'data' not in band_input or 'size' in band_input or 'shape' in band_input) {lead}
Instantiate band filled with nodata values if only
partial input data has been provided.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/for:i, band_input in enumerate(ds_input.get('bands', []))/call:band.data {lead}
Set band data values from input.

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/assign:self.srs {lead}
Set SRID

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, dict)/if:'origin' in ds_input {lead}
Set additional properties if provided

## GDALRaster.__init__#if:isinstance(ds_input, str)/elif:isinstance(ds_input, c_void_p)/assign:self._ptr {lead}
Instantiate the object using an existing pointer to a gdal raster.

## GDALRaster.__del__#if:self.is_vsi_based/call:capi.unlink_vsi_file {lead}
Remove the temporary file from the VSI in-memory filesystem.

## GDALRaster.__repr__ {doc}

        Short-hand representation because WKB may be very large.
        

## GDALRaster._flush {doc}

        Flush all data from memory into the source file if it exists.
        The data that needs flushing are geotransforms, coordinate systems,
        nodata_values and pixel values. This function will be called
        automatically wherever it is needed.
        

## GDALRaster._flush#if:not self._write {lead}
Raise an Exception if the value is being changed in read mode.

## GDALRaster.vsi_buffer#assign:out_length {lead}
Prepare an integer that will contain the buffer length.

## GDALRaster.vsi_buffer#assign:dat {lead}
Get the data using the vsi file name.

## GDALRaster.vsi_buffer#return {lead}
Read the full buffer pointer.

## GDALRaster.name {doc}

        Return the name of this raster. Corresponds to filename
        for file-based rasters.
        

## GDALRaster.driver {doc}

        Return the GDAL Driver used for this raster.
        

## GDALRaster.width {doc}

        Width (X axis) in pixels.
        

## GDALRaster.height {doc}

        Height (Y axis) in pixels.
        

## GDALRaster.srs~1 {doc}

        Return the SpatialReference used in this GDALRaster.
        

## GDALRaster.srs~2 {doc}

        Set the spatial reference used in this GDALRaster. The input can be
        a SpatialReference or any parameter accepted by the SpatialReference
        constructor.
        

## GDALRaster.srid~1 {doc}

        Shortcut to access the srid of this GDALRaster.
        

## GDALRaster.srid~2 {doc}

        Shortcut to set this GDALRaster's srs from an srid.
        

## GDALRaster.geotransform~1 {doc}

        Return the geotransform of the data source.
        Return the default geotransform if it does not exist or has not been
        set previously. The default is [0.0, 1.0, 0.0, 0.0, 0.0, -1.0].
        

## GDALRaster.geotransform~1#assign:gtf {lead}
Create empty ctypes double array for data

## GDALRaster.geotransform~2 {doc}
Set the geotransform for the data source.

## GDALRaster.geotransform~2#assign:values {lead}
Create ctypes double array with input and write data

## GDALRaster.origin {doc}

        Coordinates of the raster origin.
        

## GDALRaster.scale {doc}

        Pixel scale in units of the raster projection.
        

## GDALRaster.skew {doc}

        Skew of pixels (rotation parameters).
        

## GDALRaster.extent {doc}

        Return the extent as a 4-tuple (xmin, ymin, xmax, ymax).
        

## GDALRaster.extent#assign:xval {lead}
Calculate boundary values based on scale and size

## GDALRaster.extent#assign:xmin {lead}
Calculate min and max values

## GDALRaster.warp {doc}

        Return a warped GDALRaster with the given input characteristics.

        The input is expected to be a dictionary containing the parameters
        of the target raster. Allowed values are width, height, SRID, origin,
        scale, skew, datatype, driver, and name (filename).

        By default, the warp functions keeps all parameters equal to the values
        of the original source raster. For the name of the target raster, the
        name of the source raster will be used and appended with
        _copy. + source_driver_name.

        In addition, the resampling algorithm can be specified with the "resampling"
        input parameter. The default is NearestNeighbor. For a list of all options
        consult the GDAL_RESAMPLE_ALGORITHMS constant.
        

## GDALRaster.warp#call:ds_input.setdefault~1 {lead}
Get the parameters defining the geotransform, srid, and size of the raster

## GDALRaster.warp#call:ds_input.setdefault~7 {lead}
Get the driver, name, and datatype of the target raster

## GDALRaster.warp#assign:ds_input['bands'] {lead}
Instantiate raster bands filled with nodata values.

## GDALRaster.warp#assign:target {lead}
Create target raster

## GDALRaster.warp#assign:algorithm {lead}
Select resampling algorithm

## GDALRaster.warp#call:capi.reproject_image {lead}
Reproject image

## GDALRaster.warp#call:target._flush {lead}
Make sure all data is written to file

## GDALRaster.clone {doc}
Return a clone of this GDALRaster.

## GDALRaster.transform {doc}

        Return a copy of this raster reprojected into the given spatial
        reference system.
        

## GDALRaster.transform#assign:algorithm {lead}
Convert the resampling algorithm name into an algorithm id

## GDALRaster.transform#assign:target~1 {lead}
Create warped virtual dataset in the target reference system

## GDALRaster.transform#assign:data {lead}
Construct the target warp dictionary from the virtual raster

## GDALRaster.transform#if:driver {lead}
Set the driver and filepath if provided

## GDALRaster.transform#return {lead}
Warp the raster into new srid

## GDALRaster.info {doc}

        Return information about this raster in a string format equivalent
        to the output of the gdalinfo command line utility.
        
