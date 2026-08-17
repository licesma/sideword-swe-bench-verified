---
style: numpy
---

## DIMENSION_KEY {lead}
need some special secret attributes to tell us the dimensions

## encode_zarr_attr_value {doc}

    Encode a attribute value as something that can be serialized as json

    Many xarray datasets / variables have numpy arrays and values. This
    function handles encoding / decoding of such items.

    ndarray -> list
    scalar array -> scalar
    other -> other (no change)
    

## encode_zarr_attr_value#if:isinstance(value, np.ndarray)/elif:isinstance(value, np.generic) {lead}
this checks if it's a scalar number

## ZarrArrayWrapper.__getitem__#if:isinstance(key, indexing.BasicIndexer)/else {post}
if self.ndim == 0:
could possibly have a work-around for 0d data here

## _determine_zarr_chunks {doc}

    Given encoding chunks (possibly None or []) and variable chunks
    (possibly None or []).
    

## _determine_zarr_chunks#if:not var_chunks and not enc_chunks {lead~1}
zarr chunk spec:
chunks : int or tuple of ints, optional
  Chunk shape. If not provided, will be guessed from shape and dtype.

## _determine_zarr_chunks#if:not var_chunks and not enc_chunks {lead~2}
if there are no chunks in encoding and the variable data is a numpy
array, then we let zarr use its own heuristics to pick the chunks

## _determine_zarr_chunks#if:var_chunks and not enc_chunks {lead}
if there are no chunks in encoding but there are dask chunks, we try to
use the same chunks in zarr
However, zarr chunks needs to be uniform for each array
http://zarr.readthedocs.io/en/latest/spec/v1.html#chunks
while dask chunks can be variable sized
http://dask.pydata.org/en/latest/array-design.html#chunks

## _determine_zarr_chunks#if:var_chunks and not enc_chunks/return {lead}
return the first chunk for each dimension

## _determine_zarr_chunks#if:isinstance(enc_chunks, integer_types) {lead}
from here on, we are dealing with user-specified chunks in encoding
zarr allows chunks to be an integer, in which case it uses the same chunk
size on each dimension.
Here we re-implement this expansion ourselves. That makes the logic of
checking chunk compatibility easier

## _determine_zarr_chunks#if:len(enc_chunks_tuple) != ndim/return {lead}
throw away encoding chunks, start over

## _determine_zarr_chunks#if:not var_chunks {lead}
if there are chunks in encoding and the variable data is a numpy array,
we use the specified chunks

## _determine_zarr_chunks#if:var_chunks and enc_chunks_tuple {lead}
the hard case
DESIGN CHOICE: do not allow multiple dask chunks on a single zarr chunk
this avoids the need to get involved in zarr synchronization / locking
From zarr docs:
 "If each worker in a parallel computation is writing to a separate
  region of the array, and if region boundaries are perfectly aligned
  with chunk boundaries, then no synchronization is required."
TODO: incorporate synchronizer to allow writes from multiple dask
threads

## _get_zarr_dims_and_attrs#try {lead}
Zarr arrays do not have dimensions. To get around this problem, we add
an attribute that specifies the dimension. We have to hide this attribute
when we send the attributes to the user.
zarr_obj can be either a zarr group or zarr array

## _get_zarr_dims_and_attrs#try/assign:dimensions {lead}
Xarray-Zarr

## _get_zarr_dims_and_attrs#try/except:KeyError/assign:zarray_path {lead}
NCZarr defines dimensions through metadata in .zarray

## _get_zarr_dims_and_attrs#try/except:KeyError/try/assign:dimensions {lead}
NCZarr uses Fully Qualified Names

## extract_zarr_variable_encoding {doc}

    Extract zarr encoding dictionary from xarray Variable

    Parameters
    ----------
    variable : Variable
    raise_on_invalid : bool, optional

    Returns
    -------
    encoding : dict
        Zarr encoding for `variable`
    

## encode_zarr_variable {lead}
Function below is copied from conventions.encode_cf_variable.
The only change is to raise an error for object dtypes.

