---
style: numpy
---

## T_Engine#item:str {trail}
no nice typing support for custom backends

## _validate_dataset_names {doc}
DataArray.name and Dataset keys must be a string or None

## _validate_attrs {doc}
`attrs` must have a string key and a value which is either: a number,
    a string, an ndarray, a list/tuple of numbers/strings, or a numpy.bool_.

    Notes
    -----
    A numpy.bool_ is only allowed when using the h5netcdf engine with
    `invalid_netcdf=True`.
    

## _validate_attrs#for:k, v in dataset.attrs.items() {lead}
Check attrs on the dataset itself

## _validate_attrs#for:variable in dataset.variables.values() {lead}
Check attrs on each variable within the dataset

## _get_mtime#assign:mtime {lead}
if passed an actual file path, augment the token with
the file modification time

## _protect_dataset_variables_inplace#for:name, variable in dataset.variables.items()/if:name not in dataset._indexes/assign:data {lead}
no need to protect IndexVariable objects

## _finalize_store {doc}
Finalize this store by explicitly syncing and closing

## _finalize_store#del:write {trail}
ensure writing is done first

## load_dataset {doc}
Open, load into memory, and close a Dataset from a file or file-like
    object.

    This is a thin wrapper around :py:meth:`~xarray.open_dataset`. It differs
    from `open_dataset` in that it loads the Dataset into memory, closes the
    file, and returns the Dataset. In contrast, `open_dataset` keeps the file
    handle open and lazy loads its contents. All parameters are passed directly
    to `open_dataset`. See that documentation for further details.

    Returns
    -------
    dataset : Dataset
        The newly created Dataset.

    See Also
    --------
    open_dataset
    

## load_dataarray {doc}
Open, load into memory, and close a DataArray from a file or file-like
    object containing a single data variable.

    This is a thin wrapper around :py:meth:`~xarray.open_dataarray`. It differs
    from `open_dataarray` in that it loads the Dataset into memory, closes the
    file, and returns the Dataset. In contrast, `open_dataarray` keeps the file
    handle open and lazy loads its contents. All parameters are passed directly
    to `open_dataarray`. See that documentation for further details.

    Returns
    -------
    datarray : DataArray
        The newly created DataArray.

    See Also
    --------
    open_dataarray
    

## _dataset_from_backend_dataset#if:"source" not in ds.encoding and isinstance(filename_or_obj, (str, os.PathLike)) {lead}
Ensure source filename always stored in dataset object

