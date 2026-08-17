---
style: numpy
---

## _DATETIMEINDEX_COMPONENTS {lead}
list of attributes of pd.DatetimeIndex that are ndarrays of time info

## _get_virtual_variable {doc}
Get a virtual variable (e.g., 'time.year') from a dict of xarray.Variable
    objects (if possible)

    

## _get_chunk {doc}

    Return map from each dim to chunk sizes, accounting for backend's preferred chunks.
    

## _get_chunk#assign:preferred_chunks {lead}
Determine the explicit requested chunks.

## _get_chunk#if:var.size {lead}
Warn where requested chunks break preferred chunks, provided that the variable
contains data.

## _get_chunk#if:var.size/for:dim, size, chunk_sizes in zip(dims, shape, chunk_shape)/assign:preferred_stops {lead}
Determine the stop indices of the preferred chunks, but omit the last stop
(equal to the dim size).  In particular, assume that when a sequence
expresses the preferred chunks, the sequence sums to the size.

## _get_chunk#if:var.size/for:dim, size, chunk_sizes in zip(dims, shape, chunk_shape)/assign:breaks {lead}
Gather any stop indices of the specified chunks that are not a stop index
of a preferred chunk.  Again, omit the last stop, assuming that it equals
the dim size.

## _maybe_chunk#if:var.ndim/assign:token2 {lead}
when rechunking by different amounts, make sure dask names change
by provinding chunks as an input to tokenize.
subtle bugs result otherwise. see GH3350

## as_dataset {doc}
Cast the given object to a Dataset.

    Handles Datasets, DataArrays and dictionaries of variables. A new Dataset
    object is only created if the provided object is not already one.
    

## _get_func_args {doc}
Use `inspect.signature` to try accessing `func` args. Otherwise, ensure
    they are provided by user.
    

## _initialize_curvefit_params {doc}
Set initial guess and bounds for curvefit.
    Priority: 1) passed args 2) func signature 3) scipy defaults
    

## _initialize_curvefit_params._initialize_feasible#assign:lb_finite {lead}
Mimics functionality of scipy.optimize.minpack._initialize_feasible

## DataVariables.dtypes {doc}
Mapping from data variable names to dtypes.

        Cannot be modified directly, but is updated when adding new variables.

        See Also
        --------
        Dataset.dtype
        

## DataVariables._ipython_key_completions_ {doc}
Provide method for the key-autocompletions in IPython.

## _LocIndexer.__setitem__#assign:dim_indexers {lead}
set new values

## Dataset.__init__#param:data_vars {lead}
could make a VariableArgs to use more generally, and refine these
categories

## Dataset.__init__#returns {post}
TODO(shoyer): expose indexes as a public argument in __init__

## Dataset.load_store {doc}
Create a new dataset from the contents of a backends.*DataStore
        object
        

## Dataset.variables {doc}
Low level interface to Dataset contents as dict of Variable objects.

        This ordered dictionary is frozen to prevent mutation that could
        violate Dataset invariants. It contains all variable objects
        constituting the Dataset, including both data variables and
        coordinates.
        

## Dataset.attrs~1 {doc}
Dictionary of global attributes on this dataset

## Dataset.encoding~1 {doc}
Dictionary of global encoding attributes on this dataset

## Dataset.dims {doc}
Mapping from dimension names to lengths.

        Cannot be modified directly, but is updated when adding new variables.

        Note that type of this object differs from `DataArray.dims`.
        See `Dataset.sizes` and `DataArray.sizes` for consistently named
        properties.

        See Also
        --------
        Dataset.sizes
        DataArray.dims
        

## Dataset.sizes {doc}
Mapping from dimension names to lengths.

        Cannot be modified directly, but is updated when adding new variables.

        This is an alias for `Dataset.dims` provided for the benefit of
        consistency with `DataArray.sizes`.

        See Also
        --------
        DataArray.sizes
        

## Dataset.dtypes {doc}
Mapping from data variable names to dtypes.

        Cannot be modified directly, but is updated when adding new variables.

        See Also
        --------
        DataArray.dtype
        

## Dataset.load {doc}
Manually trigger loading and/or computation of this dataset's data
        from disk or a remote source into memory and return this dataset.
        Unlike compute, the original dataset is modified and returned.

        Normally, it should not be necessary to call this method in user code,
        because all xarray functions should either work on deferred data or
        load data automatically. However, this method can be necessary when
        working with many file objects on disk.

        Parameters
        ----------
        **kwargs : dict
            Additional keyword arguments passed on to ``dask.compute``.

        See Also
        --------
        dask.compute
        

## Dataset.load#assign:lazy_data {lead}
access .data to coerce everything to numpy or dask arrays

## Dataset.load#if:lazy_data/assign:evaluated_data {lead}
evaluate all the dask arrays simultaneously

## Dataset.load#for:k, v in self.variables.items() {lead}
load everything else sequentially

## Dataset._dask_postpersist#for:k, v in self._variables.items()/if:isinstance(dsk, HighLevelGraph)/assign:layers {lead}
dask >= 2021.3
__dask_postpersist__() was called by dask.highlevelgraph.
Don't use dsk.cull(), as we need to prevent partial layers:
https://github.com/dask/dask/issues/7137

## Dataset._dask_postpersist#for:k, v in self._variables.items()/if:isinstance(dsk, HighLevelGraph)/elif:rename/import:dask.base {lead}
At the moment of writing, this is only for forward compatibility.
replace_name_in_key requires dask >= 2021.3.

## Dataset._dask_postpersist#for:k, v in self._variables.items()/if:isinstance(dsk, HighLevelGraph)/else/assign:dsk2, _ {lead}
__dask_postpersist__() was called by dask.optimize or dask.persist

## Dataset._dask_postpersist#for:k, v in self._variables.items()/assign:kwargs {lead}
rename was added in dask 2021.3

## Dataset.compute {doc}
Manually trigger loading and/or computation of this dataset's data
        from disk or a remote source into memory and return a new dataset.
        Unlike load, the original dataset is left unaltered.

        Normally, it should not be necessary to call this method in user code,
        because all xarray functions should either work on deferred data or
        load data automatically. However, this method can be necessary when
        working with many file objects on disk.

        Parameters
        ----------
        **kwargs : dict
            Additional keyword arguments passed on to ``dask.compute``.

        See Also
        --------
        dask.compute
        

## Dataset._persist_inplace {doc}
Persist all Dask arrays in memory

## Dataset._persist_inplace#assign:lazy_data {lead}
access .data to coerce everything to numpy or dask arrays

## Dataset._persist_inplace#if:lazy_data/assign:evaluated_data {lead}
evaluate all the dask arrays simultaneously

## Dataset.persist {doc}
Trigger computation, keeping data as dask arrays

        This operation can be used to trigger computation on underlying dask
        arrays, similar to ``.compute()`` or ``.load()``.  However this
        operation keeps the data as dask arrays. This is particularly useful
        when using the dask.distributed scheduler and you want to load a large
        amount of data into distributed memory.

        Parameters
        ----------
        **kwargs : dict
            Additional keyword arguments passed on to ``dask.persist``.

        See Also
        --------
        dask.persist
        

## Dataset._construct_direct {doc}
Shortcut around __init__ for internal use when we want to skip
        costly validation
        

## Dataset._replace {doc}
Fastpath constructor for internal use.

        Returns an object with optionally with replaced attributes.

        Explicitly passed arguments are *not* copied when placed on the new
        dataset. It is up to the caller to ensure that they have the right type
        and are not used elsewhere.
        

## Dataset._replace_with_new_dims {doc}
Replace variables with recalculated dimensions.

## Dataset._replace_vars_and_dims {doc}
Deprecated version of _replace_with_new_dims().

        Unlike _replace_with_new_dims(), this method always recalculates
        indexes from variables.
        

## Dataset._overwrite_indexes {doc}
Maybe replace indexes.

        This function may do a lot more depending on index query
        results.

        

## Dataset._overwrite_indexes#for:k in no_index_variables {lead}
append no-index variables at the end

## Dataset._overwrite_indexes#if:rename_dims/assign:dims {lead}
skip rename indexes: they should already have the right name(s)

## Dataset.as_numpy {doc}

        Coerces wrapped data and coordinates into numpy arrays, returning a Dataset.

        See also
        --------
        DataArray.as_numpy
        DataArray.to_numpy : Returns only the data as a numpy.ndarray object.
        

## Dataset._copy_listed {doc}
Create a new Dataset with the listed variables from this dataset and
        the all relevant coordinates. Skips all validation.
        

## Dataset._copy_listed#for:k in self._variables {lead}
preserves ordering of coordinates

## Dataset._construct_dataarray {doc}
Construct a DataArray by indexing this dataset

## Dataset._construct_dataarray#for:k in self._variables {lead}
preserve ordering

## Dataset._attr_sources {doc}
Places to look-up items for attribute-style access

## Dataset._item_sources {doc}
Places to look-up items for key-completion

## Dataset._item_sources#yield~3 {lead}
virtual coordinates

## Dataset.__contains__ {doc}
The 'in' operator will return true or false depending on whether
        'key' is an array in the dataset or not.
        

## Dataset.nbytes {doc}

        Total bytes consumed by the data arrays of all variables in this dataset.

        If the backend array for any variable does not include ``nbytes``, estimates
        the total bytes for that array based on the ``size`` and ``dtype``.
        

## Dataset.loc {doc}
Attribute for location based indexing. Only supports __getitem__,
        and only when the key is a dict of the form {dim: labels}.
        

## Dataset.__getitem__~2#decorator:overload {lead}
Mapping is Iterable

## Dataset.__getitem__~3 {doc}
Access variables or coordinates of this dataset as a
        :py:class:`~xarray.DataArray` or a subset of variables or a indexed dataset.

        Indexing with a list of names will return a new ``Dataset`` object.
        

## Dataset.__setitem__ {doc}
Add an array to this dataset.
        Multiple arrays can be added at the same time, in which case each of
        the following operations is applied to the respective value.

        If key is dict-like, update all variables in the dataset
        one by one with the given value at the given location.
        If the given value is also a dataset, select corresponding variables
        in the given value and in the dataset to be changed.

        If value is a `
        from .dataarray import DataArray`, call its `select_vars()` method, rename it
        to `key` and merge the contents of the resulting dataset into this
        dataset.

        If value is a `Variable` object (or tuple of form
        ``(dims, data[, attrs])``), add it to this dataset as a new
        variable.
        

## Dataset.__setitem__#if:utils.is_dict_like(key)/assign:value {lead}
check for consistency and convert value to dataset

## Dataset.__setitem__#if:utils.is_dict_like(key)/assign:processed {lead}
loop over dataset variables and set new values

## Dataset._setitem_check {doc}
Consistency check for __setitem__

        When assigning values to a subset of a Dataset, do consistency check beforehand
        to avoid leaving the dataset in a partially updated state when an error occurs.
        

## Dataset._setitem_check#for:name, var in self.items()/try {lead}
test indexing

## Dataset._setitem_check#for:name, var in self.items()/if:isinstance(val, DataArray)/for:dim in val.dims {lead}
check consistency of dimensions

## Dataset._setitem_check#for:name, var in self.items()/assign:new_value[name] {lead}
type conversion

## Dataset._setitem_check#if:isinstance(value, DataArray) or isinstance(value, Dataset) {lead}
check consistency of dimension sizes and dimension coordinates

## Dataset.__delitem__ {doc}
Remove a variable from this dataset.

## Dataset.__hash__ {lead}
mutable objects should not be hashable
https://github.com/python/mypy/issues/4266

## Dataset._all_compat {doc}
Helper function for equals and identical

## Dataset._all_compat.compat {lead}
some stores (e.g., scipy) do not seem to preserve order, so don't
require matching order for equality

## Dataset.broadcast_equals {doc}
Two Datasets are broadcast equal if they are equal after
        broadcasting all variables against each other.

        For example, variables that are scalar in one dataset but non-scalar in
        the other dataset can still be broadcast equal if the the non-scalar
        variable is a constant.

        See Also
        --------
        Dataset.equals
        Dataset.identical
        

