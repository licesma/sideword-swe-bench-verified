---
style: plain
---

## H5NetCDFArrayWrapper._getitem#assign:key {lead}
h5py requires using lists for fancy indexing:
https://github.com/h5py/h5py/issues/992

## _read_attributes#assign:attrs {lead}
GH451
to ensure conventions decoding works properly on Python 3, decode all
bytes attributes to strings

## H5NetCDFStore {doc}
Store for reading and writing data via h5netcdf

## H5NetCDFStore._filename {lead}
todo: utilizing find_root_and_group seems a bit clunky
 making filename available on h5netcdf.Group seems better

## H5NetCDFStore.open_store_variable#assign:encoding {lead}
netCDF4 specific encoding

## H5NetCDFStore.open_store_variable#if:var.compression == "gzip" {lead}
Convert h5py-style compression options to NetCDF4-Python
style, if possible

## H5NetCDFStore.open_store_variable#assign:encoding["source"] {lead}
save source so __repr__ can detect if it's local or not

## H5NetCDFStore.open_store_variable#if:vlen_dtype is str/elif:vlen_dtype is not None/pass {lead}
xarray doesn't support writing arbitrary vlen dtypes yet.

## H5NetCDFStore.prepare_variable#if:encoding.pop("zlib", False) {lead}
Convert from NetCDF4-Python style compression settings to h5py style
If both styles are used together, h5py takes precedence
If set_encoding=True, raise ValueError in case of mismatch

## H5NetCDFStore.prepare_variable#if:variable.shape {lead}
Do not apply compression, filters or chunking to scalars.

## H5netcdfBackendEntrypoint {doc}

    Backend for netCDF files based on the h5netcdf package.

    It can open ".nc", ".nc4", ".cdf" files but will only be
    selected as the default if the "netcdf4" engine is not available.

    Additionally it can open valid HDF5 files, see
    https://h5netcdf.org/#invalid-netcdf-files for more info.
    It will not be detected as valid backend for such files, so make
    sure to specify ``engine="h5netcdf"`` in ``open_dataset``.

    For more information about the underlying library, visit:
    https://h5netcdf.org

    See Also
    --------
    backends.H5NetCDFStore
    backends.NetCDF4BackendEntrypoint
    backends.ScipyBackendEntrypoint
    