## open_dataset {doc}
Open and decode a dataset from a file or file-like object.

    Parameters
    ----------
    filename_or_obj : str, Path, file-like or DataStore
        Strings and Path objects are interpreted as a path to a netCDF file
        or an OpenDAP URL and opened with python-netCDF4, unless the filename
        ends with .gz, in which case the file is gunzipped and opened with
        scipy.io.netcdf (only netCDF3 supported). Byte-strings or file-like
        objects are opened by scipy.io.netcdf (netCDF3) or h5py (netCDF4/HDF).
    engine : {"netcdf4", "scipy", "pydap", "h5netcdf", "pynio", "cfgrib", \
        "pseudonetcdf", "zarr", None}, installed backend \
        or subclass of xarray.backends.BackendEntrypoint, optional
        Engine to use when reading files. If not provided, the default engine
        is chosen based on available dependencies, with a preference for
        "netcdf4". A custom backend class (a subclass of ``BackendEntrypoint``)
        can also be used.
    chunks : int, dict, 'auto' or None, optional
        If chunks is provided, it is used to load the new dataset into dask
        arrays. ``chunks=-1`` loads the dataset with dask using a single
        chunk for all arrays. ``chunks={}`` loads the dataset with dask using
        engine preferred chunks if exposed by the backend, otherwise with
        a single chunk for all arrays.
        ``chunks='auto'`` will use dask ``auto`` chunking taking into account the
        engine preferred chunks. See dask chunking for more details.
    cache : bool, optional
        If True, cache data loaded from the underlying datastore in memory as
        NumPy arrays when accessed to avoid reading from the underlying data-
        store multiple times. Defaults to True unless you specify the `chunks`
        argument to use dask, in which case it defaults to False. Does not
        change the behavior of coordinates corresponding to dimensions, which
        always load their data from disk into a ``pandas.Index``.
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
        be replaced by NA. mask_and_scale defaults to True except for the
        pseudonetcdf backend. This keyword may not be supported by all the backends.
    decode_times : bool, optional
        If True, decode times encoded in the standard NetCDF datetime format
        into datetime objects. Otherwise, leave them encoded as numbers.
        This keyword may not be supported by all the backends.
    decode_timedelta : bool, optional
        If True, decode variables and coordinates with time units in
        {"days", "hours", "minutes", "seconds", "milliseconds", "microseconds"}
        into timedelta objects. If False, leave them encoded as numbers.
        If None (default), assume the same value of decode_time.
        This keyword may not be supported by all the backends.
    use_cftime: bool, optional
        Only relevant if encoded dates come from a standard calendar
        (e.g. "gregorian", "proleptic_gregorian", "standard", or not
        specified).  If None (default), attempt to decode times to
        ``np.datetime64[ns]`` objects; if this is not possible, decode times to
        ``cftime.datetime`` objects. If True, always decode times to
        ``cftime.datetime`` objects, regardless of whether or not they can be
        represented using ``np.datetime64[ns]`` objects.  If False, always
        decode times to ``np.datetime64[ns]`` objects; if this is not possible
        raise an error. This keyword may not be supported by all the backends.
    concat_characters : bool, optional
        If True, concatenate along the last dimension of character arrays to
        form string arrays. Dimensions will only be concatenated over (and
        removed) if they have no corresponding variable and if they are only
        used as the last dimension of character arrays.
        This keyword may not be supported by all the backends.
    decode_coords : bool or {"coordinates", "all"}, optional
        Controls which variables are set as coordinate variables:

        - "coordinates" or True: Set variables referred to in the
          ``'coordinates'`` attribute of the datasets or individual variables
          as coordinate variables.
        - "all": Set variables referred to in  ``'grid_mapping'``, ``'bounds'`` and
          other attributes as coordinate variables.
    drop_variables: str or iterable of str, optional
        A variable or list of variables to exclude from being parsed from the
        dataset. This may be useful to drop variables with problems or
        inconsistent values.
    inline_array: bool, default: False
        How to include the array in the dask task graph.
        By default(``inline_array=False``) the array is included in a task by
        itself, and each chunk refers to that task by its key. With
        ``inline_array=True``, Dask will instead inline the array directly
        in the values of the task graph. See :py:func:`dask.array.from_array`.
    backend_kwargs: dict
        Additional keyword arguments passed on to the engine open function,
        equivalent to `**kwargs`.
    **kwargs: dict
        Additional keyword arguments passed on to the engine open function.
        For example:

        - 'group': path to the netCDF4 group in the given file to open given as
          a str,supported by "netcdf4", "h5netcdf", "zarr".
        - 'lock': resource lock to use when reading data from disk. Only
          relevant when using dask or another form of parallelism. By default,
          appropriate locks are chosen to safely read and write files with the
          currently active dask scheduler. Supported by "netcdf4", "h5netcdf",
          "scipy", "pynio", "pseudonetcdf", "cfgrib".

        See engine open function for kwargs accepted by each specific engine.

    Returns
    -------
    dataset : Dataset
        The newly created dataset.

    Notes
    -----
    ``open_dataset`` opens the file with read-only access. When you modify
    values of a Dataset, even one linked to files on disk, only the in-memory
    copy you are manipulating in xarray is modified: the original file on disk
    is never touched.

    See Also
    --------
    open_mfdataset
    

