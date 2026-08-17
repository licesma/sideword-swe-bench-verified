---
style: numpy
---

## <module>#if:LooseVersion(dask_version) >= LooseVersion("2.0.0")/else/import:numbers {lead}
Copied from dask v2.4.0
Used under the terms of Dask's license, see licenses/DASK_LICENSE.

## meta_from_array {doc}
 Normalize an array to appropriate meta object

        Parameters
        ----------
        x: array-like, callable
        Either an object that looks sufficiently like a Numpy array,
        or a callable that accepts shape and dtype keywords
        ndim: int
        Number of dimensions of the array
        dtype: Numpy dtype
        A valid input for ``np.dtype``

        Returns
        -------
        array-like with zero elements of the correct dtype
        

## meta_from_array#if:hasattr(x, "_meta") and isinstance(x, dask_array_type) {lead}
If using x._meta, x must be a Dask Array, some libraries (e.g. zarr)
implement a _meta attribute that are incompatible with Dask Array._meta

## _validate_pad_output_shape {doc}
 Validates the output shape of dask.array.pad, raising a RuntimeError if they do not match.
    In the current versions of dask (2.2/2.4), dask.array.pad with mode='reflect' sometimes returns
    an invalid shape.
    

## _validate_pad_output_shape#if:isint(pad_width)/else/raise:ValueError {lead}
unreachable: dask.array.pad should already have thrown an error

## pad#if:mode == "mean" and issubclass(array.dtype.type, np.integer) {lead}
workaround for inconsistency between numpy and dask: https://github.com/dask/dask/issues/5303

## median {lead}
Copied from dask v2.8.1
Used under the terms of Dask's license, see licenses/DASK_LICENSE.

## median {doc}

        This works by automatically chunking the reduced axes to a single chunk
        and then calling ``numpy.median`` function across the remaining dimensions
        

## nanmedian {doc}

        This works by automatically chunking the reduced axes to a single chunk
        and then calling ``numpy.nanmedian`` function across the remaining dimensions
        
