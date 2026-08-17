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

    Given encoding chunks (possibly None) and variable chunks (possibly None)
    

## _determine_zarr_chunks#if:var_chunks is None and enc_chunks is None {lead~1}
zarr chunk spec:
chunks : int or tuple of ints, optional
  Chunk shape. If not provided, will be guessed from shape and dtype.

## _determine_zarr_chunks#if:var_chunks is None and enc_chunks is None {lead~2}
if there are no chunks in encoding and the variable data is a numpy
array, then we let zarr use its own heuristics to pick the chunks

## _determine_zarr_chunks#if:var_chunks and enc_chunks is None {lead}
if there are no chunks in encoding but there are dask chunks, we try to
use the same chunks in zarr
However, zarr chunks needs to be uniform for each array
http://zarr.readthedocs.io/en/latest/spec/v1.html#chunks
while dask chunks can be variable sized
http://dask.pydata.org/en/latest/array-design.html#chunks

## _determine_zarr_chunks#if:var_chunks and enc_chunks is None/return {lead}
return the first chunk for each dimension

## _determine_zarr_chunks#if:isinstance(enc_chunks, integer_types) {lead}
from here on, we are dealing with user-specified chunks in encoding
zarr allows chunks to be an integer, in which case it uses the same chunk
size on each dimension.
Here we re-implement this expansion ourselves. That makes the logic of
checking chunk compatibility easier

## _determine_zarr_chunks#if:len(enc_chunks_tuple) != ndim/return {lead}
throw away encoding chunks, start over

## _determine_zarr_chunks#if:var_chunks is None {lead}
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
Zarr arrays do not have dimenions. To get around this problem, we add
an attribute that specifies the dimension. We have to hide this attribute
when we send the attributes to the user.
zarr_obj can be either a zarr group or zarr array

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

## ZarrStore {doc}
Store for reading and writing data via zarr
    

## ZarrStore.open_group#if:consolidated/assign:zarr_group {lead}
TODO: an option to pass the metadata_key keyword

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
        

## ZarrStore.store#if:len(existing_variables) > 0/assign:ds {lead}
there are variables to append
their encoding must be the same as in the store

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
        writer :
        unlimited_dims : list-like
            List of dimension names that should be treated as unlimited
            dimensions.
        

## ZarrStore.set_variables#for:vn, v in variables.items()/if:self.append_dim is not None and self.append_dim in dims/assign:zarr_array {lead}
resize existing variable

## ZarrStore.set_variables#for:vn, v in variables.items()/if:self.append_dim is not None and self.append_dim in dims/elif:name in self.ds/assign:zarr_array {lead}
override existing variable

## ZarrStore.set_variables#for:vn, v in variables.items()/if:self.append_dim is not None and self.append_dim in dims/else/assign:encoding {lead}
new variable

## ZarrStore.set_variables#for:vn, v in variables.items()/if:self.append_dim is not None and self.append_dim in dims/else/assign:encoded_attrs[DIMENSION_KEY] {lead}
the magic for storing the hidden dimension data

## open_zarr {doc}
Load and decode a dataset from a Zarr store.

    .. note:: Experimental
              The Zarr backend is new and experimental. Please report any
              unexpected behavior via github issues.

    The `store` object should be a valid store for a Zarr group. `store`
    variables must contain dimension metadata encoded in the
    `_ARRAY_DIMENSIONS` attribute.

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
    overwrite_encoded_chunks: bool, optional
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
    decode_timedelta : bool, optional
        If True, decode variables and coordinates with time units in
        {'days', 'hours', 'minutes', 'seconds', 'milliseconds', 'microseconds'}
        into timedelta objects. If False, leave them encoded as numbers.
        If None (default), assume the same value of decode_time.

    Returns
    -------
    dataset : Dataset
        The newly created dataset.

    See Also
    --------
    open_dataset

    References
    ----------
    http://zarr.readthedocs.io/
    

## open_zarr#if:"auto_chunk" in kwargs/if:auto_chunk/assign:chunks {trail}
maintain backwards compatibility

## open_zarr.maybe_decode_store#return {lead}
TODO: this is where we would apply caching

## open_zarr#assign:mode {lead}
Zarr supports a wide range of access modes, but for now xarray either
reads or writes from a store, never both. For open_zarr, we only read

## open_zarr#if:not chunks {lead}
auto chunking needs to be here and not in ZarrStore because variable
chunks do not survive decode_cf
return trivial case

## open_zarr#if:isinstance(chunks, int) {lead}
adapted from Dataset.Chunk()

## open_zarr.get_chunk#if:var.ndim == 1 and var.dims[0] == name {lead}
Coordinate labels aren't chunked

## open_zarr.maybe_chunk#if:(var.ndim > 0) and (chunk_spec is not None)/assign:token2 {lead}
does this cause any data to be read?