## Dataset.equals {doc}
Two Datasets are equal if they have matching variables and
        coordinates, all of which are equal.

        Datasets can still be equal (like pandas objects) if they have NaN
        values in the same locations.

        This method is necessary because `v1 == v2` for ``Dataset``
        does element-wise comparisons (like numpy.ndarrays).

        See Also
        --------
        Dataset.broadcast_equals
        Dataset.identical
        

## Dataset.identical {doc}
Like equals, but also checks all dataset attributes and the
        attributes on all variables and coordinates.

        See Also
        --------
        Dataset.broadcast_equals
        Dataset.equals
        

## Dataset.indexes {doc}
Mapping of pandas.Index objects used for label based indexing.

        Raises an error if this Dataset has indexes that cannot be coerced
        to pandas.Index objects.

        See Also
        --------
        Dataset.xindexes

        

## Dataset.xindexes {doc}
Mapping of xarray Index objects used for label based indexing.

## Dataset.coords {doc}
Dictionary of xarray.DataArray objects corresponding to coordinate
        variables
        

## Dataset.data_vars {doc}
Dictionary of DataArray objects corresponding to data variables

## Dataset.set_coords {doc}
Given names of one or more variables, set them as coordinates

        Parameters
        ----------
        names : hashable or iterable of hashable
            Name(s) of variables in this dataset to convert into coordinates.

        Returns
        -------
        Dataset

        See Also
        --------
        Dataset.swap_dims
        Dataset.assign_coords
        

## Dataset.set_coords#if:isinstance(names, str) or not isinstance(names, Iterable) {lead}
TODO: allow inserting new coordinates with this method, like
DataFrame.set_index?
nb. check in self._variables, not self.data_vars to insure that the
operation is idempotent

## Dataset.reset_coords {doc}
Given names of coordinates, reset them to become variables

        Parameters
        ----------
        names : str, Iterable of Hashable or None, optional
            Name(s) of non-index coordinates in this dataset to reset into
            variables. By default, all non-index coordinates are reset.
        drop : bool, default: False
            If True, remove coordinates instead of converting them into
            variables.

        Returns
        -------
        Dataset
        

## Dataset.dump_to_store {doc}
Store dataset contents to a backends.*DataStore object.

## Dataset.dump_to_store#call:dump_to_store {lead}
TODO: rename and/or cleanup this method to make it more consistent
with to_netcdf()

## Dataset.to_netcdf~1#decorator:overload {lead}
path=None writes to bytes

## Dataset.to_netcdf~2#decorator:overload {lead}
default return None

## Dataset.to_netcdf~3#decorator:overload {lead}
compute=False returns dask.Delayed

## Dataset.to_netcdf~4 {doc}
Write dataset contents to a netCDF file.

        Parameters
        ----------
        path : str, path-like or file-like, optional
            Path to which to save this dataset. File-like objects are only
            supported by the scipy engine. If no path is provided, this
            function returns the resulting netCDF file as bytes; in this case,
            we need to use scipy, which does not support netCDF version 4 (the
            default format becomes NETCDF3_64BIT).
        mode : {"w", "a"}, default: "w"
            Write ('w') or append ('a') mode. If mode='w', any existing file at
            this location will be overwritten. If mode='a', existing variables
            will be overwritten.
        format : {"NETCDF4", "NETCDF4_CLASSIC", "NETCDF3_64BIT", \
                  "NETCDF3_CLASSIC"}, optional
            File format for the resulting netCDF file:

            * NETCDF4: Data is stored in an HDF5 file, using netCDF4 API
              features.
            * NETCDF4_CLASSIC: Data is stored in an HDF5 file, using only
              netCDF 3 compatible API features.
            * NETCDF3_64BIT: 64-bit offset version of the netCDF 3 file format,
              which fully supports 2+ GB files, but is only compatible with
              clients linked against netCDF version 3.6.0 or later.
            * NETCDF3_CLASSIC: The classic netCDF 3 file format. It does not
              handle 2+ GB files very well.

            All formats are supported by the netCDF4-python library.
            scipy.io.netcdf only supports the last two formats.

            The default format is NETCDF4 if you are saving a file to disk and
            have the netCDF4-python library available. Otherwise, xarray falls
            back to using scipy to write netCDF files and defaults to the
            NETCDF3_64BIT format (scipy does not support netCDF4).
        group : str, optional
            Path to the netCDF4 group in the given file to open (only works for
            format='NETCDF4'). The group(s) will be created if necessary.
        engine : {"netcdf4", "scipy", "h5netcdf"}, optional
            Engine to use when writing netCDF files. If not provided, the
            default engine is chosen based on available dependencies, with a
            preference for 'netcdf4' if writing to a file on disk.
        encoding : dict, optional
            Nested dictionary with variable names as keys and dictionaries of
            variable specific encodings as values, e.g.,
            ``{"my_variable": {"dtype": "int16", "scale_factor": 0.1,
            "zlib": True}, ...}``

            The `h5netcdf` engine supports both the NetCDF4-style compression
            encoding parameters ``{"zlib": True, "complevel": 9}`` and the h5py
            ones ``{"compression": "gzip", "compression_opts": 9}``.
            This allows using any compression plugin installed in the HDF5
            library, e.g. LZF.

        unlimited_dims : iterable of hashable, optional
            Dimension(s) that should be serialized as unlimited dimensions.
            By default, no dimensions are treated as unlimited dimensions.
            Note that unlimited_dims may also be set via
            ``dataset.encoding["unlimited_dims"]``.
        compute: bool, default: True
            If true compute immediately, otherwise return a
            ``dask.delayed.Delayed`` object that can be computed later.
        invalid_netcdf: bool, default: False
            Only valid along with ``engine="h5netcdf"``. If True, allow writing
            hdf5 files which are invalid netcdf as described in
            https://github.com/h5netcdf/h5netcdf.

        Returns
        -------
            * ``bytes`` if path is None
            * ``dask.delayed.Delayed`` if compute is False
            * None otherwise

        See Also
        --------
        DataArray.to_netcdf
        

## Dataset.to_zarr~1#decorator:overload {lead}
compute=True (default) returns ZarrStore

## Dataset.to_zarr~2#decorator:overload {lead}
compute=False returns dask.Delayed

## Dataset.to_zarr~3 {doc}
Write dataset contents to a zarr group.

        Zarr chunks are determined in the following way:

        - From the ``chunks`` attribute in each variable's ``encoding``
          (can be set via `Dataset.chunk`).
        - If the variable is a Dask array, from the dask chunks
        - If neither Dask chunks nor encoding chunks are present, chunks will
          be determined automatically by Zarr
        - If both Dask chunks and encoding chunks are present, encoding chunks
          will be used, provided that there is a many-to-one relationship between
          encoding chunks and dask chunks (i.e. Dask chunks are bigger than and
          evenly divide encoding chunks); otherwise raise a ``ValueError``.
          This restriction ensures that no synchronization / locks are required
          when writing. To disable this restriction, use ``safe_chunks=False``.

        Parameters
        ----------
        store : MutableMapping, str or path-like, optional
            Store or path to directory in local or remote file system.
        chunk_store : MutableMapping, str or path-like, optional
            Store or path to directory in local or remote file system only for Zarr
            array chunks. Requires zarr-python v2.4.0 or later.
        mode : {"w", "w-", "a", "r+", None}, optional
            Persistence mode: "w" means create (overwrite if exists);
            "w-" means create (fail if exists);
            "a" means override existing variables (create if does not exist);
            "r+" means modify existing array *values* only (raise an error if
            any metadata or shapes would change).
            The default mode is "a" if ``append_dim`` is set. Otherwise, it is
            "r+" if ``region`` is set and ``w-`` otherwise.
        synchronizer : object, optional
            Zarr array synchronizer.
        group : str, optional
            Group path. (a.k.a. `path` in zarr terminology.)
        encoding : dict, optional
            Nested dictionary with variable names as keys and dictionaries of
            variable specific encodings as values, e.g.,
            ``{"my_variable": {"dtype": "int16", "scale_factor": 0.1,}, ...}``
        compute : bool, optional
            If True write array data immediately, otherwise return a
            ``dask.delayed.Delayed`` object that can be computed to write
            array data later. Metadata is always updated eagerly.
        consolidated : bool, optional
            If True, apply zarr's `consolidate_metadata` function to the store
            after writing metadata and read existing stores with consolidated
            metadata; if False, do not. The default (`consolidated=None`) means
            write consolidated metadata and attempt to read consolidated
            metadata for existing stores (falling back to non-consolidated).

            When the experimental ``zarr_version=3``, ``consolidated`` must be
            either be ``None`` or ``False``.
        append_dim : hashable, optional
            If set, the dimension along which the data will be appended. All
            other dimensions on overridden variables must remain the same size.
        region : dict, optional
            Optional mapping from dimension names to integer slices along
            dataset dimensions to indicate the region of existing zarr array(s)
            in which to write this dataset's data. For example,
            ``{'x': slice(0, 1000), 'y': slice(10000, 11000)}`` would indicate
            that values should be written to the region ``0:1000`` along ``x``
            and ``10000:11000`` along ``y``.

            Two restrictions apply to the use of ``region``:

            - If ``region`` is set, _all_ variables in a dataset must have at
              least one dimension in common with the region. Other variables
              should be written in a separate call to ``to_zarr()``.
            - Dimensions cannot be included in both ``region`` and
              ``append_dim`` at the same time. To create empty arrays to fill
              in with ``region``, use a separate call to ``to_zarr()`` with
              ``compute=False``. See "Appending to existing Zarr stores" in
              the reference documentation for full details.
        safe_chunks : bool, optional
            If True, only allow writes to when there is a many-to-one relationship
            between Zarr chunks (specified in encoding) and Dask chunks.
            Set False to override this restriction; however, data may become corrupted
            if Zarr arrays are written in parallel. This option may be useful in combination
            with ``compute=False`` to initialize a Zarr from an existing
            Dataset with arbitrary chunk structure.
        storage_options : dict, optional
            Any additional parameters for the storage backend (ignored for local
            paths).
        zarr_version : int or None, optional
            The desired zarr spec version to target (currently 2 or 3). The
            default of None will attempt to determine the zarr version from
            ``store`` when possible, otherwise defaulting to 2.

        Returns
        -------
            * ``dask.delayed.Delayed`` if compute is False
            * ZarrStore otherwise

        References
        ----------
        https://zarr.readthedocs.io/

        Notes
        -----
        Zarr chunking behavior:
            If chunks are found in the encoding argument or attribute
            corresponding to any DataArray, those chunks are used.
            If a DataArray is a dask array, it is written with those chunks.
            If not other chunks are found, Zarr uses its own heuristics to
            choose automatic chunk sizes.

        encoding:
            The encoding attribute (if exists) of the DataArray(s) will be
            used. Override any existing encodings by providing the ``encoding`` kwarg.

        See Also
        --------
        :ref:`io.zarr`
            The I/O user guide, with more details and examples.
        

## Dataset.info {doc}

        Concise summary of a Dataset variables and attributes.

        Parameters
        ----------
        buf : file-like, default: sys.stdout
            writable buffer

        See Also
        --------
        pandas.DataFrame.assign
        ncdump : netCDF's ncdump
        

## Dataset.chunks {doc}

        Mapping from dimension names to block lengths for this dataset's data, or None if
        the underlying data is not a dask array.
        Cannot be modified directly, but can be modified by calling .chunk().

        Same as Dataset.chunksizes, but maintained for backwards compatibility.

        See Also
        --------
        Dataset.chunk
        Dataset.chunksizes
        xarray.unify_chunks
        

## Dataset.chunksizes {doc}

        Mapping from dimension names to block lengths for this dataset's data, or None if
        the underlying data is not a dask array.
        Cannot be modified directly, but can be modified by calling .chunk().

        Same as Dataset.chunks.

        See Also
        --------
        Dataset.chunk
        Dataset.chunks
        xarray.unify_chunks
        

## Dataset.chunk#param:chunks {trail}
{} even though it's technically unsafe, is being used intentionally here (#4667)

