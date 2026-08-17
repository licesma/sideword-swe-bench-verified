---
style: plain
---

## _endian_lookup {lead}
This lookup table maps from dtype.byteorder to a readable endian
string used by netCDF4.

## BaseNetCDF4Array.__init__#if:dtype is str/assign:dtype {lead}
use object dtype because that's the only way in numpy to
represent variable length strings; it also prevents automatic
string concatenation via conventions.decode_cf_variable

## NetCDF4ArrayWrapper.get_array#with:suppress(AttributeError) {lead}
only added in netCDF4-python v1.2.8

## NetCDF4ArrayWrapper._getitem#try/except:IndexError/assign:msg {lead}
Catch IndexError in netCDF4 and return a more informative
error message.  This is most often called when an unsorted
indexer is used before the data is loaded from disk.

## _nc4_require_group#if:group in {None, "", "/"}/return {lead}
use the root group

## _nc4_require_group#if:group in {None, "", "/"}/else/if:not isinstance(group, str) {lead}
make sure it's a string

## _nc4_require_group#if:group in {None, "", "/"}/else/assign:path {lead}
support path-like syntax

## _nc4_require_group#if:group in {None, "", "/"}/else/for:key in path/try/except:KeyError/if:mode != "r"/else/raise:OSError {lead}
wrap error to provide slightly more helpful message

## _ensure_fill_value_valid#if:data.dtype.kind == "S" and "_FillValue" in attributes {lead}
work around for netCDF4/scipy issue where _FillValue has the wrong type:
https://github.com/Unidata/netcdf4-python/issues/271

## _force_native_endianness#if:var.dtype.byteorder not in ["=", "|"] {lead}
possible values for byteorder are:
    =    native
    <    little-endian
    >    big-endian
    |    not applicable
Below we check if the data type is not native or NA

## _force_native_endianness#if:var.dtype.byteorder not in ["=", "|"]/assign:data {lead}
if endianness is specified explicitly, convert to the native type

## _force_native_endianness#if:var.dtype.byteorder not in ["=", "|"]/call:var.encoding.pop {lead}
if endian exists, remove it from the encoding.

## _force_native_endianness#if:var.encoding.get("endian", "native") != "native" {lead}
check to see if encoding has a value for endian its 'native'

## _extract_nc4_variable_encoding#if:not raise_on_invalid and encoding.get("chunksizes") is not None/assign:chunksizes {lead}
It's possible to get encoded chunksizes larger than a dimension size
if the original file had an unlimited dimension. This is problematic
if the new file no longer has an unlimited dimension.

## NetCDF4DataStore {doc}
Store for reading and writing data via the Python-NetCDF4 library.

    This store supports NetCDF3, NetCDF4 and OpenDAP datasets.
    

## NetCDF4DataStore.open_store_variable#assign:encoding {lead}
netCDF4 specific encoding; save _FillValue for later

## NetCDF4DataStore.open_store_variable#call:pop_to {lead}
TODO: figure out how to round-trip "endian-ness" without raising
warnings from netCDF4
encoding['endian'] = var.endian()

## NetCDF4DataStore.open_store_variable#assign:encoding["source"] {lead}
save source so __repr__ can detect if it's local or not

## NetCDF4DataStore.set_attribute#if:_is_list_of_strings(value)/call:self.ds.setncattr_string {lead}
encode as NC_STRING if attr is list of strings

## NetCDF4BackendEntrypoint {doc}

    Backend for netCDF files based on the netCDF4 package.

    It can open ".nc", ".nc4", ".cdf" files and will be choosen
    as default for these files.

    Additionally it can open valid HDF5 files, see
    https://h5netcdf.org/#invalid-netcdf-files for more info.
    It will not be detected as valid backend for such files, so make
    sure to specify ``engine="netcdf4"`` in ``open_dataset``.

    For more information about the underlying library, visit:
    https://unidata.github.io/netcdf4-python

    See Also
    --------
    backends.NetCDF4DataStore
    backends.H5netcdfBackendEntrypoint
    backends.ScipyBackendEntrypoint
    

## NetCDF4BackendEntrypoint.guess_can_open#if:magic_number is not None/return {lead}
netcdf 3 or HDF5