## encode_zarr_variable {doc}

    Converts an Variable into an Variable which follows some
    of the CF conventions:

        - Nans are masked using _FillValue (or the deprecated missing_value)
        - Rescaling via: scale_factor and add_offset
        - datetimes are converted to the CF 'units since time' format
        - dtype encodings are enforced.

    Parameters
    ----------
    var : Variable
        A variable holding un-encoded data.

    Returns
    -------
    out : Variable
        A variable which has been encoded as described above.
    

## encode_zarr_variable#assign:coder {lead}
zarr allows unicode, but not variable-length strings, so it's both
simpler and more compact to always encode as UTF-8 explicitly.
TODO: allow toggling this explicitly via dtype in encoding.

## _validate_existing_dims#for:dim, size in existing_var.sizes.items()/if:region is not None and dim in region/assert:stride == 1 {trail}
region was already validated

## _put_attrs {doc}
Raise a more informative error message for invalid attrs.

## ZarrStore {doc}
Store for reading and writing data via zarr

## ZarrStore.open_group#if:isinstance(store, os.PathLike) {lead}
zarr doesn't support pathlib.Path objects yet. zarr-python#601

## ZarrStore.open_group#if:zarr_version is None/assign:zarr_version {lead}
default to 2 if store doesn't specify it's version (e.g. a path)

## ZarrStore.open_group#if:consolidated is None/elif:consolidated/assign:zarr_group {lead}
TODO: an option to pass the metadata_key keyword

## ZarrStore.ds#return {lead}
TODO: consider deprecating this in favor of zarr_group

## ZarrStore.open_store_variable#call:attributes.pop {lead}
TODO: this should not be needed once
https://github.com/zarr-developers/zarr-python/issues/1269 is resolved.

## ZarrStore.open_store_variable#if:getattr(zarr_array, "fill_value") is not None {lead}
_FillValue needs to be in attributes, not encoding, so it will get
picked up by decode_cf

## ZarrStore.store {doc}

        Top level method for putting data on this store, this method:
          - encodes variables/attributes
          - sets dimensions
          - sets variables

        Parameters
        ----------
        variables : dict-like
            Dictionary of key/value (variable name / xr.Variable) pairs
        attributes : dict-like
            Dictionary of key/value (attribute name / attribute) pairs
        check_encoding_set : list-like
            List of variables that should be checked for invalid encoding
            values
        writer : ArrayWriter
        unlimited_dims : list-like
            List of dimension names that should be treated as unlimited
            dimensions.
            dimension on which the zarray will be appended
            only needed in append mode
        

## ZarrStore.store#if:existing_variable_names/assign:existing_vars, _, _ {lead}
Decode variables directly, without going via xarray.Dataset to
avoid needing to load index variables into memory.
TODO: consider making loading indexes lazy again?

## ZarrStore.store#if:existing_variable_names/assign:vars_with_encoding {lead}
Modified variables must use the same encoding as the store.

## ZarrStore.set_variables {doc}

        This provides a centralized method to set the variables on the data
        store.

        Parameters
        ----------
        variables : dict-like
            Dictionary of key/value (variable name / xr.Variable) pairs
        check_encoding_set : list-like
            List of variables that should be checked for invalid encoding
            values
        writer
        unlimited_dims : list-like
            List of dimension names that should be treated as unlimited
            dimensions.
        

## ZarrStore.set_variables#for:vn, v in variables.items()/if:name in self.zarr_group/assign:zarr_array {lead}
existing variable
TODO: if mode="a", consider overriding the existing variable
metadata. This would need some case work properly with region
and append_dim.

## ZarrStore.set_variables#for:vn, v in variables.items()/if:name in self.zarr_group/else/assign:encoding {lead}
new variable

## ZarrStore.set_variables#for:vn, v in variables.items()/if:name in self.zarr_group/else/assign:encoded_attrs[DIMENSION_KEY] {lead}
the magic for storing the hidden dimension data

## ZarrStore.set_variables#for:vn, v in variables.items()/if:self._append_dim is not None and self._append_dim in dims/assign:append_axis {lead}
resize existing variable