## open_dataarray {doc}
Open an DataArray from a file or file-like object containing a single
    data variable.

    This is designed to read netCDF files with only one data variable. If
    multiple variables are present then a ValueError is raised.

    Parameters
    ----------
    filename_or_obj : str, Path, file-like or DataStore
        Strings and Path objects are interpreted as a path to a netCDF file
        or an OpenDAP URL and opened with python-netCDF4, unless the filename
        ends with .gz, in which case the file is gunzipped and opened with
        scipy.io.netcdf (only netCDF3 supported). Byte-strings or file-like
        objects are opened by scipy.io.netcdf (netCDF3) or h5py (netCDF4/HDF).
    engine : {"netcdf4", "scipy", "pydap", "h5netcdf", "pynio", "cfgrib", \
        "pseudonetcdf", "zarr", None}, installed backend \
        or subclass of xarray.backends.BackendEntrypoint, optional
        Engine to use when reading files. If not provided, the default engine
        is chosen based on available dependencies, with a preference for
        "netcdf4".
    chunks : int, dict, 'auto' or None, optional
        If chunks is provided, it is used to load the new dataset into dask
        arrays. ``chunks=-1`` loads the dataset with dask using a single
        chunk for all arrays. `chunks={}`` loads the dataset with dask using
        engine preferred chunks if exposed by the backend, otherwise with
        a single chunk for all arrays.
        ``chunks='auto'`` will use dask ``auto`` chunking taking into account the
        engine preferred chunks. See dask chunking for more details.
    cache : bool, optional
        If True, cache data loaded from the underlying datastore in memory as
        NumPy arrays when accessed to avoid reading from the underlying data-
        store multiple times. Defaults to True unless you specify the `chunks`
        argument to use dask, in which case it defaults to False. Does not
        change the behavior of coordinates corresponding to dimensions, which
        always load their data from disk into a ``pandas.Index``.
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
        be replaced by NA. mask_and_scale defaults to True except for the
        pseudonetcdf backend. This keyword may not be supported by all the backends.
    decode_times : bool, optional
        If True, decode times encoded in the standard NetCDF datetime format
        into datetime objects. Otherwise, leave them encoded as numbers.
        This keyword may not be supported by all the backends.
    decode_timedelta : bool, optional
        If True, decode variables and coordinates with time units in
        {"days", "hours", "minutes", "seconds", "milliseconds", "microseconds"}
        into timedelta objects. If False, leave them encoded as numbers.
        If None (default), assume the same value of decode_time.
        This keyword may not be supported by all the backends.
    use_cftime: bool, optional
        Only relevant if encoded dates come from a standard calendar
        (e.g. "gregorian", "proleptic_gregorian", "standard", or not
        specified).  If None (default), attempt to decode times to
        ``np.datetime64[ns]`` objects; if this is not possible, decode times to
        ``cftime.datetime`` objects. If True, always decode times to
        ``cftime.datetime`` objects, regardless of whether or not they can be
        represented using ``np.datetime64[ns]`` objects.  If False, always
        decode times to ``np.datetime64[ns]`` objects; if this is not possible
        raise an error. This keyword may not be supported by all the backends.
    concat_characters : bool, optional
        If True, concatenate along the last dimension of character arrays to
        form string arrays. Dimensions will only be concatenated over (and
        removed) if they have no corresponding variable and if they are only
        used as the last dimension of character arrays.
        This keyword may not be supported by all the backends.
    decode_coords : bool or {"coordinates", "all"}, optional
        Controls which variables are set as coordinate variables:

        - "coordinates" or True: Set variables referred to in the
          ``'coordinates'`` attribute of the datasets or individual variables
          as coordinate variables.
        - "all": Set variables referred to in  ``'grid_mapping'``, ``'bounds'`` and
          other attributes as coordinate variables.
    drop_variables: str or iterable of str, optional
        A variable or list of variables to exclude from being parsed from the
        dataset. This may be useful to drop variables with problems or
        inconsistent values.
    inline_array: bool, default: False
        How to include the array in the dask task graph.
        By default(``inline_array=False``) the array is included in a task by
        itself, and each chunk refers to that task by its key. With
        ``inline_array=True``, Dask will instead inline the array directly
        in the values of the task graph. See :py:func:`dask.array.from_array`.
    backend_kwargs: dict
        Additional keyword arguments passed on to the engine open function,
        equivalent to `**kwargs`.
    **kwargs: dict
        Additional keyword arguments passed on to the engine open function.
        For example:

        - 'group': path to the netCDF4 group in the given file to open given as
          a str,supported by "netcdf4", "h5netcdf", "zarr".
        - 'lock': resource lock to use when reading data from disk. Only
          relevant when using dask or another form of parallelism. By default,
          appropriate locks are chosen to safely read and write files with the
          currently active dask scheduler. Supported by "netcdf4", "h5netcdf",
          "scipy", "pynio", "pseudonetcdf", "cfgrib".

        See engine open function for kwargs accepted by each specific engine.

    Notes
    -----
    This is designed to be fully compatible with `DataArray.to_netcdf`. Saving
    using `DataArray.to_netcdf` and then loading with this function will
    produce an identical result.

    All parameters are passed directly to `xarray.open_dataset`. See that
    documentation for further details.

    See also
    --------
    open_dataset
    

## open_dataarray#if:DATAARRAY_NAME in dataset.attrs {lead}
Reset names if they were changed during saving
to ensure that we can 'roundtrip' perfectly

## open_mfdataset#if:isinstance(paths, str)/if:is_remote_uri(paths) and engine == "zarr"/assign:tmp_paths/arg:fs._strip_protocol(paths)/arg:paths {trail}
finds directories

## open_mfdataset#if:combine == "nested"/assign:combined_ids_paths {lead}
This creates a flat list which is easier to iterate over, whilst
encoding the originally-supplied structure as "ids".
The "ids" are not used at all if combine='by_coords`.