## Dataset.chunk {doc}
Coerce all arrays in this dataset into dask arrays with the given
        chunks.

        Non-dask arrays in this dataset will be converted to dask arrays. Dask
        arrays will be rechunked to the given chunk sizes.

        If neither chunks is not provided for one or more dimensions, chunk
        sizes along that dimension will not be updated; non-dask arrays will be
        converted into dask arrays with a single block.

        Parameters
        ----------
        chunks : int, tuple of int, "auto" or mapping of hashable to int, optional
            Chunk sizes along each dimension, e.g., ``5``, ``"auto"``, or
            ``{"x": 5, "y": 5}``.
        name_prefix : str, default: "xarray-"
            Prefix for the name of any new dask arrays.
        token : str, optional
            Token uniquely identifying this dataset.
        lock : bool, default: False
            Passed on to :py:func:`dask.array.from_array`, if the array is not
            already as dask array.
        inline_array: bool, default: False
            Passed on to :py:func:`dask.array.from_array`, if the array is not
            already as dask array.
        **chunks_kwargs : {dim: chunks, ...}, optional
            The keyword arguments form of ``chunks``.
            One of chunks or chunks_kwargs must be provided

        Returns
        -------
        chunked : xarray.Dataset

        See Also
        --------
        Dataset.chunks
        Dataset.chunksizes
        xarray.unify_chunks
        dask.array.from_array
        

## Dataset._validate_indexers {doc}
Here we make sure
        + indexer has a valid keys
        + indexer is in a valid data type
        + string indexers are cast to the appropriate date type if the
          associated index is a DatetimeIndex or CFTimeIndex
        

## Dataset._validate_indexers#for:k, v in indexers.items() {lead}
all indexers should be int, slice, np.ndarrays, or Variable

## Dataset._validate_interp_indexers {doc}
Variant of _validate_indexers to be used for interpolation

## Dataset._validate_interp_indexers#for:k, v in self._validate_indexers(indexers)/if:isinstance(v, Variable)/elif:isinstance(v, np.ndarray)/if:v.ndim == 0/else/raise:AssertionError {trail}
Already tested by _validate_indexers

## Dataset._get_indexers_coords_and_indexes {doc}
Extract coordinates and indexes from indexers.

        Only coordinate with a name different from any of self.variables will
        be attached.
        

## Dataset._get_indexers_coords_and_indexes#for:k, v in indexers.items()/if:isinstance(v, DataArray)/if:v.dtype.kind == "b"/if:v.ndim != 1 {trail}
we only support 1-d boolean array

## Dataset._get_indexers_coords_and_indexes#for:k, v in indexers.items()/if:isinstance(v, DataArray)/if:v.dtype.kind == "b"/assign:v_coords {lead}
Make sure in case of boolean DataArray, its
coordinate also should be indexed.

## Dataset._get_indexers_coords_and_indexes#assign:coords, indexes {lead}
we don't need to call align() explicitly or check indexes for
alignment, because merge_variables already checks for exact alignment
between dimension coordinates

## Dataset._get_indexers_coords_and_indexes#assign:attached_coords {lead}
silently drop the conflicted variables.

## Dataset.isel {doc}
Returns a new dataset with each array indexed along the specified
        dimension(s).

        This method selects values from each array using its `__getitem__`
        method, except this method does not require knowing the order of
        each array's dimensions.

        Parameters
        ----------
        indexers : dict, optional
            A dict with keys matching dimensions and values given
            by integers, slice objects or arrays.
            indexer can be a integer, slice, array-like or DataArray.
            If DataArrays are passed as indexers, xarray-style indexing will be
            carried out. See :ref:`indexing` for the details.
            One of indexers or indexers_kwargs must be provided.
        drop : bool, default: False
            If ``drop=True``, drop coordinates variables indexed by integers
            instead of making them scalar.
        missing_dims : {"raise", "warn", "ignore"}, default: "raise"
            What to do if dimensions that should be selected from are not present in the
            Dataset:
            - "raise": raise an exception
            - "warn": raise a warning, and ignore the missing dimensions
            - "ignore": ignore the missing dimensions

        **indexers_kwargs : {dim: indexer, ...}, optional
            The keyword arguments form of ``indexers``.
            One of indexers or indexers_kwargs must be provided.

        Returns
        -------
        obj : Dataset
            A new Dataset with the same contents as this dataset, except each
            array and dimension is indexed by the appropriate indexers.
            If indexer DataArrays have coordinates that do not conflict with
            this object, then these coordinates will be attached.
            In general, each array's data will be a view of the array's data
            in this dataset, unless vectorized indexing was triggered by using
            an array indexer, in which case the data will be a copy.

        See Also
        --------
        Dataset.sel
        DataArray.isel
        

## Dataset.isel#assign:indexers~2 {lead}
Much faster algorithm for when all indexers are ints, slices, one-dimensional
lists, or zero or one-dimensional np.ndarray's

## Dataset.isel#for:name, var in self._variables.items()/if:name in index_variables {lead}
preserve variable order

## Dataset._isel_fancy#for:name, var in self.variables.items()/if:name in index_variables/else/if:var_indexers/if:name in self.coords and drop and new_var.ndim == 0 {lead}
drop scalar coordinates
https://github.com/pydata/xarray/issues/6554

## Dataset._isel_fancy#assign:coord_vars, new_indexes {lead}
Extract coordinates from indexers

## Dataset.sel {doc}
Returns a new dataset with each array indexed by tick labels
        along the specified dimension(s).

        In contrast to `Dataset.isel`, indexers for this method should use
        labels instead of integers.

        Under the hood, this method is powered by using pandas's powerful Index
        objects. This makes label based indexing essentially just as fast as
        using integer indexing.

        It also means this method uses pandas's (well documented) logic for
        indexing. This means you can use string shortcuts for datetime indexes
        (e.g., '2000-01' to select all values in January 2000). It also means
        that slices are treated as inclusive of both the start and stop values,
        unlike normal Python indexing.

        Parameters
        ----------
        indexers : dict, optional
            A dict with keys matching dimensions and values given
            by scalars, slices or arrays of tick labels. For dimensions with
            multi-index, the indexer may also be a dict-like object with keys
            matching index level names.
            If DataArrays are passed as indexers, xarray-style indexing will be
            carried out. See :ref:`indexing` for the details.
            One of indexers or indexers_kwargs must be provided.
        method : {None, "nearest", "pad", "ffill", "backfill", "bfill"}, optional
            Method to use for inexact matches:

            * None (default): only exact matches
            * pad / ffill: propagate last valid index value forward
            * backfill / bfill: propagate next valid index value backward
            * nearest: use nearest valid index value
        tolerance : optional
            Maximum distance between original and new labels for inexact
            matches. The values of the index at the matching locations must
            satisfy the equation ``abs(index[indexer] - target) <= tolerance``.
        drop : bool, optional
            If ``drop=True``, drop coordinates variables in `indexers` instead
            of making them scalar.
        **indexers_kwargs : {dim: indexer, ...}, optional
            The keyword arguments form of ``indexers``.
            One of indexers or indexers_kwargs must be provided.

        Returns
        -------
        obj : Dataset
            A new Dataset with the same contents as this dataset, except each
            variable and dimension is indexed by the appropriate indexers.
            If indexer DataArrays have coordinates that do not conflict with
            this object, then these coordinates will be attached.
            In general, each array's data will be a view of the array's data
            in this dataset, unless vectorized indexing was triggered by using
            an array indexer, in which case the data will be a copy.

        See Also
        --------
        Dataset.isel
        DataArray.sel
        

## Dataset.head {doc}
Returns a new dataset with the first `n` values of each array
        for the specified dimension(s).

        Parameters
        ----------
        indexers : dict or int, default: 5
            A dict with keys matching dimensions and integer values `n`
            or a single integer `n` applied over all dimensions.
            One of indexers or indexers_kwargs must be provided.
        **indexers_kwargs : {dim: n, ...}, optional
            The keyword arguments form of ``indexers``.
            One of indexers or indexers_kwargs must be provided.

        See Also
        --------
        Dataset.tail
        Dataset.thin
        DataArray.head
        

## Dataset.tail {doc}
Returns a new dataset with the last `n` values of each array
        for the specified dimension(s).

        Parameters
        ----------
        indexers : dict or int, default: 5
            A dict with keys matching dimensions and integer values `n`
            or a single integer `n` applied over all dimensions.
            One of indexers or indexers_kwargs must be provided.
        **indexers_kwargs : {dim: n, ...}, optional
            The keyword arguments form of ``indexers``.
            One of indexers or indexers_kwargs must be provided.

        See Also
        --------
        Dataset.head
        Dataset.thin
        DataArray.tail
        

## Dataset.broadcast_like {doc}
Broadcast this DataArray against another Dataset or DataArray.
        This is equivalent to xr.broadcast(other, self)[1]

        Parameters
        ----------
        other : Dataset or DataArray
            Object against which to broadcast this array.
        exclude : iterable of hashable, optional
            Dimensions that must not be broadcasted

        

## Dataset._reindex_callback {doc}
Callback called from ``Aligner`` to create a new reindexed Dataset.

## Dataset._reindex_callback#for:name, new_var in new_variables.items() {lead}
re-assign variable metadata

## Dataset._reindex_callback#for:name, idx in self._indexes.items() {lead}
pass through indexes from excluded dimensions
no extra check needed for multi-coordinate indexes, potential conflicts
should already have been detected when aligning the indexes

## Dataset._reindex_callback#if:not dim_pos_indexers/if:set(new_indexes) - set(self._indexes) {lead}
fast path for no reindexing necessary

## Dataset._reindex_callback#if:not dim_pos_indexers/if:set(new_indexes) - set(self._indexes)/assign:reindexed {lead}
this only adds new indexes and their coordinate variables

## Dataset.reindex_like {doc}
Conform this object onto the indexes of another object, filling in
        missing values with ``fill_value``. The default fill value is NaN.

        Parameters
        ----------
        other : Dataset or DataArray
            Object with an 'indexes' attribute giving a mapping from dimension
            names to pandas.Index objects, which provides coordinates upon
            which to index the variables in this dataset. The indexes on this
            other object need not be the same as the indexes on this
            dataset. Any mis-matched index values will be filled in with
            NaN, and any mis-matched dimension names will simply be ignored.
        method : {None, "nearest", "pad", "ffill", "backfill", "bfill", None}, optional
            Method to use for filling index values from other not found in this
            dataset:

            - None (default): don't fill gaps
            - "pad" / "ffill": propagate last valid index value forward
            - "backfill" / "bfill": propagate next valid index value backward
            - "nearest": use nearest valid index value

        tolerance : optional
            Maximum distance between original and new labels for inexact
            matches. The values of the index at the matching locations must
            satisfy the equation ``abs(index[indexer] - target) <= tolerance``.
            Tolerance may be a scalar value, which applies the same tolerance
            to all values, or list-like, which applies variable tolerance per
            element. List-like must be the same size as the index and its dtype
            must exactly match the index’s type.
        copy : bool, default: True
            If ``copy=True``, data in the return value is always copied. If
            ``copy=False`` and reindexing is unnecessary, or can be performed
            with only slice operations, then the output may share memory with
            the input. In either case, a new xarray object is always returned.
        fill_value : scalar or dict-like, optional
            Value to use for newly missing values. If a dict-like maps
            variable names to fill values.

        Returns
        -------
        reindexed : Dataset
            Another dataset, with this dataset's data but coordinates from the
            other object.

        See Also
        --------
        Dataset.reindex
        align
        

## Dataset._reindex {doc}

        Same as reindex but supports sparse option.
        

## Dataset.interp#if:coords/assign:sdims {lead}
This avoids broadcasting over coordinates that are both in
the original array AND in the indexing array. It essentially
forces interpolation along the shared coordinates.

## Dataset.interp.maybe_variable#try {lead}
workaround to get variable for dimension without coordinate.

## Dataset.interp._validate_interp_indexer#if:_contains_datetime_like_objects( x ) and not _contains_datetime_like_objects(new_x) {lead}
In the case of datetimes, the restrictions placed on indexers
used with interp are stronger than those which are placed on
isel, so we need an additional check after _validate_indexers.

## Dataset.interp#if:method in ["linear", "nearest"] {lead}
optimization: subset to coordinate range of the target index

## Dataset.interp#if:obj.__dask_graph__() {lead}
optimization: create dask coordinate arrays once per Dataset
rather than once per Variable when dask.array.unify_chunks is called later
GH4739

