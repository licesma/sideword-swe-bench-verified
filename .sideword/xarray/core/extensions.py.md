---
style: numpy
---

## AccessorRegistrationWarning {doc}
Warning for conflicts in accessor registration.

## _CachedAccessor {doc}
Custom property-like object (descriptor) for caching accessors.

## _CachedAccessor.__get__#if:obj is None/return {lead}
we're accessing the attribute of the class, i.e., Dataset.geo

## _CachedAccessor.__get__#try~1 {lead}
Use the same dict as @pandas.util.cache_readonly.
It must be explicitly declared in obj.__slots__.

## _CachedAccessor.__get__#try~3/except:AttributeError/raise:RuntimeError {lead}
__getattr__ on data object will swallow any AttributeErrors
raised when initializing the accessor, so we need to raise as
something else (GH933):

## register_dataarray_accessor {doc}
Register a custom accessor on xarray.DataArray objects.

    Parameters
    ----------
    name : str
        Name under which the accessor should be registered. A warning is issued
        if this name conflicts with a preexisting attribute.

    See Also
    --------
    register_dataset_accessor
    