## open_zarr {doc}
Load and decode a dataset from a Zarr store.

    The `store` object should be a valid store for a Zarr group. `store`
    variables must contain dimension metadata encoded in the
    `_ARRAY_DIMENSIONS` attribute or must have NCZarr format.

    Parameters
    ----------
    store : MutableMapping or str
        A MutableMapping where a Zarr Group has been stored or a path to a
        directory in file system where a Zarr DirectoryStore has been stored.
    synchronizer : object, optional
        Array synchronizer provided to zarr
    group : str, optional
        Group path. (a.k.a. `path` in zarr terminology.)
    chunks : int or dict or tuple or {None, 'auto'}, optional
        Chunk sizes along each dimension, e.g., ``5`` or
        ``{'x': 5, 'y': 5}``. If `chunks='auto'`, dask chunks are created
        based on the variable's zarr chunks. If `chunks=None`, zarr array
        data will lazily convert to numpy arrays upon access. This accepts
        all the chunk specifications as Dask does.
    overwrite_encoded_chunks : bool, optional
        Whether to drop the zarr chunks encoded for each variable when a
        dataset is loaded with specified chunk sizes (default: False)
    decode_cf : bool, optional
        Whether to decode these variables, assuming they were saved according
        to CF conventions.
    mask_and_scale : bool, optional
        If True, replace array values equal to `_FillValue` with NA and scale
        values according to the formula `original_values * scale_factor +
        add_offset`, where `_FillValue`, `scale_factor` and `add_offset` are
        taken from variable attributes (if they exist).  If the `_FillValue` or
        `missing_value` attribute contains multiple values a warning will be
        issued and all array values matching one of the multiple values will
        be replaced by NA.
    decode_times : bool, optional
        If True, decode times encoded in the standard NetCDF datetime format
        into datetime objects. Otherwise, leave them encoded as numbers.
    concat_characters : bool, optional
        If True, concatenate along the last dimension of character arrays to
        form string arrays. Dimensions will only be concatenated over (and
        removed) if they have no corresponding variable and if they are only
        used as the last dimension of character arrays.
    decode_coords : bool, optional
        If True, decode the 'coordinates' attribute to identify coordinates in
        the resulting dataset.
    drop_variables : str or iterable, optional
        A variable or list of variables to exclude from being parsed from the
        dataset. This may be useful to drop variables with problems or
        inconsistent values.
    consolidated : bool, optional
        Whether to open the store using zarr's consolidated metadata
        capability. Only works for stores that have already been consolidated.
        By default (`consolidate=None`), attempts to read consolidated metadata,
        falling back to read non-consolidated metadata if that fails.

        When the experimental ``zarr_version=3``, ``consolidated`` must be
        either be ``None`` or ``False``.
    chunk_store : MutableMapping, optional
        A separate Zarr store only for chunk data.
    storage_options : dict, optional
        Any additional parameters for the storage backend (ignored for local
        paths).
    decode_timedelta : bool, optional
        If True, decode variables and coordinates with time units in
        {'days', 'hours', 'minutes', 'seconds', 'milliseconds', 'microseconds'}
        into timedelta objects. If False, leave them encoded as numbers.
        If None (default), assume the same value of decode_time.
    use_cftime : bool, optional
        Only relevant if encoded dates come from a standard calendar
        (e.g. "gregorian", "proleptic_gregorian", "standard", or not
        specified).  If None (default), attempt to decode times to
        ``np.datetime64[ns]`` objects; if this is not possible, decode times to
        ``cftime.datetime`` objects. If True, always decode times to
        ``cftime.datetime`` objects, regardless of whether or not they can be
        represented using ``np.datetime64[ns]`` objects.  If False, always
        decode times to ``np.datetime64[ns]`` objects; if this is not possible
        raise an error.
    zarr_version : int or None, optional
        The desired zarr spec version to target (currently 2 or 3). The default
        of None will attempt to determine the zarr version from ``store`` when
        possible, otherwise defaulting to 2.

    Returns
    -------
    dataset : Dataset
        The newly created dataset.

    See Also
    --------
    open_dataset
    open_mfdataset

    References
    ----------
    http://zarr.readthedocs.io/
    

## ZarrBackendEntrypoint {doc}

    Backend for ".zarr" files based on the zarr package.

    For more information about the underlying library, visit:
    https://zarr.readthedocs.io/en/stable

    See Also
    --------
    backends.ZarrStore
    
