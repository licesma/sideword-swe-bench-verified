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