## Dataset.interp#for:name, var in obj._variables.items()/if:dtype_kind in "uifc"/assign:var_indexers {lead}
For normal number types do the interpolation:

## Dataset.interp#for:name, var in obj._variables.items()/if:dtype_kind in "uifc"/elif:dtype_kind in "ObU" and (use_indexers.keys() & var.dims)/assign:reindex {lead}
For types that we do not understand do stepwise
interpolation to avoid modifying the elements.
reindex the variable instead because it supports
booleans and objects and retains the dtype but inside
this loop there might be some duplicate code that slows it
down, therefore collect these signals and run it later:

## Dataset.interp#for:name, var in obj._variables.items()/if:dtype_kind in "uifc"/elif:all(d not in indexers for d in var.dims)/assign:variables[name] {lead}
For anything else we can only keep variables if they
are not dependent on any coords that are being
interpolated along:

## Dataset.interp#if:reindex/else/assign:indexes {lead}
Get the indexes that are not being interpolated along

## Dataset.interp#assign:coord_names~1 {lead}
Get the coords that also exist in the variables:

## Dataset.interp#for:k, v in indexers.items() {lead}
Attach indexer as coordinate

## Dataset.interp#assign:coord_vars, new_indexes {lead}
Extract coordinates from indexers

## Dataset.interp_like {doc}
Interpolate this object onto the coordinates of another object,
        filling the out of range values with NaN.

        If interpolating along a single existing dimension,
        :py:class:`scipy.interpolate.interp1d` is called. When interpolating
        along multiple existing dimensions, an attempt is made to decompose the
        interpolation into multiple 1-dimensional interpolations. If this is
        possible, :py:class:`scipy.interpolate.interp1d` is called. Otherwise,
        :py:func:`scipy.interpolate.interpn` is called.

        Parameters
        ----------
        other : Dataset or DataArray
            Object with an 'indexes' attribute giving a mapping from dimension
            names to an 1d array-like, which provides coordinates upon
            which to index the variables in this dataset. Missing values are skipped.
        method : {"linear", "nearest", "zero", "slinear", "quadratic", "cubic", "polynomial", \
            "barycentric", "krog", "pchip", "spline", "akima"}, default: "linear"
            String indicating which method to use for interpolation:

            - 'linear': linear interpolation. Additional keyword
              arguments are passed to :py:func:`numpy.interp`
            - 'nearest', 'zero', 'slinear', 'quadratic', 'cubic', 'polynomial':
              are passed to :py:func:`scipy.interpolate.interp1d`. If
              ``method='polynomial'``, the ``order`` keyword argument must also be
              provided.
            - 'barycentric', 'krog', 'pchip', 'spline', 'akima': use their
              respective :py:class:`scipy.interpolate` classes.

        assume_sorted : bool, default: False
            If False, values of coordinates that are interpolated over can be
            in any order and they are sorted first. If True, interpolated
            coordinates are assumed to be an array of monotonically increasing
            values.
        kwargs : dict, optional
            Additional keyword passed to scipy's interpolator.
        method_non_numeric : {"nearest", "pad", "ffill", "backfill", "bfill"}, optional
            Method for non-numeric types. Passed on to :py:meth:`Dataset.reindex`.
            ``"nearest"`` is used by default.

        Returns
        -------
        interpolated : Dataset
            Another dataset by interpolating this dataset's data along the
            coordinates of the other object.

        Notes
        -----
        scipy is required.
        If the dataset has object-type coordinates, reindex is used for these
        coordinates instead of the interpolation.

        See Also
        --------
        Dataset.interp
        Dataset.reindex_like
        

## Dataset.interp_like#assign:coords {lead}
pick only dimension coordinates with a single index

## Dataset.interp_like#if:object_coords/assign:ds {lead}
We do not support interpolation along object coordinate.
reindex instead.

## Dataset._rename_vars {lead}
Helper methods for rename()

## Dataset._rename {doc}
Also used internally by DataArray so that the warning (if any)
        is raised at the right stack level.
        

## Dataset.rename {doc}
Returns a new object with renamed variables, coordinates and dimensions.

        Parameters
        ----------
        name_dict : dict-like, optional
            Dictionary whose keys are current variable, coordinate or dimension names and
            whose values are the desired names.
        **names : optional
            Keyword form of ``name_dict``.
            One of name_dict or names must be provided.

        Returns
        -------
        renamed : Dataset
            Dataset with renamed variables, coordinates and dimensions.

        See Also
        --------
        Dataset.swap_dims
        Dataset.rename_vars
        Dataset.rename_dims
        DataArray.rename
        

## Dataset.rename_dims {doc}
Returns a new object with renamed dimensions only.

        Parameters
        ----------
        dims_dict : dict-like, optional
            Dictionary whose keys are current dimension names and
            whose values are the desired names. The desired names must
            not be the name of an existing dimension or Variable in the Dataset.
        **dims : optional
            Keyword form of ``dims_dict``.
            One of dims_dict or dims must be provided.

        Returns
        -------
        renamed : Dataset
            Dataset with renamed dimensions.

        See Also
        --------
        Dataset.swap_dims
        Dataset.rename
        Dataset.rename_vars
        DataArray.rename
        

## Dataset.rename_vars {doc}
Returns a new object with renamed variables including coordinates

        Parameters
        ----------
        name_dict : dict-like, optional
            Dictionary whose keys are current variable or coordinate names and
            whose values are the desired names.
        **names : optional
            Keyword form of ``name_dict``.
            One of name_dict or names must be provided.

        Returns
        -------
        renamed : Dataset
            Dataset with renamed variables including coordinates

        See Also
        --------
        Dataset.swap_dims
        Dataset.rename
        Dataset.rename_dims
        DataArray.rename
        

## Dataset.swap_dims#assign:dims_dict {lead}
TODO: deprecate this method in favor of a (less confusing)
rename_dims() method that only renames dimensions.

## Dataset.expand_dims {lead}
change type of self and return to T_Dataset once
https://github.com/python/mypy/issues/12846 is resolved

## Dataset.expand_dims {doc}
Return a new object with an additional axis (or axes) inserted at
        the corresponding position in the array shape.  The new object is a
        view into the underlying array, not a copy.

        If dim is already a scalar coordinate, it will be promoted to a 1D
        coordinate consisting of a single value.

        Parameters
        ----------
        dim : hashable, sequence of hashable, mapping, or None
            Dimensions to include on the new variable. If provided as hashable
            or sequence of hashable, then dimensions are inserted with length
            1. If provided as a mapping, then the keys are the new dimensions
            and the values are either integers (giving the length of the new
            dimensions) or array-like (giving the coordinates of the new
            dimensions).
        axis : int, sequence of int, or None, default: None
            Axis position(s) where new axis is to be inserted (position(s) on
            the result array). If a sequence of integers is passed,
            multiple axes are inserted. In this case, dim arguments should be
            same length list. If axis=None is passed, all the axes will be
            inserted to the start of the result array.
        **dim_kwargs : int or sequence or ndarray
            The keywords are arbitrary dimensions being inserted and the values
            are either the lengths of the new dims (if int is given), or their
            coordinates. Note, this is an alternative to passing a dict to the
            dim kwarg and will only be used if dim is None.

        Returns
        -------
        expanded : Dataset
            This object, but with additional dimension(s).

        See Also
        --------
        DataArray.expand_dims
        

## Dataset.expand_dims#if:dim is None/elif:isinstance(dim, Mapping)/assign:dim {lead}
We're later going to modify dim in place; don't tamper with
the input

## Dataset.expand_dims#for:k, v in dim.items() {lead}
If dim is a dict, then ensure that the values are either integers
or iterables.

## Dataset.expand_dims#for:k, v in dim.items()/if:hasattr(v, "__iter__")/assign:index {lead}
If the value for the new dimension is an iterable, then
save the coordinates to the variables dict, and set the
value within the dim dict to the length of the iterable
for later use.

## Dataset.expand_dims#for:k, v in dim.items()/if:hasattr(v, "__iter__")/elif:isinstance(v, int)/pass {trail}
Do nothing if the dimensions value is just an int

## Dataset.expand_dims#for:k, v in self._variables.items()/if:k not in dim/if:k in coord_names {trail}
Do not change coordinates

## Dataset.expand_dims#for:k, v in self._variables.items()/if:k not in dim/if:k in coord_names/else/assign:zip_axis_dim {lead}
We need to sort them to make sure `axis` equals to the
axis positions of the result array.

## Dataset.expand_dims#for:k, v in self._variables.items()/if:k not in dim/else/if:k not in variables/assign:index, index_vars {lead}
If dims includes a label of a non-dimension coordinate,
it will be promoted to a 1D coordinate with a single value.

## Dataset.set_index {lead}
change type of self and return to T_Dataset once
https://github.com/python/mypy/issues/12846 is resolved

## Dataset.set_index#for:dim, _var_names in dim_coords.items()/assign:index_coord_names {lead}
drop any pre-existing index involved and its corresponding coordinates

## Dataset.set_index#for:dim, _var_names in dim_coords.items()/if:len(var_names) == 1 and (not append or dim not in self._indexes)/if:dim in self._coord_names {lead}
trick to preserve coordinate order in this case

## Dataset.set_index#for:k in drop_variables {lead}
re-add deindexed coordinates (convert to base variables)

## Dataset.set_index#for:k, v in variables.items() {lead}
update dimensions if necessary, GH: 3512

## Dataset.reset_index {doc}
Reset the specified index(es) or multi-index level(s).

        This legacy method is specific to pandas (multi-)indexes and
        1-dimensional "dimension" coordinates. See the more generic
        :py:meth:`~Dataset.drop_indexes` and :py:meth:`~Dataset.set_xindex`
        method to respectively drop and set pandas or custom indexes for
        arbitrary coordinates.

        Parameters
        ----------
        dims_or_levels : Hashable or Sequence of Hashable
            Name(s) of the dimension(s) and/or multi-index level(s) that will
            be reset.
        drop : bool, default: False
            If True, remove the specified indexes and/or multi-index levels
            instead of extracting them as new coordinates (default: False).

        Returns
        -------
        obj : Dataset
            Another dataset, with this dataset's data but replaced coordinates.

        See Also
        --------
        Dataset.set_index
        Dataset.set_xindex
        Dataset.drop_indexes
        

## Dataset.reset_index#for:name in dims_or_levels/if:isinstance(index, PandasMultiIndex)/assign:level_names {lead}
special case for pd.MultiIndex

## Dataset.reset_index#for:name in dims_or_levels/if:isinstance(index, PandasMultiIndex)/if:index.dim not in dims_or_levels and keep_level_vars/assign:idx {lead}
do not drop the multi-index completely
instead replace it by a new (multi-)index with dropped level(s)

## Dataset.reset_index#for:name in dims_or_levels/if:isinstance(index, PandasMultiIndex)/if:index.dim not in dims_or_levels and keep_level_vars/if:not isinstance(idx, PandasMultiIndex)/call:drop_variables.update {lead}
multi-index reduced to single index
backward compatibility: unique level coordinate renamed to dimension

## Dataset.reset_index#for:name in dims_or_levels/if:isinstance(index, PandasMultiIndex)/if:index.dim not in dims_or_levels and keep_level_vars/else/call:drop_variables.add {lead}
always drop the multi-index dimension variable

## Dataset.set_xindex {doc}
Set a new, Xarray-compatible index from one or more existing
        coordinate(s).

        Parameters
        ----------
        coord_names : str or list
            Name(s) of the coordinate(s) used to build the index.
            If several names are given, their order matters.
        index_cls : subclass of :class:`~xarray.indexes.Index`, optional
            The type of index to create. By default, try setting
            a ``PandasIndex`` if ``len(coord_names) == 1``,
            otherwise a ``PandasMultiIndex``.
        **options
            Options passed to the index constructor.

        Returns
        -------
        obj : Dataset
            Another dataset, with this dataset's data and with a new index.

        

## Dataset.set_xindex#if:is_scalar(coord_names) or not isinstance(coord_names, Sequence) {lead}
the Sequence check is required for mypy

## Dataset.set_xindex#assign:indexed_coords {lead}
we could be more clever here (e.g., drop-in index replacement if index
coordinates do not conflict), but let's not allow this for now

