---
style: plain
---

## _decode_attrs#return {lead}
don't decode _FillValue from bytes -> unicode, because we want to ensure
that its type matches the data exactly

## ScipyArrayWrapper.__getitem__#assign:copy {lead}
Copy data if the source file is mmapped. This makes things consistent
with the netCDF4 library by ensuring we can safely read arrays even
after closing associated files.

## ScipyArrayWrapper.__setitem__#with:self.datastore.lock/try/except:TypeError/if:key is Ellipsis/assign:data[:] {lead}
workaround for GH: scipy/scipy#6880

## _open_scipy_netcdf#if:isinstance(filename, str) and filename.endswith(".gz") {lead}
if the string ends with .gz, then gunzip and open as netcdf file

## _open_scipy_netcdf#if:isinstance(filename, str) and filename.endswith(".gz")/try/except:TypeError/assign:errmsg {lead}
TODO: gzipped loading only works with NetCDF3 files.

## _open_scipy_netcdf#if:isinstance(filename, bytes) and filename.startswith(b"CDF")/assign:filename {lead}
it's a NetCDF3 bytestring

## _open_scipy_netcdf#try/except:TypeError {trail}
netcdf3 message is obscure in this case

## ScipyDataStore {doc}
Store for reading and writing data via scipy.io.netcdf.

    This store has the advantage of being able to be initialized with a
    StringIO object, allow for serialization without writing to disk.

    It only supports the NetCDF3 file-format.
    

## ScipyDataStore.prepare_variable#if:name not in self.ds.variables {lead}
nb. this still creates a numpy array in all memory, even though we
don't write the data yet; scipy.io.netcdf does not not support
incremental writes.

## ScipyBackendEntrypoint {doc}

    Backend for netCDF files based on the scipy package.

    It can open ".nc", ".nc4", ".cdf" and ".gz" files but will only be
    selected as the default if the "netcdf4" and "h5netcdf" engines are
    not available. It has the advantage that is is a lightweight engine
    that has no system requirements (unlike netcdf4 and h5netcdf).

    Additionally it can open gizp compressed (".gz") files.

    For more information about the underlying library, visit:
    https://docs.scipy.org/doc/scipy/reference/generated/scipy.io.netcdf_file.html

    See Also
    --------
    backends.ScipyDataStore
    backends.NetCDF4BackendEntrypoint
    backends.H5netcdfBackendEntrypoint
    
