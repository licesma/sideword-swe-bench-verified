---
style: plain
---

## GDALBand {doc}

    Wrap a GDAL raster band, needs to be obtained from a GDALRaster object.
    

## GDALBand._flush {doc}

        Call the flush method on the Band's parent raster and force a refresh
        of the statistics attribute when requested the next time.
        

## GDALBand.description {doc}

        Return the description string of the band.
        

## GDALBand.width {doc}

        Width (X axis) in pixels of the band.
        

## GDALBand.height {doc}

        Height (Y axis) in pixels of the band.
        

## GDALBand.pixel_count {doc}

        Return the total number of pixels in this band.
        

## GDALBand.statistics {doc}

        Compute statistics on the pixel values of this band.

        The return value is a tuple with the following structure:
        (minimum, maximum, mean, standard deviation).

        If approximate=True, the statistics may be computed based on overviews
        or a subset of image tiles.

        If refresh=True, the statistics will be computed from the data directly,
        and the cache will be updated where applicable.

        For empty bands (where all pixel values are nodata), all statistics
        values are returned as None.

        For raster formats using Persistent Auxiliary Metadata (PAM) services,
        the statistics might be cached in an auxiliary file.
        

## GDALBand.statistics#assign:smin, smax, smean, sstd {lead}
Prepare array with arguments for capi function

## GDALBand.statistics#if:refresh or self._stats_refresh/else/assign:force {lead}
Add additional argument to force computation if there is no
existing PAM file to take the values from.

## GDALBand.statistics#try {lead}
Computation of statistics fails for empty bands.

## GDALBand.min {doc}

        Return the minimum pixel value for this band.
        

## GDALBand.max {doc}

        Return the maximum pixel value for this band.
        

## GDALBand.mean {doc}

        Return the mean of all pixel values of this band.
        

## GDALBand.std {doc}

        Return the standard deviation of all pixel values of this band.
        

## GDALBand.nodata_value~1 {doc}

        Return the nodata value for this band, or None if it isn't set.
        

## GDALBand.nodata_value~1#assign:nodata_exists {lead}
Get value and nodata exists flag

## GDALBand.nodata_value~1#if:not nodata_exists/elif:self.datatype() in GDAL_INTEGER_TYPES {lead}
If the pixeltype is an integer, convert to int

## GDALBand.nodata_value~2 {doc}

        Set the nodata value for this band.
        

## GDALBand.datatype {doc}

        Return the GDAL Pixel Datatype for this band.
        

## GDALBand.color_interp {doc}
Return the GDAL color interpretation for this band.

## GDALBand.data {doc}

        Read or writes pixel values for this band. Blocks of data can
        be accessed by specifying the width, height and offset of the
        desired block. The same specification can be used to update
        parts of a raster by providing an array of values.

        Allowed input data types are bytes, memoryview, list, tuple, and array.
        

## GDALBand.data#assign:ctypes_array {lead}
Create ctypes type array generator

## GDALBand.data#if:data is None~1/assign:access_flag {lead}
Set read mode

## GDALBand.data#if:data is None~1/assign:data_array {lead}
Prepare empty ctypes array

## GDALBand.data#if:data is None~1/else/assign:access_flag {lead}
Set write mode

## GDALBand.data#if:data is None~1/else/if:isinstance(data, (bytes, memoryview)) or (numpy and isinstance(data, numpy.ndarray)) {lead}
Instantiate ctypes array holding the input data

## GDALBand.data#call:capi.band_io {lead}
Access band

## GDALBand.data#if:data is None~2 {lead}
Return data as numpy array if possible, otherwise as list

## GDALBand.data#if:data is None~2/if:as_memoryview/elif:numpy/return {lead}
reshape() needs a reshape parameter with the height first.