## Dataset.set_xindex#if:isinstance(index, PandasMultiIndex) {lead}
special case for setting a pandas multi-index from level coordinates
TODO: remove it once we depreciate pandas multi-index dimension (tuple
elements) coordinate

## Dataset.set_xindex#if:len(coord_names) == 1/else/assign:variables {lead}
reorder variables and indexes so that coordinates having the same
index are next to each other

## Dataset.reorder_levels {doc}
Rearrange index levels using input order.

        Parameters
        ----------
        dim_order : dict-like of Hashable to Sequence of int or Hashable, optional
            Mapping from names matching dimensions and values given
            by lists representing new level orders. Every given dimension
            must have a multi-index.
        **dim_order_kwargs : Sequence of int or Hashable, optional
            The keyword arguments form of ``dim_order``.
            One of dim_order or dim_order_kwargs must be provided.

        Returns
        -------
        obj : Dataset
            Another dataset, with this dataset's data but replaced
            coordinates.
        

## Dataset._get_stack_index {doc}
Used by stack and unstack to get one pandas (multi-)index among
        the indexed coordinates along dimension `dim`.

        If exactly one index is found, return it with its corresponding
        coordinate variables(s), otherwise return None and an empty dict.

        If `create_index=True`, create a new index if none is found or raise
        an error if multiple indexes are found.

        

## Dataset._get_stack_index#for:name, index in self._indexes.items()/assign:var {post~1}
stack: must be a single coordinate index

## Dataset._get_stack_index#for:name, index in self._indexes.items()/assign:var {post~2}
unstack: must be an index that implements .unstack

## Dataset._get_stack_index#for:name, index in self._indexes.items()/if:var.ndim == 1 and var.dims[0] == dim and ( not multi and not self.xindexes.is_multi(name) or multi and type(index).unstack is not Index.unstack )/if:stack_index is not None and index is not stack_index/if:create_index {lead}
more than one index found, stop

## Dataset._get_stack_index#if:create_index and stack_index is None/assign:stack_index {lead}
dummy index (only `stack_coords` will be used to construct the multi-index)

## Dataset._stack_once#for:name in stacked_var_names {lead}
drop indexes of stacked coordinates (if any)

## Dataset._stack_once#if:create_index or create_index is None/if:len(product_vars) == len(dims)/for:k in idx_vars {lead}
keep consistent multi-index coordinate order

## Dataset.stack {doc}

        Stack any number of existing dimensions into a single new dimension.

        New dimensions will be added at the end, and by default the corresponding
        coordinate variables will be combined into a MultiIndex.

        Parameters
        ----------
        dimensions : mapping of hashable to sequence of hashable
            Mapping of the form `new_name=(dim1, dim2, ...)`. Names of new
            dimensions, and the existing dimensions that they replace. An
            ellipsis (`...`) will be replaced by all unlisted dimensions.
            Passing a list containing an ellipsis (`stacked_dim=[...]`) will stack over
            all dimensions.
        create_index : bool or None, default: True

            - True: create a multi-index for each of the stacked dimensions.
            - False: don't create any index.
            - None. create a multi-index only if exactly one single (1-d) coordinate
              index is found for every dimension to stack.

        index_cls: Index-class, default: PandasMultiIndex
            Can be used to pass a custom multi-index type (must be an Xarray index that
            implements `.stack()`). By default, a pandas multi-index wrapper is used.
        **dimensions_kwargs
            The keyword arguments form of ``dimensions``.
            One of dimensions or dimensions_kwargs must be provided.

        Returns
        -------
        stacked : Dataset
            Dataset with stacked data.

        See Also
        --------
        Dataset.unstack
        

## Dataset.to_stacked_array.ensure_stackable#assign:expand_dims~2 {lead}
must be list for .expand_dims

## Dataset.to_stacked_array#assign:stackable_vars {lead}
concatenate the arrays

## Dataset._unstack_full_reindex#assign:full_idx {lead}
take a shortcut in case the MultiIndex was not modified.

## Dataset._unstack_full_reindex#if:clean_index.equals(full_idx)/else/assign:xr_full_idx {lead}
TODO: we may depreciate implicit re-indexing with a pandas.MultiIndex

## Dataset.unstack {doc}

        Unstack existing dimensions corresponding to MultiIndexes into
        multiple new dimensions.

        New dimensions will be added at the end.

        Parameters
        ----------
        dim : str, Iterable of Hashable or None, optional
            Dimension(s) over which to unstack. By default unstacks all
            MultiIndexes.
        fill_value : scalar or dict-like, default: nan
            value to be filled. If a dict-like, maps variable names to
            fill values. If not provided or if the dict-like does not
            contain all variables, the dtype's NA value will be used.
        sparse : bool, default: False
            use sparse-array if True

        Returns
        -------
        unstacked : Dataset
            Dataset with unstacked data.

        See Also
        --------
        Dataset.stack
        

## Dataset.unstack#assign:stacked_indexes {lead}
each specified dimension must have exactly one multi-index

## Dataset.unstack#assign:nonindexes {lead}
we want to avoid allocating an object-dtype ndarray for a MultiIndex,
so we can't just access self.variables[v].data for every variable.
We only check the non-index variables.
https://github.com/pydata/xarray/issues/5902

## Dataset.unstack#assign:sparse_array_type {lead}
Notes for each of these cases:
1. Dask arrays don't support assignment by index, which the fast unstack
   function requires.
   https://github.com/pydata/xarray/pull/4746#issuecomment-753282125
2. Sparse doesn't currently support (though we could special-case it)
   https://github.com/pydata/sparse/issues/422
3. pint requires checking if it's a NumPy array until
   https://github.com/pydata/xarray/pull/4751 is resolved,
   Once that is resolved, explicitly exclude pint arrays.
   pint doesn't implement `np.full_like` in a way that's
   currently compatible.

## Dataset.update {doc}
Update this dataset's variables with those from another dataset.

        Just like :py:meth:`dict.update` this is a in-place operation.
        For a non-inplace version, see :py:meth:`Dataset.merge`.

        Parameters
        ----------
        other : Dataset or mapping
            Variables with which to update this dataset. One of:

            - Dataset
            - mapping {var name: DataArray}
            - mapping {var name: Variable}
            - mapping {var name: (dimension name, array-like)}
            - mapping {var name: (tuple of dimension names, array-like)}

        Returns
        -------
        updated : Dataset
            Updated dataset. Note that since the update is in-place this is the input
            dataset.

            It is deprecated since version 0.17 and scheduled to be removed in 0.21.

        Raises
        ------
        ValueError
            If any dimensions would have inconsistent sizes in the updated
            dataset.

        See Also
        --------
        Dataset.assign
        Dataset.merge
        

## Dataset.merge {doc}
Merge the arrays of two datasets into a single dataset.

        This method generally does not allow for overriding data, with the
        exception of attributes, which are ignored on the second dataset.
        Variables with the same name are checked for conflicts via the equals
        or identical methods.

        Parameters
        ----------
        other : Dataset or mapping
            Dataset or variables to merge with this dataset.
        overwrite_vars : hashable or iterable of hashable, optional
            If provided, update variables of these name(s) without checking for
            conflicts in this dataset.
        compat : {"identical", "equals", "broadcast_equals", \
                  "no_conflicts", "override", "minimal"}, default: "no_conflicts"
            String indicating how to compare variables of the same name for
            potential conflicts:

            - 'identical': all values, dimensions and attributes must be the
              same.
            - 'equals': all values and dimensions must be the same.
            - 'broadcast_equals': all values must be equal when variables are
              broadcast against each other to ensure common dimensions.
            - 'no_conflicts': only values which are not null in both datasets
              must be equal. The returned dataset then contains the combination
              of all non-null values.
            - 'override': skip comparing and pick variable from first dataset
            - 'minimal': drop conflicting coordinates

        join : {"outer", "inner", "left", "right", "exact", "override"}, \
               default: "outer"
            Method for joining ``self`` and ``other`` along shared dimensions:

            - 'outer': use the union of the indexes
            - 'inner': use the intersection of the indexes
            - 'left': use indexes from ``self``
            - 'right': use indexes from ``other``
            - 'exact': error instead of aligning non-equal indexes
            - 'override': use indexes from ``self`` that are the same size
              as those of ``other`` in that dimension

        fill_value : scalar or dict-like, optional
            Value to use for newly missing values. If a dict-like, maps
            variable names (including coordinates) to fill values.
        combine_attrs : {"drop", "identical", "no_conflicts", "drop_conflicts", \
                         "override"} or callable, default: "override"
            A callable or a string indicating how to combine attrs of the objects being
            merged:

            - "drop": empty attrs on returned Dataset.
            - "identical": all attrs must be the same on every object.
            - "no_conflicts": attrs from all objects are combined, any that have
              the same name must also have the same value.
            - "drop_conflicts": attrs from all objects are combined, any that have
              the same name but different values are dropped.
            - "override": skip comparing and copy attrs from the first dataset to
              the result.

            If a callable, it must expect a sequence of ``attrs`` dicts and a context object
            as its only parameters.

        Returns
        -------
        merged : Dataset
            Merged dataset.

        Raises
        ------
        MergeError
            If any variables conflict (see ``compat``).

        See Also
        --------
        Dataset.update
        

## Dataset.drop_vars {doc}
Drop variables from this dataset.

        Parameters
        ----------
        names : hashable or iterable of hashable
            Name(s) of variables to drop.
        errors : {"raise", "ignore"}, default: "raise"
            If 'raise', raises a ValueError error if any of the variable
            passed are not in the dataset. If 'ignore', any given names that are in the
            dataset are dropped and no error is raised.

        Returns
        -------
        dropped : Dataset

        

## Dataset.drop_vars#if:is_scalar(names) or not isinstance(names, Iterable) {lead}
the Iterable check is required for mypy

## Dataset.drop_vars#assign:other_names {lead}
GH6505

## Dataset.drop_indexes {doc}
Drop the indexes assigned to the given coordinates.

        Parameters
        ----------
        coord_names : hashable or iterable of hashable
            Name(s) of the coordinate(s) for which to drop the index.
        errors : {"raise", "ignore"}, default: "raise"
            If 'raise', raises a ValueError error if any of the coordinates
            passed have no index or are not in the dataset.
            If 'ignore', no error is raised.

        Returns
        -------
        dropped : Dataset
            A new dataset with dropped indexes.

        

## Dataset.drop_indexes#if:is_scalar(coord_names) or not isinstance(coord_names, Iterable) {lead}
the Iterable check is required for mypy

## Dataset.drop {doc}
Backward compatible method based on `drop_vars` and `drop_sel`

        Using either `drop_vars` or `drop_sel` is encouraged

        See Also
        --------
        Dataset.drop_vars
        Dataset.drop_sel
        

## Dataset.drop_sel#for:dim, labels_for_dim in labels.items()/if:utils.is_scalar(labels_for_dim) {lead}
Don't cast to set, as it would harm performance when labels
is a large numpy array

## Dataset.drop_isel#for:dim, pos_for_dim in indexers.items()/if:utils.is_scalar(pos_for_dim) {lead}
Don't cast to set, as it would harm performance when labels
is a large numpy array

## Dataset.drop_dims {doc}
Drop dimensions and associated variables from this dataset.

        Parameters
        ----------
        drop_dims : str or Iterable of Hashable
            Dimension or dimensions to drop.
        errors : {"raise", "ignore"}, default: "raise"
            If 'raise', raises a ValueError error if any of the
            dimensions passed are not in the dataset. If 'ignore', any given
            dimensions that are in the dataset are dropped and no error is raised.

        Returns
        -------
        obj : Dataset
            The dataset without the given dimensions (or any variables
            containing those dimensions).
        

## Dataset.transpose {doc}
Return a new Dataset object with all array dimensions transposed.

        Although the order of dimensions on each array will change, the dataset
        dimensions themselves will remain in fixed (sorted) order.

        Parameters
        ----------
        *dims : hashable, optional
            By default, reverse the dimensions on each array. Otherwise,
            reorder the dimensions to this order.
        missing_dims : {"raise", "warn", "ignore"}, default: "raise"
            What to do if dimensions that should be selected from are not present in the
            Dataset:
            - "raise": raise an exception
            - "warn": raise a warning, and ignore the missing dimensions
            - "ignore": ignore the missing dimensions

        Returns
        -------
        transposed : Dataset
            Each array in the dataset (including) coordinates will be
            transposed to the given order.

        Notes
        -----
        This operation returns a view of each array's data. It is
        lazy for dask-backed DataArrays but not for numpy-backed DataArrays
        -- the data will be fully loaded into memory.

        See Also
        --------
        numpy.transpose
        DataArray.transpose
        

