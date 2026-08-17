---
style: numpy
---

## PydapArrayWrapper._getitem#assign:array {lead}
pull the data from the array attribute if possible, to avoid
downloading coordinate data twice

## PydapArrayWrapper._getitem#assign:axis {lead}
in some cases, pydap doesn't squeeze axes automatically like numpy

## _fix_attributes#for:k in list(attributes)/if:k.lower() == "global" or k.lower().endswith("_global")/call:attributes.update {lead}
move global attributes to the top level, like the netcdf-C
DAP client

## _fix_attributes#for:k in list(attributes)/if:k.lower() == "global" or k.lower().endswith("_global")/elif:is_dict_like(attributes[k])/call:attributes.update {lead}
Make Hierarchical attributes to a single level with a
dot-separated key

## PydapDataStore {doc}
Store for accessing OpenDAP datasets with pydap.

    This store provides an alternative way to access OpenDAP datasets that may
    be useful if the netCDF4 library is not available.
    

## PydapDataStore.__init__ {doc}

        Parameters
        ----------
        ds : pydap DatasetType
        

## PydapBackendEntrypoint {doc}

    Backend for steaming datasets over the internet using
    the Data Access Protocol, also known as DODS or OPeNDAP
    based on the pydap package.

    This backend is selected by default for urls.

    For more information about the underlying library, visit:
    https://www.pydap.org

    See Also
    --------
    backends.PydapDataStore
    
