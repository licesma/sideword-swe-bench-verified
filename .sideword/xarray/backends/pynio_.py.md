---
style: plain
---

## NCL_LOCK {lead}
PyNIO can invoke netCDF libraries internally
Add a dedicated lock just in case NCL as well isn't thread-safe.

## NioDataStore {doc}
Store for accessing datasets via PyNIO

## NioDataStore.__init__#call:self.ds.set_option {lead}
xarray provides its own support for FillValue,
so turn off PyNIO's support for the same.

## PynioBackendEntrypoint {doc}

    PyNIO backend

        .. deprecated:: 0.20.0

        Deprecated as PyNIO is no longer supported. See
        https://github.com/pydata/xarray/issues/4491 for more information
    