## Dataset.transpose#if:(len(dims) > 0) and (isinstance(dims[0], list)) {lead}
Raise error if list is passed as dims

## Dataset.transpose#if:len(dims) != 0 {lead}
Use infix_dims to check once for missing dimensions

## Dataset.dropna {doc}
Returns a new dataset with dropped labels for missing values along
        the provided dimension.

        Parameters
        ----------
        dim : hashable
            Dimension along which to drop missing values. Dropping along
            multiple dimensions simultaneously is not yet supported.
        how : {"any", "all"}, default: "any"
            - any : if any NA values are present, drop that label
            - all : if all values are NA, drop that label

        thresh : int or None, optional
            If supplied, require this many non-NA values.
        subset : iterable of hashable or None, optional
            Which variables to check for missing values. By default, all
            variables in the dataset are checked.

        Returns
        -------
        Dataset
        

## Dataset.dropna#returns {post}
TODO: consider supporting multiple dimensions? Or not, given that
there are some ugly edge cases, e.g., pandas's dropna differs
depending on the order of the supplied axes.

## Dataset.dropna#assign:size/arg:0 {trail}
for type checking

## Dataset.ffill {doc}
Fill NaN values by propagating values forward

        *Requires bottleneck.*

        Parameters
        ----------
        dim : Hashable
            Specifies the dimension along which to propagate values when
            filling.
        limit : int or None, optional
            The maximum number of consecutive NaN values to forward fill. In
            other words, if there is a gap with more than this number of
            consecutive NaNs, it will only be partially filled. Must be greater
            than 0 or None for no limit. Must be None or greater than or equal
            to axis length if filling along chunked axes (dimensions).

        Returns
        -------
        Dataset
        

## Dataset.bfill {doc}
Fill NaN values by propagating values backward

        *Requires bottleneck.*

        Parameters
        ----------
        dim : Hashable
            Specifies the dimension along which to propagate values when
            filling.
        limit : int or None, optional
            The maximum number of consecutive NaN values to backward fill. In
            other words, if there is a gap with more than this number of
            consecutive NaNs, it will only be partially filled. Must be greater
            than 0 or None for no limit. Must be None or greater than or equal
            to axis length if filling along chunked axes (dimensions).

        Returns
        -------
        Dataset
        

## Dataset.combine_first {doc}
Combine two Datasets, default to data_vars of self.

        The new coordinates follow the normal broadcasting and alignment rules
        of ``join='outer'``.  Vacant cells in the expanded coordinates are
        filled with np.nan.

        Parameters
        ----------
        other : Dataset
            Used to fill all matching missing values in this array.

        Returns
        -------
        Dataset
        

## Dataset.reduce {doc}
Reduce this dataset by applying `func` along some dimension(s).

        Parameters
        ----------
        func : callable
            Function which can be called in the form
            `f(x, axis=axis, **kwargs)` to return the result of reducing an
            np.ndarray over an integer valued axis.
        dim : str, Iterable of Hashable or None, optional
            Dimension(s) over which to apply `func`. By default `func` is
            applied over all dimensions.
        keep_attrs : bool or None, optional
            If True, the dataset's attributes (`attrs`) will be copied from
            the original object to the new one.  If False (default), the new
            object will be returned without attributes.
        keepdims : bool, default: False
            If True, the dimensions which are reduced are left in the result
            as dimensions of size one. Coordinates that use these dimensions
            are removed.
        numeric_only : bool, default: False
            If True, only apply ``func`` to variables with a numeric dtype.
        **kwargs : Any
            Additional keyword arguments passed on to ``func``.

        Returns
        -------
        reduced : Dataset
            Dataset with this object's DataArrays replaced with new DataArrays
            of summarized data and the indicated dimension(s) removed.
        

## Dataset.reduce#for:name, var in self._variables.items()/if:name in self.coords/else/if:not reduce_dims or not numeric_only or np.issubdtype(var.dtype, np.number) or (var.dtype == np.bool_)/assign:reduce_maybe_single {lead~1}
Some reduction functions (e.g. std, var) need to run on variables
that don't have the reduce dims: PR5393

## Dataset.reduce#for:name, var in self._variables.items()/if:name in self.coords/else/if:not reduce_dims or not numeric_only or np.issubdtype(var.dtype, np.number) or (var.dtype == np.bool_)/assign:reduce_maybe_single {lead~2}
prefer to aggregate over axis=None rather than
axis=(0, 1) if they will be equivalent, because
the former is often more efficient
keep single-element dims as list, to support Hashables

## Dataset.apply {doc}

        Backward compatible implementation of ``map``

        See Also
        --------
        Dataset.map
        

## Dataset.assign#assign:results {lead}
do all calculations first...

## Dataset.assign#call:data.update {lead}
... and then assign

## Dataset.to_array {doc}
Convert this dataset into an xarray.DataArray

        The data variables of this dataset will be broadcast against each other
        and stacked along the first axis of the new array. All coordinates of
        this dataset will remain coordinates.

        Parameters
        ----------
        dim : Hashable, default: "variable"
            Name of the new dimension.
        name : Hashable or None, optional
            Name of the new data array.

        Returns
        -------
        array : xarray.DataArray
        

## Dataset._normalize_dim_order {doc}

        Check the validity of the provided dimensions if any and return the mapping
        between dimension name and their size.

        Parameters
        ----------
        dim_order: Sequence of Hashable or None, optional
            Dimension order to validate (default to the alphabetical order if None).

        Returns
        -------
        result : dict[Hashable, int]
            Validated dimensions mapping.

        

## Dataset.to_pandas {doc}
Convert this dataset into a pandas object without changing the number of dimensions.

        The type of the returned object depends on the number of Dataset
        dimensions:

        * 0D -> `pandas.Series`
        * 1D -> `pandas.DataFrame`

        Only works for Datasets with 1 or fewer dimensions.
        

## Dataset.to_dataframe {doc}
Convert this dataset into a pandas.DataFrame.

        Non-index variables in this dataset form the columns of the
        DataFrame. The DataFrame is indexed by the Cartesian product of
        this dataset's indices.

        Parameters
        ----------
        dim_order: Sequence of Hashable or None, optional
            Hierarchical dimension order for the resulting dataframe. All
            arrays are transposed to this order and then written out as flat
            vectors in contiguous order, so the last dimension in this list
            will be contiguous in the resulting DataFrame. This has a major
            influence on which operations are efficient on the resulting
            dataframe.

            If provided, must include all dimensions of this dataset. By
            default, dimensions are sorted alphabetically.

        Returns
        -------
        result : DataFrame
            Dataset as a pandas DataFrame.

        

## Dataset._set_sparse_data_from_dataframe#for:name, values in arrays/assign:dtype, fill_value {lead}
In virtually all real use cases, the sparse array will now have
missing values and needs a fill_value. For consistency, don't
special case the rare exceptions (e.g., dtype=int without a
MultiIndex).

## Dataset._set_numpy_data_from_dataframe#assign:shape {lead}
NB: similar, more general logic, now exists in
variable.unstack_once; we could consider combining them at some
point.

## Dataset._set_numpy_data_from_dataframe#assign:missing_values {lead}
We already verified that the MultiIndex has all unique values, so
there are missing values if and only if the size of output arrays is
larger that the index.

## Dataset._set_numpy_data_from_dataframe#for:name, values in arrays/if:missing_values {lead}
NumPy indexing is much faster than using DataFrame.reindex() to
fill in missing values:
https://stackoverflow.com/a/35049899/809705

## Dataset._set_numpy_data_from_dataframe#for:name, values in arrays/if:missing_values/else/assign:data {lead}
If there are no missing values, keep the existing dtype
instead of promoting to support NA, e.g., keep integer
columns as integers.
TODO: consider removing this special case, which doesn't
exist for sparse=True.

## Dataset.from_dataframe {doc}
Convert a pandas.DataFrame into an xarray.Dataset

        Each column will be converted into an independent variable in the
        Dataset. If the dataframe's index is a MultiIndex, it will be expanded
        into a tensor product of one-dimensional indices (filling in missing
        values with NaN). This method will produce a Dataset very similar to
        that on which the 'to_dataframe' method was called, except with
        possibly redundant dimensions (since all dataset variables will have
        the same dimensionality)

        Parameters
        ----------
        dataframe : DataFrame
            DataFrame from which to copy data and indices.
        sparse : bool, default: False
            If true, create a sparse arrays instead of dense numpy arrays. This
            can potentially save a large amount of memory if the DataFrame has
            a MultiIndex. Requires the sparse package (sparse.pydata.org).

        Returns
        -------
        New Dataset.

        See Also
        --------
        xarray.DataArray.from_series
        pandas.DataFrame.to_xarray
        

## Dataset.from_dataframe#returns {post}
TODO: Add an option to remove dimensions along which the variables
are constant, to enable consistent serialization to/from a dataframe,
even if some variables have different dimensionality.