## open_mfdataset#if:parallel~1/assign:open_ {lead}
wrap the open_dataset, getattr, and preprocess with delayed

## open_mfdataset#if:parallel~2/assign:datasets, closers {lead}
calling compute here will return the datasets/file_objs lists,
the underlying datasets will still be stored as dask arrays

## open_mfdataset#try {lead}
Combine all datasets, closing them in case of a ValueError

## open_mfdataset#try/if:combine == "nested"/assign:combined {lead}
Combined nested list by successive concat and merge operations
along each dimension, using structure given by "ids"

## open_mfdataset#try/if:combine == "nested"/elif:combine == "by_coords"/assign:combined {lead}
Redo ordering from coordinates, ignoring how they were ordered
previously

## open_mfdataset#if:attrs_file is not None {lead}
read global attributes from the attrs_file or from the first dataset

## to_netcdf~1#decorator:overload {lead}
multifile=True returns writer and datastore

## to_netcdf~2#decorator:overload {lead}
path=None writes to bytes

## to_netcdf~3#decorator:overload {lead}
compute=False returns dask.Delayed

## to_netcdf~4#decorator:overload {lead}
default return None

## to_netcdf~5 {doc}
This function creates an appropriate datastore for writing a dataset to
    disk as a netCDF file

    See `Dataset.to_netcdf` for full API docs.

    The ``multifile`` argument is only for the private use of save_mfdataset.
    

## to_netcdf~5#if:path_or_file is None/else {trail}
file-like object

## to_netcdf~5#call:_validate_dataset_names {lead}
validate Dataset keys, DataArray names, and attr keys/values

## to_netcdf~5#assign:scheduler {lead}
handle scheduler specific logic

## to_netcdf~5#try~2 {lead}
TODO: figure out how to refactor this logic (here and in save_mfdataset)
to avoid this mess of conditionals

## to_netcdf~5#try~2/call:dump_to_store {lead}
TODO: allow this work (setting up the file for writing array data)
to be parallelized with dask

## dump_to_store {doc}
Store dataset contents to a backends.*DataStore object.

## dump_to_store#for:k, enc in encoding.items()/assign:variables[k].encoding {lead}
no need to shallow copy the variable again; that already happened
in encode_dataset_coordinates

## _validate_datatypes_for_zarr_append {doc}
If variable exists in the store, confirm dtype of the data to append is compatible with
    existing dtype.
    

## _validate_datatypes_for_zarr_append.check_dtype#if:vname not in existing_vars or np.issubdtype(var.dtype, np.number) or np.issubdtype(var.dtype, np.datetime64) or np.issubdtype(var.dtype, np.bool_) or var.dtype == object/pass {lead}
We can skip dtype equality checks under two conditions: (1) if the var to append is
new to the dataset, because in this case there is no existing var to compare it to;
or (2) if var to append's dtype is known to be easy-to-append, because in this case
we can be confident appending won't cause problems. Examples of dtypes which are not
easy-to-append include length-specified strings of type `|S*` or `<U*` (where * is a
positive integer character length). For these dtypes, appending dissimilar lengths
can result in truncation of appended data. Therefore, variables which already exist
in the dataset, and with dtypes which are not known to be easy-to-append, necessitate
exact dtype equality, as checked below.

## to_zarr~1#decorator:overload {lead}
compute=True returns ZarrStore

## to_zarr~2#decorator:overload {lead}
compute=False returns dask.Delayed

## to_zarr~3 {doc}
This function creates an appropriate datastore for writing a dataset to
    a zarr ztore

    See `Dataset.to_zarr` for full API docs.
    

## to_zarr~3#for:v in dataset.variables.values() {lead}
Load empty arrays to avoid bug saving zero length dimensions (Issue #5741)

## to_zarr~3#assign:store {lead}
expand str and path-like arguments

## to_zarr~3#call:_validate_dataset_names {lead}
validate Dataset keys, DataArray names

## to_zarr~3#if:zarr_version is None/assign:zarr_version {lead}
default to 2 if store doesn't specify it's version (e.g. a path)

## to_zarr~3#assign:zstore/arg:stacklevel {trail}
for Dataset.to_zarr()

## to_zarr~3#call:dump_to_store {lead}
TODO: figure out how to properly handle unlimited_dims