## Dataset.from_dataframe#assign:arrays {lead}
Cast to a NumPy array first, in case the Series is a pandas Extension
array (which doesn't have a valid NumPy dtype)
TODO: allow users to control how this casting happens, e.g., by
forwarding arguments to pandas.Series.to_numpy?

## Dataset.to_dask_dataframe {doc}

        Convert this dataset into a dask.dataframe.DataFrame.

        The dimensions, coordinates and data variables in this dataset form
        the columns of the DataFrame.

        Parameters
        ----------
        dim_order : list, optional
            Hierarchical dimension order for the resulting dataframe. All
            arrays are transposed to this order and then written out as flat
            vectors in contiguous order, so the last dimension in this list
            will be contiguous in the resulting DataFrame. This has a major
            influence on which operations are efficient on the resulting dask
            dataframe.

            If provided, must include all dimensions of this dataset. By
            default, dimensions are sorted alphabetically.
        set_index : bool, default: False
            If set_index=True, the dask DataFrame is indexed by this dataset's
            coordinate. Since dask DataFrames do not support multi-indexes,
            set_index only works if the dataset only contains one dimension.

        Returns
        -------
        dask.dataframe.DataFrame
        

## Dataset.to_dask_dataframe#for:name in columns/try/except:KeyError/assign:size {lead}
dimension without a matching coordinate

## Dataset.to_dask_dataframe#for:name in columns/if:isinstance(var, IndexVariable) {lead}
IndexVariable objects have a dummy .chunk() method

## Dataset.to_dask_dataframe#if:set_index/if:len(dim_order) == 1/else/assign:df {lead}
triggers an error about multi-indexes, even if only one
dimension is passed

## Dataset.to_dict {doc}

        Convert this dataset to a dictionary following xarray naming
        conventions.

        Converts all variables and attributes to native Python objects
        Useful for converting to json. To avoid datetime incompatibility
        use decode_times=False kwarg in xarrray.open_dataset.

        Parameters
        ----------
        data : bool, default: True
            Whether to include the actual data in the dictionary. When set to
            False, returns just the schema.
        encoding : bool, default: False
            Whether to include the Dataset's encoding in the dictionary.

        Returns
        -------
        d : dict
            Dict with keys: "coords", "attrs", "dims", "data_vars" and optionally
            "encoding".

        See Also
        --------
        Dataset.from_dict
        DataArray.to_dict
        

## Dataset.from_dict#assign:coords {lead}
what if coords aren't dims?

## Dataset._inplace_binary_op#if:isinstance(other, (DataArray, Dataset)) {lead}
we don't actually modify arrays in-place with in-place Dataset
arithmetic -- this lets us automatically align things

## Dataset._calculate_binary_op#if:utils.is_dict_like(other) and not isinstance(other, Dataset)/assign:new_data_vars {lead}
can't use our shortcut of doing the binary operation with
Variable objects, so apply over our data vars instead.

## Dataset.diff#assign:slice_start {lead}
prepare slices

## Dataset.diff#if:label == "upper" {lead}
prepare new coordinate

## Dataset.quantile#if:interpolation is not None {lead}
interpolation renamed to method in version 0.21.0
check here and in variable to avoid repeated warnings

## Dataset.quantile#assign:coord_names {lead}
construct the new dataset

## Dataset.rank {doc}
Ranks the data.

        Equal values are assigned a rank that is the average of the ranks that
        would have been otherwise assigned to all of the values within
        that set.
        Ranks begin at 1, not 0. If pct is True, computes percentage ranks.

        NaNs in the input array are returned as NaNs.

        The `bottleneck` library is required.

        Parameters
        ----------
        dim : Hashable
            Dimension over which to compute rank.
        pct : bool, default: False
            If True, compute percentage ranks, otherwise compute integer ranks.
        keep_attrs : bool or None, optional
            If True, the dataset's attributes (`attrs`) will be copied from
            the original object to the new one.  If False, the new
            object will be returned without attributes.

        Returns
        -------
        ranked : Dataset
            Variables that do not depend on `dim` are dropped.
        

## Dataset.differentiate {doc}
 Differentiate with the second order accurate central
        differences.

        .. note::
            This feature is limited to simple cartesian geometry, i.e. coord
            must be one dimensional.

        Parameters
        ----------
        coord : Hashable
            The coordinate to be used to compute the gradient.
        edge_order : {1, 2}, default: 1
            N-th order accurate differences at the boundaries.
        datetime_unit : None or {"Y", "M", "W", "D", "h", "m", "s", "ms", \
            "us", "ns", "ps", "fs", "as", None}, default: None
            Unit to compute gradient. Only valid for datetime coordinate.

        Returns
        -------
        differentiated: Dataset

        See also
        --------
        numpy.gradient: corresponding numpy function
        

## Dataset.differentiate#if:_contains_datetime_like_objects(coord_var)/if:coord_var.dtype.kind in "mM" and datetime_unit is None/elif:datetime_unit is None/assign:datetime_unit {trail}
Default to seconds for cftime objects

## Dataset._integrate_one#if:_contains_datetime_like_objects(coord_var)/if:coord_var.dtype.kind in "mM" and datetime_unit is None/elif:datetime_unit is None/assign:datetime_unit {trail}
Default to seconds for cftime objects

## Dataset.real {doc}

        The real part of each data variable.

        See Also
        --------
        numpy.ndarray.real
        

## Dataset.imag {doc}

        The imaginary part of each data variable.

        See Also
        --------
        numpy.ndarray.imag
        

## Dataset.unify_chunks {doc}
Unify chunk size along all chunked dimensions of this Dataset.

        Returns
        -------
        Dataset with consistent chunk sizes for all dask-array variables

        See Also
        --------
        dask.array.core.unify_chunks
        

## Dataset.polyfit {doc}

        Least squares polynomial fit.

        This replicates the behaviour of `numpy.polyfit` but differs by skipping
        invalid values when `skipna = True`.

        Parameters
        ----------
        dim : hashable
            Coordinate along which to fit the polynomials.
        deg : int
            Degree of the fitting polynomial.
        skipna : bool or None, optional
            If True, removes all invalid values before fitting each 1D slices of the array.
            Default is True if data is stored in a dask.array or if there is any
            invalid values, False otherwise.
        rcond : float or None, optional
            Relative condition number to the fit.
        w : hashable or Any, optional
            Weights to apply to the y-coordinate of the sample points.
            Can be an array-like object or the name of a coordinate in the dataset.
        full : bool, default: False
            Whether to return the residuals, matrix rank and singular values in addition
            to the coefficients.
        cov : bool or "unscaled", default: False
            Whether to return to the covariance matrix in addition to the coefficients.
            The matrix is not scaled if `cov='unscaled'`.

        Returns
        -------
        polyfit_results : Dataset
            A single dataset which contains (for each "var" in the input dataset):

            [var]_polyfit_coefficients
                The coefficients of the best fit for each variable in this dataset.
            [var]_polyfit_residuals
                The residuals of the least-square computation for each variable (only included if `full=True`)
                When the matrix rank is deficient, np.nan is returned.
            [dim]_matrix_rank
                The effective rank of the scaled Vandermonde coefficient matrix (only included if `full=True`)
                The rank is computed ignoring the NaN values that might be skipped.
            [dim]_singular_values
                The singular values of the scaled Vandermonde coefficient matrix (only included if `full=True`)
            [var]_polyfit_covariance
                The covariance matrix of the polynomial coefficient estimates (only included if `full=False` and `cov=True`)

        Warns
        -----
        RankWarning
            The rank of the coefficient matrix in the least-squares fit is deficient.
            The warning is not raised with in-memory (not dask) data and `full=True`.

        See Also
        --------
        numpy.polyfit
        numpy.polyval
        xarray.polyval
        

## Dataset.polyfit#if:w is not None {lead}
Weights:

## Dataset.polyfit#assign:scale {lead}
Scaling

## Dataset.polyfit#for:name, da in self.data_vars.items()/if:is_duck_dask_array(da.data) and ( rank != order or full or skipna is None )/assign:skipna_da {lead}
Current algorithm with dask and skipna=False neither supports
deficient ranks nor does it output the "full" info (issue dask/dask#6516)

## Dataset.polyfit#for:name, da in self.data_vars.items()/with:warnings.catch_warnings()/if:full {trail}
Copy np.polyfit behavior

## Dataset.polyfit#for:name, da in self.data_vars.items()/with:warnings.catch_warnings()/if:full/else {trail}
Raise only once per variable

## Dataset.polyfit#for:name, da in self.data_vars.items()/if:isinstance(name, str)/else/assign:name {lead}
Thus a ReprObject => polyfit was called on a DataArray

## Dataset.pad#assign:xindexes {lead}
keep indexes that won't be affected by pad and drop all other indexes

## Dataset.pad#for:name, var in self.variables.items()/if:not var_pad_width/else/if:(name,) == var.dims {lead}
reset default index of dimension coordinates

## Dataset.argmin {doc}
Indices of the minima of the member variables.

        If there are multiple minima, the indices of the first one found will be
        returned.

        Parameters
        ----------
        dim : Hashable, optional
            The dimension over which to find the minimum. By default, finds minimum over
            all dimensions - for now returning an int for backward compatibility, but
            this is deprecated, in future will be an error, since DataArray.argmin will
            return a dict with indices for all dimensions, which does not make sense for
            a Dataset.
        keep_attrs : bool, optional
            If True, the attributes (`attrs`) will be copied from the original
            object to the new one.  If False (default), the new object will be
            returned without attributes.
        skipna : bool, optional
            If True, skip missing values (as marked by NaN). By default, only
            skips missing values for float dtypes; other dtypes either do not
            have a sentinel missing value (int) or skipna=True has not been
            implemented (object, datetime64 or timedelta64).

        Returns
        -------
        result : Dataset

        See Also
        --------
        DataArray.argmin
        

## Dataset.argmin#if:dim is None or (not isinstance(dim, Sequence) and dim is not ...) or isinstance(dim, str)/assign:argmin_func {lead}
Return int index if single dimension is passed, and is not part of a
sequence

## Dataset.argmax {doc}
Indices of the maxima of the member variables.

        If there are multiple maxima, the indices of the first one found will be
        returned.

        Parameters
        ----------
        dim : str, optional
            The dimension over which to find the maximum. By default, finds maximum over
            all dimensions - for now returning an int for backward compatibility, but
            this is deprecated, in future will be an error, since DataArray.argmax will
            return a dict with indices for all dimensions, which does not make sense for
            a Dataset.
        keep_attrs : bool, optional
            If True, the attributes (`attrs`) will be copied from the original
            object to the new one.  If False (default), the new object will be
            returned without attributes.
        skipna : bool, optional
            If True, skip missing values (as marked by NaN). By default, only
            skips missing values for float dtypes; other dtypes either do not
            have a sentinel missing value (int) or skipna=True has not been
            implemented (object, datetime64 or timedelta64).

        Returns
        -------
        result : Dataset

        See Also
        --------
        DataArray.argmax

        

## Dataset.argmax#if:dim is None or (not isinstance(dim, Sequence) and dim is not ...) or isinstance(dim, str)/assign:argmax_func {lead}
Return int index if single dimension is passed, and is not part of a
sequence

## Dataset.query#assign:queries {lead}
allow queries to be given either as a dict or as kwargs

## Dataset.query#for:dim, expr in queries.items() {lead}
check queries

## Dataset.query#assign:indexers {lead}
evaluate the queries to create the indexers

## Dataset.query#return {lead}
apply the selection

## Dataset.curvefit {doc}

        Curve fitting optimization for arbitrary functions.

        Wraps `scipy.optimize.curve_fit` with `apply_ufunc`.

        Parameters
        ----------
        coords : hashable, DataArray, or sequence of hashable or DataArray
            Independent coordinate(s) over which to perform the curve fitting. Must share
            at least one dimension with the calling object. When fitting multi-dimensional
            functions, supply `coords` as a sequence in the same order as arguments in
            `func`. To fit along existing dimensions of the calling object, `coords` can
            also be specified as a str or sequence of strs.
        func : callable
            User specified function in the form `f(x, *params)` which returns a numpy
            array of length `len(x)`. `params` are the fittable parameters which are optimized
            by scipy curve_fit. `x` can also be specified as a sequence containing multiple
            coordinates, e.g. `f((x0, x1), *params)`.
        reduce_dims : str, Iterable of Hashable or None, optional
            Additional dimension(s) over which to aggregate while fitting. For example,
            calling `ds.curvefit(coords='time', reduce_dims=['lat', 'lon'], ...)` will
            aggregate all lat and lon points and fit the specified function along the
            time dimension.
        skipna : bool, default: True
            Whether to skip missing values when fitting. Default is True.
        p0 : dict-like, optional
            Optional dictionary of parameter names to initial guesses passed to the
            `curve_fit` `p0` arg. If none or only some parameters are passed, the rest will
            be assigned initial values following the default scipy behavior.
        bounds : dict-like, optional
            Optional dictionary of parameter names to bounding values passed to the
            `curve_fit` `bounds` arg. If none or only some parameters are passed, the rest
            will be unbounded following the default scipy behavior.
        param_names : sequence of hashable, optional
            Sequence of names for the fittable parameters of `func`. If not supplied,
            this will be automatically determined by arguments of `func`. `param_names`
            should be manually supplied when fitting a function that takes a variable
            number of parameters.
        **kwargs : optional
            Additional keyword arguments to passed to scipy curve_fit.

        Returns
        -------
        curvefit_results : Dataset
            A single dataset which contains:

            [var]_curvefit_coefficients
                The coefficients of the best fit.
            [var]_curvefit_covariance
                The covariance matrix of the coefficient estimates.

        See Also
        --------
        Dataset.polyfit
        scipy.optimize.curve_fit
        

## Dataset.curvefit#for:coord in coords_ {lead}
Determine whether any coords are dims on self

## Dataset.curvefit#assign:coords_~2 {lead}
Broadcast all coords with each other

## Dataset.curvefit._wrapper#assign:x~1 {lead}
Wrap curve_fit with raveled coordinates and pointwise NaN handling

## Dataset.drop_duplicates {doc}
Returns a new Dataset with duplicate dimension values removed.

        Parameters
        ----------
        dim : dimension label or labels
            Pass `...` to drop duplicates along all dimensions.
        keep : {"first", "last", False}, default: "first"
            Determines which duplicates (if any) to keep.
            - ``"first"`` : Drop duplicates except for the first occurrence.
            - ``"last"`` : Drop duplicates except for the last occurrence.
            - False : Drop all duplicates.

        Returns
        -------
        Dataset

        See Also
        --------
        DataArray.drop_duplicates
        

## Dataset.convert_calendar {doc}
Convert the Dataset to another calendar.

        Only converts the individual timestamps, does not modify any data except
        in dropping invalid/surplus dates or inserting missing dates.

        If the source and target calendars are either no_leap, all_leap or a
        standard type, only the type of the time array is modified.
        When converting to a leap year from a non-leap year, the 29th of February
        is removed from the array. In the other direction the 29th of February
        will be missing in the output, unless `missing` is specified,
        in which case that value is inserted.

        For conversions involving `360_day` calendars, see Notes.

        This method is safe to use with sub-daily data as it doesn't touch the
        time part of the timestamps.

        Parameters
        ---------
        calendar : str
            The target calendar name.
        dim : Hashable, default: "time"
            Name of the time coordinate.
        align_on : {None, 'date', 'year'}, optional
            Must be specified when either source or target is a `360_day` calendar,
            ignored otherwise. See Notes.
        missing : Any or None, optional
            By default, i.e. if the value is None, this method will simply attempt
            to convert the dates in the source calendar to the same dates in the
            target calendar, and drop any of those that are not possible to
            represent.  If a value is provided, a new time coordinate will be
            created in the target calendar with the same frequency as the original
            time coordinate; for any dates that are not present in the source, the
            data will be filled with this value.  Note that using this mode requires
            that the source data have an inferable frequency; for more information
            see :py:func:`xarray.infer_freq`.  For certain frequency, source, and
            target calendar combinations, this could result in many missing values, see notes.
        use_cftime : bool or None, optional
            Whether to use cftime objects in the output, only used if `calendar`
            is one of {"proleptic_gregorian", "gregorian" or "standard"}.
            If True, the new time axis uses cftime objects.
            If None (default), it uses :py:class:`numpy.datetime64` values if the
            date range permits it, and :py:class:`cftime.datetime` objects if not.
            If False, it uses :py:class:`numpy.datetime64`  or fails.

        Returns
        -------
        Dataset
            Copy of the dataarray with the time coordinate converted to the
            target calendar. If 'missing' was None (default), invalid dates in
            the new calendar are dropped, but missing dates are not inserted.
            If `missing` was given, the new data is reindexed to have a time axis
            with the same frequency as the source, but in the new calendar; any
            missing datapoints are filled with `missing`.

        Notes
        -----
        Passing a value to `missing` is only usable if the source's time coordinate as an
        inferable frequencies (see :py:func:`~xarray.infer_freq`) and is only appropriate
        if the target coordinate, generated from this frequency, has dates equivalent to the
        source. It is usually **not** appropriate to use this mode with:

        - Period-end frequencies : 'A', 'Y', 'Q' or 'M', in opposition to 'AS' 'YS', 'QS' and 'MS'
        - Sub-monthly frequencies that do not divide a day evenly : 'W', 'nD' where `N != 1`
            or 'mH' where 24 % m != 0).

        If one of the source or target calendars is `"360_day"`, `align_on` must
        be specified and two options are offered.

        - "year"
            The dates are translated according to their relative position in the year,
            ignoring their original month and day information, meaning that the
            missing/surplus days are added/removed at regular intervals.

            From a `360_day` to a standard calendar, the output will be missing the
            following dates (day of year in parentheses):

            To a leap year:
                January 31st (31), March 31st (91), June 1st (153), July 31st (213),
                September 31st (275) and November 30th (335).
            To a non-leap year:
                February 6th (36), April 19th (109), July 2nd (183),
                September 12th (255), November 25th (329).

            From a standard calendar to a `"360_day"`, the following dates in the
            source array will be dropped:

            From a leap year:
                January 31st (31), April 1st (92), June 1st (153), August 1st (214),
                September 31st (275), December 1st (336)
            From a non-leap year:
                February 6th (37), April 20th (110), July 2nd (183),
                September 13th (256), November 25th (329)

            This option is best used on daily and subdaily data.

        - "date"
            The month/day information is conserved and invalid dates are dropped
            from the output. This means that when converting from a `"360_day"` to a
            standard calendar, all 31st (Jan, March, May, July, August, October and
            December) will be missing as there is no equivalent dates in the
            `"360_day"` calendar and the 29th (on non-leap years) and 30th of February
            will be dropped as there are no equivalent dates in a standard calendar.

            This option is best used with data on a frequency coarser than daily.
        

## Dataset.interp_calendar {doc}
Interpolates the Dataset to another calendar based on decimal year measure.

        Each timestamp in `source` and `target` are first converted to their decimal
        year equivalent then `source` is interpolated on the target coordinate.
        The decimal year of a timestamp is its year plus its sub-year component
        converted to the fraction of its year. For example "2000-03-01 12:00" is
        2000.1653 in a standard calendar or 2000.16301 in a `"noleap"` calendar.

        This method should only be used when the time (HH:MM:SS) information of
        time coordinate is not important.

        Parameters
        ----------
        target: DataArray or DatetimeIndex or CFTimeIndex
            The target time coordinate of a valid dtype
            (np.datetime64 or cftime objects)
        dim : Hashable, default: "time"
            The time coordinate name.

        Return
        ------
        DataArray
            The source interpolated on the decimal years of target,
        

## Dataset.groupby {doc}
Returns a DatasetGroupBy object for performing grouped operations.

        Parameters
        ----------
        group : Hashable, DataArray or IndexVariable
            Array whose unique values should be used to group this array. If a
            string, must be the name of a variable contained in this dataset.
        squeeze : bool, default: True
            If "group" is a dimension of any arrays in this dataset, `squeeze`
            controls whether the subarrays have a dimension of length 1 along
            that dimension or if the dimension is squeezed out.
        restore_coord_dims : bool, default: False
            If True, also restore the dimension order of multi-dimensional
            coordinates.

        Returns
        -------
        grouped : DatasetGroupBy
            A `DatasetGroupBy` object patterned after `pandas.GroupBy` that can be
            iterated over in the form of `(unique_value, grouped_array)` pairs.

        See Also
        --------
        Dataset.groupby_bins
        DataArray.groupby
        core.groupby.DatasetGroupBy
        pandas.DataFrame.groupby
        

## Dataset.groupby#if:not isinstance(squeeze, bool) {lead}
While we don't generally check the type of every arg, passing
multiple dimensions as multiple arguments is common enough, and the
consequences hidden enough (strings evaluate as true) to warrant
checking here.
A future version could make squeeze kwarg only, but would face
backward-compat issues.

## Dataset.groupby_bins {doc}
Returns a DatasetGroupBy object for performing grouped operations.

        Rather than using all unique values of `group`, the values are discretized
        first by applying `pandas.cut` [1]_ to `group`.

        Parameters
        ----------
        group : Hashable, DataArray or IndexVariable
            Array whose binned values should be used to group this array. If a
            string, must be the name of a variable contained in this dataset.
        bins : int or array-like
            If bins is an int, it defines the number of equal-width bins in the
            range of x. However, in this case, the range of x is extended by .1%
            on each side to include the min or max values of x. If bins is a
            sequence it defines the bin edges allowing for non-uniform bin
            width. No extension of the range of x is done in this case.
        right : bool, default: True
            Indicates whether the bins include the rightmost edge or not. If
            right == True (the default), then the bins [1,2,3,4] indicate
            (1,2], (2,3], (3,4].
        labels : array-like or bool, default: None
            Used as labels for the resulting bins. Must be of the same length as
            the resulting bins. If False, string bin labels are assigned by
            `pandas.cut`.
        precision : int, default: 3
            The precision at which to store and display the bins labels.
        include_lowest : bool, default: False
            Whether the first interval should be left-inclusive or not.
        squeeze : bool, default: True
            If "group" is a dimension of any arrays in this dataset, `squeeze`
            controls whether the subarrays have a dimension of length 1 along
            that dimension or if the dimension is squeezed out.
        restore_coord_dims : bool, default: False
            If True, also restore the dimension order of multi-dimensional
            coordinates.

        Returns
        -------
        grouped : DatasetGroupBy
            A `DatasetGroupBy` object patterned after `pandas.GroupBy` that can be
            iterated over in the form of `(unique_value, grouped_array)` pairs.
            The name of the group has the added suffix `_bins` in order to
            distinguish it from the original variable.

        See Also
        --------
        Dataset.groupby
        DataArray.groupby_bins
        core.groupby.DatasetGroupBy
        pandas.DataFrame.groupby

        References
        ----------
        .. [1] http://pandas.pydata.org/pandas-docs/stable/generated/pandas.cut.html
        

## Dataset.weighted {doc}

        Weighted Dataset operations.

        Parameters
        ----------
        weights : DataArray
            An array of weights associated with the values in this Dataset.
            Each value in the data contributes to the reduction operation
            according to its associated weight.

        Notes
        -----
        ``weights`` must be a DataArray and cannot contain missing values.
        Missing values can be replaced by ``weights.fillna(0)``.

        Returns
        -------
        core.weighted.DatasetWeighted

        See Also
        --------
        DataArray.weighted
        

## Dataset.rolling {doc}

        Rolling window object for Datasets.

        Parameters
        ----------
        dim : dict, optional
            Mapping from the dimension name to create the rolling iterator
            along (e.g. `time`) to its moving window size.
        min_periods : int or None, default: None
            Minimum number of observations in window required to have a value
            (otherwise result is NA). The default, None, is equivalent to
            setting min_periods equal to the size of the window.
        center : bool or Mapping to int, default: False
            Set the labels at the center of the window.
        **window_kwargs : optional
            The keyword arguments form of ``dim``.
            One of dim or window_kwargs must be provided.

        Returns
        -------
        core.rolling.DatasetRolling

        See Also
        --------
        core.rolling.DatasetRolling
        DataArray.rolling
        

## Dataset.coarsen {doc}

        Coarsen object for Datasets.

        Parameters
        ----------
        dim : mapping of hashable to int, optional
            Mapping from the dimension name to the window size.
        boundary : {"exact", "trim", "pad"}, default: "exact"
            If 'exact', a ValueError will be raised if dimension size is not a
            multiple of the window size. If 'trim', the excess entries are
            dropped. If 'pad', NA will be padded.
        side : {"left", "right"} or mapping of str to {"left", "right"}, default: "left"
        coord_func : str or mapping of hashable to str, default: "mean"
            function (name) that is applied to the coordinates,
            or a mapping from coordinate name to function (name).

        Returns
        -------
        core.rolling.DatasetCoarsen

        See Also
        --------
        core.rolling.DatasetCoarsen
        DataArray.coarsen
        

## Dataset.resample {doc}
Returns a Resample object for performing resampling operations.

        Handles both downsampling and upsampling. The resampled
        dimension must be a datetime-like coordinate. If any intervals
        contain no values from the original object, they will be given
        the value ``NaN``.

        Parameters
        ----------
        indexer : Mapping of Hashable to str, optional
            Mapping from the dimension name to resample frequency [1]_. The
            dimension must be datetime-like.
        skipna : bool, optional
            Whether to skip missing values when aggregating in downsampling.
        closed : {"left", "right"}, optional
            Side of each interval to treat as closed.
        label : {"left", "right"}, optional
            Side of each interval to use for labeling.
        base : int, optional
            For frequencies that evenly subdivide 1 day, the "origin" of the
            aggregated intervals. For example, for "24H" frequency, base could
            range from 0 through 23.
        origin : {'epoch', 'start', 'start_day', 'end', 'end_day'}, pd.Timestamp, datetime.datetime, np.datetime64, or cftime.datetime, default 'start_day'
            The datetime on which to adjust the grouping. The timezone of origin
            must match the timezone of the index.

            If a datetime is not used, these values are also supported:
            - 'epoch': `origin` is 1970-01-01
            - 'start': `origin` is the first value of the timeseries
            - 'start_day': `origin` is the first day at midnight of the timeseries
            - 'end': `origin` is the last value of the timeseries
            - 'end_day': `origin` is the ceiling midnight of the last day
        offset : pd.Timedelta, datetime.timedelta, or str, default is None
            An offset timedelta added to the origin.
        loffset : timedelta or str, optional
            Offset used to adjust the resampled time labels. Some pandas date
            offset strings are supported.
        restore_coord_dims : bool, optional
            If True, also restore the dimension order of multi-dimensional
            coordinates.
        **indexer_kwargs : str
            The keyword arguments form of ``indexer``.
            One of indexer or indexer_kwargs must be provided.

        Returns
        -------
        resampled : core.resample.DataArrayResample
            This object resampled.

        See Also
        --------
        DataArray.resample
        pandas.Series.resample
        pandas.DataFrame.resample

        References
        ----------
        .. [1] http://pandas.pydata.org/pandas-docs/stable/timeseries.html#offset-aliases
        
