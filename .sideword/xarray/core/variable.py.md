---
style: numpy
---

## <module>#import:xarray {trail}
only for Dataset and DataArray

## BASIC_INDEXING_TYPES {lead}
https://github.com/python/mypy/issues/224

## MissingDimensionsError {doc}
Error class used when we can't safely guess a dimension name.

## MissingDimensionsError {post}
inherits from ValueError for backward compatibility
TODO: move this to an xarray.exceptions module?

## as_variable {doc}
Convert an object into a Variable.

    Parameters
    ----------
    obj : object
        Object to convert into a Variable.

        - If the object is already a Variable, return a shallow copy.
        - Otherwise, if the object has 'dims' and 'data' attributes, convert
          it into a new Variable.
        - If all else fails, attempt to convert the object into a Variable by
          unpacking it into the arguments for creating a new Variable.
    name : str, optional
        If provided:

        - `obj` can be a 1D array, which is assumed to label coordinate values
          along a dimension of this given name.
        - Variables with name matching one of their dimensions are converted
          into `IndexVariable` objects.

    Returns
    -------
    var : Variable
        The newly created variable.

    

## as_variable#if:isinstance(obj, DataArray) {lead}
TODO: consider extending this method to automatically handle Iris and

## as_variable#if:isinstance(obj, DataArray)/assign:obj {lead}
extract the primary Variable from DataArrays

## as_variable#if:isinstance(obj, Variable)/elif:isinstance(obj, tuple)/try/except:(TypeError, ValueError)/raise:error.__class__ {lead}
use .format() instead of % because it handles tuples consistently

## as_variable#if:name is not None and name in obj.dims/if:obj.ndim != 1 {lead}
convert the Variable into an Index

## _maybe_wrap_data {doc}

    Put pandas.Index and numpy.ndarray arguments in adapter objects to ensure
    they can be indexed properly.

    NumpyArrayAdapter, PandasIndexingAdapter and LazilyIndexedArray should
    all pass through unmodified.
    

## _possibly_convert_objects {doc}
Convert arrays of datetime.datetime and datetime.timedelta objects into
    datetime64 and timedelta64, according to the pandas convention. For the time
    being, convert any non-nanosecond precision DatetimeIndex or TimedeltaIndex
    objects to nanosecond precision.  While pandas is relaxing this in version
    2.0.0, in xarray we will need to make sure we are ready to handle
    non-nanosecond precision datetimes or timedeltas in our code before allowing
    such values to pass through unchanged.  Converting to nanosecond precision
    through pandas.Series objects ensures that datetimes and timedeltas are
    within the valid date range for ns precision, as pandas will raise an error
    if they are not.
    

## _possibly_convert_datetime_or_timedelta_index {doc}
For the time being, convert any non-nanosecond precision DatetimeIndex or
    TimedeltaIndex objects to nanosecond precision.  While pandas is relaxing
    this in version 2.0.0, in xarray we will need to make sure we are ready to
    handle non-nanosecond precision datetimes or timedeltas in our code
    before allowing such values to pass through unchanged.

## as_compatible_data {doc}
Prepare and wrap data to put in a Variable.

    - If data does not have the necessary attributes, convert it to ndarray.
    - If data has dtype=datetime64, ensure that it has ns precision. If it's a
      pandas.Timestamp, convert it to datetime64.
    - If data is already a pandas or xarray object (other than an Index), just
      use the values.

    Finally, wrap it up with an adapter if necessary.
    

## as_compatible_data#if:fastpath and getattr(data, "ndim", 0) > 0/return {lead}
can't use fastpath (yet) for scalars

## as_compatible_data#if:isinstance(data, pd.Timestamp)/assign:data {lead}
TODO: convert, handle datetime objects, too

## as_compatible_data#if:isinstance(data, (pd.Series, pd.Index, pd.DataFrame)) {lead}
we don't want nested self-described arrays

## as_compatible_data#assign:data {lead}
validate whether the data is valid data types.

## _as_array_or_item {doc}
Return the given values as a numpy array, or as an individual item if
    it's a 0d datetime64 or timedelta64 array.

    Importantly, this function does not copy data if it is already an ndarray -
    otherwise, it will not be possible to update Variable values in place.

    This function mostly exists because 0-dimensional ndarrays with
    dtype=datetime64 are broken :(
    https://github.com/numpy/numpy/issues/4337
    https://github.com/numpy/numpy/issues/7619

    TODO: remove this (replace with np.asarray) once these issues are fixed
    

## Variable {doc}
A netcdf-like variable consisting of dimensions, data and attributes
    which describe a single Array. A single Variable object is not fully
    described outside the context of its parent Dataset (if you want such a
    fully described object, use a DataArray instead).

    The main functional difference between Variables and numpy arrays is that
    numerical operations on Variables implement array broadcasting by dimension
    name. For example, adding an Variable with dimensions `('time',)` to
    another Variable with dimensions `('space',)` results in a new Variable
    with dimensions `('time', 'space')`. Furthermore, numpy reduce operations
    like ``mean`` or ``sum`` are overwritten to take a "dimension" argument
    instead of an "axis".

    Variables are light-weight objects used as the building block for datasets.
    They are more primitive objects, so operations with them provide marginally
    higher performance than using DataArrays. However, manipulating data in the
    form of a Dataset or DataArray should almost always be preferred, because
    they can use more complete metadata in context of coordinate labels.
    

## Variable.__init__ {doc}

        Parameters
        ----------
        dims : str or sequence of str
            Name(s) of the the data dimension(s). Must be either a string (only
            for 1D data) or a sequence of strings with length equal to the
            number of dimensions.
        data : array_like
            Data array which supports numpy-like data access.
        attrs : dict_like or None, optional
            Attributes to assign to the new variable. If None (default), an
            empty attribute dictionary is initialized.
        encoding : dict_like or None, optional
            Dictionary specifying how to encode this array's data into a
            serialized format like netCDF4. Currently used keys (for netCDF)
            include '_FillValue', 'scale_factor', 'add_offset' and 'dtype'.
            Well-behaved code to serialize a Variable should ignore
            unrecognized encoding items.
        

## Variable.dtype {doc}

        Data-type of the array’s elements.

        See Also
        --------
        ndarray.dtype
        numpy.dtype
        

## Variable.shape {doc}

        Tuple of array dimensions.

        See Also
        --------
        numpy.ndarray.shape
        

## Variable.nbytes {doc}

        Total bytes consumed by the elements of the data array.

        If the underlying data array does not include ``nbytes``, estimates
        the bytes consumed based on the ``size`` and ``dtype``.
        

## Variable.data~1 {doc}

        The Variable's data as an array. The underlying array type
        (e.g. dask, sparse, pint) is preserved.

        See Also
        --------
        Variable.to_numpy
        Variable.as_numpy
        Variable.values
        

## Variable.astype {doc}

        Copy of the Variable object, with data cast to a specified type.

        Parameters
        ----------
        dtype : str or dtype
            Typecode or data-type to which the array is cast.
        order : {'C', 'F', 'A', 'K'}, optional
            Controls the memory layout order of the result. ‘C’ means C order,
            ‘F’ means Fortran order, ‘A’ means ‘F’ order if all the arrays are
            Fortran contiguous, ‘C’ order otherwise, and ‘K’ means as close to
            the order the array elements appear in memory as possible.
        casting : {'no', 'equiv', 'safe', 'same_kind', 'unsafe'}, optional
            Controls what kind of data casting may occur.

            * 'no' means the data types should not be cast at all.
            * 'equiv' means only byte-order changes are allowed.
            * 'safe' means only casts which can preserve values are allowed.
            * 'same_kind' means only safe casts or casts within a kind,
              like float64 to float32, are allowed.
            * 'unsafe' means any data conversions may be done.
        subok : bool, optional
            If True, then sub-classes will be passed-through, otherwise the
            returned array will be forced to be a base-class array.
        copy : bool, optional
            By default, astype always returns a newly allocated array. If this
            is set to False and the `dtype` requirement is satisfied, the input
            array is returned instead of a copy.
        keep_attrs : bool, optional
            By default, astype keeps attributes. Set to False to remove
            attributes in the returned object.

        Returns
        -------
        out : same as object
            New object with data cast to the specified type.

        Notes
        -----
        The ``order``, ``casting``, ``subok`` and ``copy`` arguments are only passed
        through to the ``astype`` method of the underlying array when a value
        different than ``None`` is supplied.
        Make sure to only supply these arguments if the underlying array class
        supports them.

        See Also
        --------
        numpy.ndarray.astype
        dask.array.Array.astype
        sparse.COO.astype
        

## Variable.load {doc}
Manually trigger loading of this variable's data from disk or a
        remote source into memory and return this variable.

        Normally, it should not be necessary to call this method in user code,
        because all xarray functions should either work on deferred data or
        load data automatically.

        Parameters
        ----------
        **kwargs : dict
            Additional keyword arguments passed on to ``dask.array.compute``.

        See Also
        --------
        dask.array.compute
        

## Variable.compute {doc}
Manually trigger loading of this variable's data from disk or a
        remote source into memory and return a new variable. The original is
        left unaltered.

        Normally, it should not be necessary to call this method in user code,
        because all xarray functions should either work on deferred data or
        load data automatically.

        Parameters
        ----------
        **kwargs : dict
            Additional keyword arguments passed on to ``dask.array.compute``.

        See Also
        --------
        dask.array.compute
        

## Variable.__dask_tokenize__#import:dask.base {lead}
Use v.data, instead of v._data, in order to cope with the wrappers
around NetCDF and the like

## Variable.values~1 {doc}
The variable's data as a numpy.ndarray

## Variable.to_base_variable {doc}
Return this variable as a base xarray.Variable

## Variable.to_index_variable {doc}
Return this variable as an xarray.IndexVariable

## Variable.to_index {doc}
Convert this variable to a pandas.Index

## Variable.to_dict {doc}
Dictionary representation of variable.

## Variable.dims~1 {doc}
Tuple of dimension names with which this variable is associated.

## Variable._broadcast_indexes {doc}
Prepare an indexing key for an indexing operation.

        Parameters
        ----------
        key : int, slice, array-like, dict or tuple of integer, slice and array-like
            Any valid input for indexing.

        Returns
        -------
        dims : tuple
            Dimension of the resultant variable.
        indexers : IndexingTuple subclass
            Tuple of integer, array-like, or slices to use when indexing
            self._data. The type of this argument indicates the type of
            indexing to perform, either basic, outer or vectorized.
        new_order : Optional[Sequence[int]]
            Optional reordering to do on the result of indexing. If not None,
            the first len(new_order) indexing should be moved to these
            positions.
        

## Variable._broadcast_indexes#assign:key~1/arg:key {trail}
key is a tuple

## Variable._broadcast_indexes#assign:key~2 {lead}
key is a tuple of full size

## Variable._broadcast_indexes#assign:key~3 {lead}
Convert a scalar Variable to an integer

## Variable._broadcast_indexes#assign:key~4 {lead}
Convert a 0d-array to an integer

## Variable._broadcast_indexes#if:all(not isinstance(k, Variable) for k in key) {lead}
Detect it can be mapped as an outer indexer
If all key is unlabeled, or
key can be mapped as an OuterIndexer.

## Variable._broadcast_indexes#assign:dims {lead}
If all key is 1-dimensional and there are no duplicate labels,
key can be mapped as an OuterIndexer.

## Variable._validate_indexers {doc}
Make sanity checks

## Variable._broadcast_indexes_outer#for:k in key/if:not isinstance(k, BASIC_INDEXING_TYPES)/if:k.size == 0/assign:k {lead}
Slice by empty list; numpy could not infer the dtype

## Variable._nonzero {doc}
Equivalent numpy's nonzero but returns a tuple of Variables.

## Variable._nonzero#assign:nonzeros {lead}
TODO we should replace dask's native nonzero
after https://github.com/dask/dask/issues/1076 is implemented.

## Variable._broadcast_indexes_vectorized#for:dim, value in zip(self.dims, key)/if:isinstance(value, slice)/else/if:variable.dtype.kind == "b" {trail}
boolean indexing case

## Variable._broadcast_indexes_vectorized#for:i, (dim, value) in enumerate(zip(self.dims, key))/if:isinstance(value, slice)/if:dim in variable_dims/assign:values {lead}
We only convert slice objects to variables if they share
a dimension with at least one other variable. Otherwise,
we can equivalently leave them as slices aknd transpose
the result. This is significantly faster/more efficient
for most array backends.

## Variable.__getitem__ {doc}
Return a new Variable object whose contents are consistent with
        getting the provided key from the underlying data.

        NB. __getitem__ and __setitem__ implement xarray-style indexing,
        where if keys are unlabeled arrays, we index the array orthogonally
        with them. If keys are labeled array (such as Variables), they are
        broadcasted with our usual scheme and then the array is indexed with
        the broadcasted key, like numpy's fancy indexing.

        If you really want to do indexing like `x[x > 0]`, manipulate the numpy
        array `x.values` directly.
        

## Variable._finalize_indexing_result {doc}
Used by IndexVariable to return IndexVariable objects when possible.

## Variable._getitem_with_mask {doc}
Index this Variable with -1 remapped to fill_value.

## Variable._getitem_with_mask#param:self {post}
TODO(shoyer): expose this method in public API somewhere (isel?) and
use it for reindex.
TODO(shoyer): add a sanity check that all other integers are
non-negative
TODO(shoyer): add an optimization, remapping -1 to an adjacent value
that is actually indexed rather than mapping it to the last value
along each axis.

## Variable._getitem_with_mask#if:self.size/if:is_duck_dask_array(self._data)/assign:actual_indexer {lead}
dask's indexing is faster this way; also vindex does not
support negative indices yet:
https://github.com/dask/dask/pull/2967

## Variable._getitem_with_mask#if:self.size/assign:data~2 {lead}
we need to invert the mask in order to pass data first. This helps
pint to choose the correct unit
TODO: revert after https://github.com/hgrecco/pint/issues/1019 is fixed

## Variable._getitem_with_mask#if:self.size/else/assign:mask {lead}
array cannot be indexed along dimensions of size 0, so just
build the mask directly instead.

## Variable.__setitem__ {doc}
__setitem__ is overloaded to access the underlying numpy values with
        orthogonal indexing.

        See __getitem__ for more details.
        

## Variable.__setitem__#assign:value {lead}
broadcast to become assignable

## Variable.attrs~1 {doc}
Dictionary of local attributes on this variable.

## Variable.encoding~1 {doc}
Dictionary of encodings on this variable.

## Variable._copy#if:data is None/if:isinstance(ndata, indexing.MemoryCachedArray)/assign:ndata {lead}
don't share caching between copies

## Variable._copy#return {lead}
note: dims is already an immutable tuple

## Variable.__hash__ {lead}
mutable objects should not be hashable
https://github.com/python/mypy/issues/4266

## Variable.chunks {doc}

        Tuple of block lengths for this dataarray's data, in order of dimensions, or None if
        the underlying data is not a dask array.

        See Also
        --------
        Variable.chunk
        Variable.chunksizes
        xarray.unify_chunks
        

## Variable.chunksizes {doc}

        Mapping from dimension names to block lengths for this variable's data, or None if
        the underlying data is not a dask array.
        Cannot be modified directly, but can be modified by calling .chunk().

        Differs from variable.chunks because it returns a mapping of dimensions to chunk shapes
        instead of a tuple of chunk shapes.

        See Also
        --------
        Variable.chunk
        Variable.chunks
        xarray.unify_chunks
        

## Variable.chunk {doc}
Coerce this array's data into a dask array with the given chunks.

        If this variable is a non-dask array, it will be converted to dask
        array. If it's a dask array, it will be rechunked to the given chunk
        sizes.

        If neither chunks is not provided for one or more dimensions, chunk
        sizes along that dimension will not be updated; non-dask arrays will be
        converted into dask arrays with a single block.

        Parameters
        ----------
        chunks : int, tuple or dict, optional
            Chunk sizes along each dimension, e.g., ``5``, ``(5, 5)`` or
            ``{'x': 5, 'y': 5}``.
        name : str, optional
            Used to generate the name for this array in the internal dask
            graph. Does not need not be unique.
        lock : optional
            Passed on to :py:func:`dask.array.from_array`, if the array is not
            already as dask array.
        inline_array: optional
            Passed on to :py:func:`dask.array.from_array`, if the array is not
            already as dask array.
        **chunks_kwargs : {dim: chunks, ...}, optional
            The keyword arguments form of ``chunks``.
            One of chunks or chunks_kwargs must be provided.

        Returns
        -------
        chunked : xarray.Variable

        See Also
        --------
        Variable.chunks
        Variable.chunksizes
        xarray.unify_chunks
        dask.array.from_array
        

## Variable.chunk#if:isinstance(chunks, (float, str, int, tuple, list))/pass {trail}
dask.array.from_array can handle these directly

## Variable.chunk#if:is_duck_dask_array(data)/else/if:isinstance(data, indexing.ExplicitlyIndexed)/assign:data {lead}
Unambiguously handle array storage backends (like NetCDF4 and h5py)
that can't handle general array indexing. For example, in netCDF4 you
can do "outer" indexing along two dimensions independent, which works
differently from how NumPy handles it.
da.from_array works by using lazy indexing with a tuple of slices.
Using OuterIndexer is a pragmatic choice: dask does not yet handle
different indexing types in an explicit way:
https://github.com/dask/dask/issues/2883

## Variable.chunk#if:is_duck_dask_array(data)/else/if:isinstance(data, indexing.ExplicitlyIndexed)/assign:kwargs {lead}
All of our lazily loaded backend array classes should use NumPy
array operations.

## Variable.to_numpy {doc}
Coerces wrapped data to numpy and returns a numpy.ndarray

## Variable.to_numpy#assign:data~1 {lead}
TODO an entrypoint so array libraries can choose coercion method?

## Variable.to_numpy#if:hasattr(data, "chunks") {lead}
TODO first attempt to call .to_numpy() once some libraries implement it

## Variable.to_numpy#if:isinstance(data, array_type("pint")) {lead}
pint has to be imported dynamically as pint imports xarray

## Variable.as_numpy {doc}
Coerces wrapped data into a numpy array, returning a Variable.

## Variable._as_sparse {doc}

        use sparse-array as backend.
        

## Variable._as_sparse#if:fill_value is dtypes.NA {lead}
TODO: what to do if dask-backended?

## Variable._to_dense {doc}

        Change backend from sparse to np.array
        

## Variable.isel {doc}
Return a new array indexed along the specified dimension(s).

        Parameters
        ----------
        **indexers : {dim: indexer, ...}
            Keyword arguments with names matching dimensions and values given
            by integers, slice objects or arrays.
        missing_dims : {"raise", "warn", "ignore"}, default: "raise"
            What to do if dimensions that should be selected from are not present in the
            DataArray:
            - "raise": raise an exception
            - "warn": raise a warning, and ignore the missing dimensions
            - "ignore": ignore the missing dimensions

        Returns
        -------
        obj : Array object
            A new Array with the selected data and dimensions. In general,
            the new variable's data will be a view of this variable's data,
            unless numpy fancy indexing was triggered by using an array
            indexer, in which case the data will be a copy.
        

## Variable.squeeze {doc}
Return a new object with squeezed data.

        Parameters
        ----------
        dim : None or str or tuple of str, optional
            Selects a subset of the length one dimensions. If a dimension is
            selected with length greater than one, an error is raised. If
            None, all length one dimensions are squeezed.

        Returns
        -------
        squeezed : same type as caller
            This object, but with with all or a subset of the dimensions of
            length 1 removed.

        See Also
        --------
        numpy.squeeze
        

## Variable._shift_one_dim#if:is_duck_dask_array(data)/assign:data {lead}
chunked data should come out with the same chunks; this makes
it feasible to combine shifted and unshifted data
TODO: remove this once dask.array automatically aligns chunks

## Variable.shift {doc}

        Return a new Variable with shifted data.

        Parameters
        ----------
        shifts : mapping of the form {dim: offset}
            Integer offset to shift along each of the given dimensions.
            Positive offsets shift to the right; negative offsets shift to the
            left.
        fill_value : scalar, optional
            Value to use for newly missing values
        **shifts_kwargs
            The keyword arguments form of ``shifts``.
            One of shifts or shifts_kwargs must be provided.

        Returns
        -------
        shifted : Variable
            Variable with the same dimensions and attributes but shifted data.
        

## Variable.pad {doc}

        Return a new Variable with padded data.

        Parameters
        ----------
        pad_width : mapping of hashable to tuple of int
            Mapping with the form of {dim: (pad_before, pad_after)}
            describing the number of values padded along each dimension.
            {dim: pad} is a shortcut for pad_before = pad_after = pad
        mode : str, default: "constant"
            See numpy / Dask docs
        stat_length : int, tuple or mapping of hashable to tuple
            Used in 'maximum', 'mean', 'median', and 'minimum'.  Number of
            values at edge of each axis used to calculate the statistic value.
        constant_values : scalar, tuple or mapping of hashable to tuple
            Used in 'constant'.  The values to set the padded values for each
            axis.
        end_values : scalar, tuple or mapping of hashable to tuple
            Used in 'linear_ramp'.  The values used for the ending value of the
            linear_ramp and that will form the edge of the padded array.
        reflect_type : {"even", "odd"}, optional
            Used in "reflect", and "symmetric".  The "even" style is the
            default with an unaltered reflection around the edge value.  For
            the "odd" style, the extended part of the array is created by
            subtracting the reflected values from two times the edge value.
        **pad_width_kwargs
            One of pad_width or pad_width_kwargs must be provided.

        Returns
        -------
        padded : Variable
            Variable with the same dimensions and attributes but padded data.
        

## Variable.pad#if:mode == "constant" and ( constant_values is None or constant_values is dtypes.NA ) {lead}
change default behaviour of pad with mode constant

## Variable.pad#if:isinstance(stat_length, dict) {lead}
create pad_options_kwargs, numpy requires only relevant kwargs to be nonempty

## Variable.pad#if:stat_length is None and mode in ["maximum", "mean", "median", "minimum"] {lead}
workaround for bug in Dask's default value of stat_length https://github.com/dask/dask/issues/5303

## Variable.pad#for:k, v in pad_width.items() {lead}
change integer values to a tuple of two of those values and change pad_width to index

## Variable.pad#assign:pad_option_kwargs {lead}
create pad_options_kwargs, numpy/dask requires only relevant kwargs to be nonempty

## Variable._roll_one_dim#if:is_duck_dask_array(data)/assign:data {lead}
chunked data should come out with the same chunks; this makes
it feasible to combine shifted and unshifted data
TODO: remove this once dask.array automatically aligns chunks

## Variable.roll {doc}

        Return a new Variable with rolld data.

        Parameters
        ----------
        shifts : mapping of hashable to int
            Integer offset to roll along each of the given dimensions.
            Positive offsets roll to the right; negative offsets roll to the
            left.
        **shifts_kwargs
            The keyword arguments form of ``shifts``.
            One of shifts or shifts_kwargs must be provided.

        Returns
        -------
        shifted : Variable
            Variable with the same dimensions and attributes but rolled data.
        

## Variable.transpose {doc}
Return a new Variable object with transposed dimensions.

        Parameters
        ----------
        *dims : Hashable, optional
            By default, reverse the dimensions. Otherwise, reorder the
            dimensions to this order.
        missing_dims : {"raise", "warn", "ignore"}, default: "raise"
            What to do if dimensions that should be selected from are not present in the
            Variable:
            - "raise": raise an exception
            - "warn": raise a warning, and ignore the missing dimensions
            - "ignore": ignore the missing dimensions

        Returns
        -------
        transposed : Variable
            The returned object has transposed data and dimensions with the
            same attributes as the original.

        Notes
        -----
        This operation returns a view of this variable's data. It is
        lazy for dask-backed Variables but not for numpy-backed Variables.

        See Also
        --------
        numpy.transpose
        

## Variable.transpose#if:len(dims) < 2 or dims == self.dims/return {lead}
no need to transpose if only one dimension
or dims are in same order

## Variable.set_dims {doc}
Return a new variable with given set of dimensions.
        This method might be used to attach new dimension(s) to variable.

        When possible, this operation does not copy this variable's data.

        Parameters
        ----------
        dims : str or sequence of str or dict
            Dimensions to include on the new variable. If a dict, values are
            used to provide the sizes of new dimensions; otherwise, new
            dimensions are inserted with length 1.

        Returns
        -------
        Variable
        

## Variable.set_dims#if:self.dims == expanded_dims/assign:expanded_data {lead}
don't use broadcast_to unless necessary so the result remains
writeable if possible

## Variable._stack_once#if:len(dims) == 0/return {lead}
don't stack

## Variable.stack {doc}

        Stack any number of existing dimensions into a single new dimension.

        New dimensions will be added at the end, and the order of the data
        along each new dimension will be in contiguous (C) order.

        Parameters
        ----------
        dimensions : mapping of hashable to tuple of hashable
            Mapping of form new_name=(dim1, dim2, ...) describing the
            names of new dimensions, and the existing dimensions that
            they replace.
        **dimensions_kwargs
            The keyword arguments form of ``dimensions``.
            One of dimensions or dimensions_kwargs must be provided.

        Returns
        -------
        stacked : Variable
            Variable with the same attributes but stacked data.

        See Also
        --------
        Variable.unstack
        

## Variable._unstack_once_full {doc}

        Unstacks the variable without needing an index.

        Unlike `_unstack_once`, this function requires the existing dimension to
        contain the full product of the new dimensions.
        

## Variable._unstack_once {doc}

        Unstacks this variable given an index to unstack and the name of the
        dimension to which the index refers.
        

## Variable._unstack_once#assign:other_dims {lead}
Potentially we could replace `len(other_dims)` with just `-1`

## Variable._unstack_once#if:sparse/import:sparse {lead}
unstacking a dense multitindexed array to a sparse array

## Variable._unstack_once#if:sparse/else/assign:data[(..., *indexer)] {lead}
Indexer is a list of lists of locations. Each list is the locations
on the new dimension. This is robust to the data being sparse; in that
case the destinations will be NaN / zero.

## Variable.unstack {doc}

        Unstack an existing dimension into multiple new dimensions.

        New dimensions will be added at the end, and the order of the data
        along each new dimension will be in contiguous (C) order.

        Note that unlike ``DataArray.unstack`` and ``Dataset.unstack``, this
        method requires the existing dimension to contain the full product of
        the new dimensions.

        Parameters
        ----------
        dimensions : mapping of hashable to mapping of hashable to int
            Mapping of the form old_dim={dim1: size1, ...} describing the
            names of existing dimensions, and the new dimensions and sizes
            that they map to.
        **dimensions_kwargs
            The keyword arguments form of ``dimensions``.
            One of dimensions or dimensions_kwargs must be provided.

        Returns
        -------
        unstacked : Variable
            Variable with the same attributes but unstacked data.

        See Also
        --------
        Variable.stack
        DataArray.unstack
        Dataset.unstack
        

## Variable.clip {doc}

        Return an array whose values are limited to ``[min, max]``.
        At least one of max or min must be given.

        Refer to `numpy.clip` for full documentation.

        See Also
        --------
        numpy.clip : equivalent function
        

## Variable.reduce {doc}
Reduce this array by applying `func` along some dimension(s).

        Parameters
        ----------
        func : callable
            Function which can be called in the form
            `func(x, axis=axis, **kwargs)` to return the result of reducing an
            np.ndarray over an integer valued axis.
        dim : "...", str, Iterable of Hashable or None, optional
            Dimension(s) over which to apply `func`. By default `func` is
            applied over all dimensions.
        axis : int or Sequence of int, optional
            Axis(es) over which to apply `func`. Only one of the 'dim'
            and 'axis' arguments can be supplied. If neither are supplied, then
            the reduction is calculated over the flattened array (by calling
            `func(x)` without an axis argument).
        keep_attrs : bool, optional
            If True, the variable's attributes (`attrs`) will be copied from
            the original object to the new one.  If False (default), the new
            object will be returned without attributes.
        keepdims : bool, default: False
            If True, the dimensions which are reduced are left in the result
            as dimensions of size one
        **kwargs : dict
            Additional keyword arguments passed on to `func`.

        Returns
        -------
        reduced : Array
            Array with summarized data and the indicated dimension(s)
            removed.
        

## Variable.reduce#with:warnings.catch_warnings()/if:axis is not None/if:isinstance(axis, tuple) and len(axis) == 1/assign:axis {lead}
unpack axis for the benefit of functions
like np.argmin which can't handle tuple arguments

## Variable.reduce#if:getattr(data, "shape", ()) == self.shape/else/if:keepdims/assign:slices {lead}
Insert np.newaxis for removed dims

## Variable.reduce#if:getattr(data, "shape", ()) == self.shape/else/if:keepdims/if:getattr(data, "shape", None) is None/assign:data {lead}
Reduce has produced a scalar value, not an array-like

## Variable.concat {doc}
Concatenate variables along a new or existing dimension.

        Parameters
        ----------
        variables : iterable of Variable
            Arrays to stack together. Each variable is expected to have
            matching dimensions and shape except for along the stacked
            dimension.
        dim : str or DataArray, optional
            Name of the dimension to stack along. This can either be a new
            dimension name, in which case it is added along axis=0, or an
            existing dimension name, in which case the location of the
            dimension is unchanged. Where to insert the new dimension is
            determined by the first variable.
        positions : None or list of array-like, optional
            List of integer arrays which specifies the integer positions to
            which to assign each dataset along the concatenated dimension.
            If not supplied, objects are concatenated in the provided order.
        shortcut : bool, optional
            This option is used internally to speed-up groupby operations.
            If `shortcut` is True, some checks of internal consistency between
            arrays to concatenate are skipped.
        combine_attrs : {"drop", "identical", "no_conflicts", "drop_conflicts", \
                         "override"}, default: "override"
            String indicating how to combine attrs of the objects being merged:

            - "drop": empty attrs on returned Dataset.
            - "identical": all attrs must be the same on every object.
            - "no_conflicts": attrs from all objects are combined, any that have
              the same name must also have the same value.
            - "drop_conflicts": attrs from all objects are combined, any that have
              the same name but different values are dropped.
            - "override": skip comparing and copy attrs from the first dataset to
              the result.

        Returns
        -------
        stacked : Variable
            Concatenated Variable formed by stacking all the supplied variables
            along the given dimension.
        

## Variable.concat#assign:variables {lead}
can't do this lazily: we need to loop through variables at least
twice

## Variable.concat#if:dim in first_var.dims/if:positions is not None/assign:indices {lead}
TODO: deprecate this option -- we don't need it for groupby
any more.

## Variable.equals {doc}
True if two Variables have the same dimensions and values;
        otherwise False.

        Variables can still be equal (like pandas objects) if they have NaN
        values in the same locations.

        This method is necessary because `v1 == v2` for Variables
        does element-wise comparisons (like numpy.ndarrays).
        

## Variable.broadcast_equals {doc}
True if two Variables have the values after being broadcast against
        each other; otherwise False.

        Variables can still be equal (like pandas objects) if they have NaN
        values in the same locations.
        

## Variable.identical {doc}
Like equals, but also checks attributes.

## Variable.no_conflicts {doc}
True if the intersection of two Variable's non-null data is
        equal; otherwise false.

        Variables can thus still be equal if there are locations where either,
        or both, contain NaN values.
        

## Variable.quantile {doc}
Compute the qth quantile of the data along the specified dimension.

        Returns the qth quantiles(s) of the array elements.

        Parameters
        ----------
        q : float or sequence of float
            Quantile to compute, which must be between 0 and 1
            inclusive.
        dim : str or sequence of str, optional
            Dimension(s) over which to apply quantile.
        method : str, default: "linear"
            This optional parameter specifies the interpolation method to use when the
            desired quantile lies between two data points. The options sorted by their R
            type as summarized in the H&F paper [1]_ are:

                1. "inverted_cdf" (*)
                2. "averaged_inverted_cdf" (*)
                3. "closest_observation" (*)
                4. "interpolated_inverted_cdf" (*)
                5. "hazen" (*)
                6. "weibull" (*)
                7. "linear"  (default)
                8. "median_unbiased" (*)
                9. "normal_unbiased" (*)

            The first three methods are discontiuous.  The following discontinuous
            variations of the default "linear" (7.) option are also available:

                * "lower"
                * "higher"
                * "midpoint"
                * "nearest"

            See :py:func:`numpy.quantile` or [1]_ for details. The "method" argument
            was previously called "interpolation", renamed in accordance with numpy
            version 1.22.0.

            (*) These methods require numpy version 1.22 or newer.

        keep_attrs : bool, optional
            If True, the variable's attributes (`attrs`) will be copied from
            the original object to the new one.  If False (default), the new
            object will be returned without attributes.
        skipna : bool, optional
            If True, skip missing values (as marked by NaN). By default, only
            skips missing values for float dtypes; other dtypes either do not
            have a sentinel missing value (int) or skipna=True has not been
            implemented (object, datetime64 or timedelta64).

        Returns
        -------
        quantiles : Variable
            If `q` is a single quantile, then the result
            is a scalar. If multiple percentiles are given, first axis of
            the result corresponds to the quantile and a quantile dimension
            is added to the return array. The other dimensions are the
            dimensions that remain after the reduction of the array.

        See Also
        --------
        numpy.nanquantile, pandas.Series.quantile, Dataset.quantile
        DataArray.quantile

        References
        ----------
        .. [1] R. J. Hyndman and Y. Fan,
           "Sample quantiles in statistical packages,"
           The American Statistician, 50(4), pp. 361-365, 1996
        

## Variable.quantile._wrapper#return {lead}
move quantile axis to end. required for apply_ufunc

## Variable.quantile#assign:result~2 {lead}
for backward compatibility

## Variable.rank {doc}
Ranks the data.

        Equal values are assigned a rank that is the average of the ranks that
        would have been otherwise assigned to all of the values within that
        set.  Ranks begin at 1, not 0. If `pct`, computes percentage ranks.

        NaNs in the input array are returned as NaNs.

        The `bottleneck` library is required.

        Parameters
        ----------
        dim : str
            Dimension over which to compute rank.
        pct : bool, optional
            If True, compute percentage ranks, otherwise compute integer ranks.

        Returns
        -------
        ranked : Variable

        See Also
        --------
        Dataset.rank, DataArray.rank
        

## Variable.rolling_window#if:fill_value is dtypes.NA {trail}
np.nan is passed

## Variable.rolling_window#assign:nroll {lead}
dim is now a list

## Variable.rolling_window#for:d, win, cent in zip(dim, window, center)/if:cent/assign:start {trail}
10 -> 5,  9 -> 4

## Variable.coarsen {doc}

        Apply reduction function.
        

## Variable.coarsen_reshape {doc}

        Construct a reshaped-array for coarsen
        

## Variable.coarsen_reshape#assign:boundary {lead}
remove unrelated dimensions

## Variable.coarsen_reshape#for:d, window in windows.items()~2/assign:size {lead}
trim or pad the object

## Variable.coarsen_reshape#for:d, window in windows.items()~2/if:boundary[d] == "exact"/elif:boundary[d] == "pad" {trail}
pad

## Variable.real {doc}

        The real part of the variable.

        See Also
        --------
        numpy.ndarray.real
        

## Variable.imag {doc}

        The imaginary part of the variable.

        See Also
        --------
        numpy.ndarray.imag
        

## Variable._to_numeric {doc}
A (private) method to convert datetime array to numeric dtype
        See duck_array_ops.datetime_to_numeric
        

## Variable._unravel_argminmax {doc}
Apply argmin or argmax over one or more dimensions, returning the result as a
        dict of DataArray that can be passed directly to isel.
        

## Variable._unravel_argminmax#if:dim is .../assign:dim {lead}
In future, should do this also when (dim is None and axis is None)

## Variable._unravel_argminmax#if:dim is None or axis is not None or not isinstance(dim, Sequence) or isinstance(dim, str)/return {lead}
Return int index if single dimension is passed, and is not part of a
sequence

## Variable._unravel_argminmax#assign:newdimname {lead}
Get a name for the new dimension that does not conflict with any existing
dimension

## Variable.argmin {doc}
Index or indices of the minimum of the Variable over one or more dimensions.
        If a sequence is passed to 'dim', then result returned as dict of Variables,
        which can be passed directly to isel(). If a single str is passed to 'dim' then
        returns a Variable with dtype int.

        If there are multiple minima, the indices of the first one found will be
        returned.

        Parameters
        ----------
        dim : "...", str, Iterable of Hashable or None, optional
            The dimensions over which to find the minimum. By default, finds minimum over
            all dimensions - for now returning an int for backward compatibility, but
            this is deprecated, in future will return a dict with indices for all
            dimensions; to return a dict with all dimensions now, pass '...'.
        axis : int, optional
            Axis over which to apply `argmin`. Only one of the 'dim' and 'axis' arguments
            can be supplied.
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
        result : Variable or dict of Variable

        See Also
        --------
        DataArray.argmin, DataArray.idxmin
        

## Variable.argmax {doc}
Index or indices of the maximum of the Variable over one or more dimensions.
        If a sequence is passed to 'dim', then result returned as dict of Variables,
        which can be passed directly to isel(). If a single str is passed to 'dim' then
        returns a Variable with dtype int.

        If there are multiple maxima, the indices of the first one found will be
        returned.

        Parameters
        ----------
        dim : "...", str, Iterable of Hashable or None, optional
            The dimensions over which to find the maximum. By default, finds maximum over
            all dimensions - for now returning an int for backward compatibility, but
            this is deprecated, in future will return a dict with indices for all
            dimensions; to return a dict with all dimensions now, pass '...'.
        axis : int, optional
            Axis over which to apply `argmin`. Only one of the 'dim' and 'axis' arguments
            can be supplied.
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
        result : Variable or dict of Variable

        See Also
        --------
        DataArray.argmax, DataArray.idxmax
        

## IndexVariable {doc}
Wrapper for accommodating a pandas.Index in an xarray.Variable.

    IndexVariable preserve loaded values in the form of a pandas.Index instead
    of a NumPy array. Hence, their values are immutable and must always be one-
    dimensional.

    They also have a name property, which is the name of their sole dimension
    unless another name is given.
    

## IndexVariable.__init__#if:not isinstance(self._data, PandasIndexingAdapter) {lead}
Unlike in Variable, always eagerly load values into memory

## IndexVariable.__dask_tokenize__#return {lead}
Don't waste time converting pd.Index to np.ndarray

## IndexVariable.load#return {lead}
data is already loaded into memory for IndexVariable

## IndexVariable.data#decorator:Variable.data.setter {lead}
https://github.com/python/mypy/issues/1465

## IndexVariable.chunk#return {lead}
Dummy - do not chunk. This method is invoked e.g. by Dataset.chunk()

## IndexVariable._as_sparse#return {lead}
Dummy

## IndexVariable._to_dense#return {lead}
Dummy

## IndexVariable._finalize_indexing_result#if:getattr(data, "ndim", 0) != 1/return {lead}
returns Variable rather than IndexVariable if multi-dimensional

## IndexVariable.concat {doc}
Specialized version of Variable.concat for IndexVariable objects.

        This exists because we want to avoid converting Index objects to NumPy
        arrays, if possible.
        

## IndexVariable.concat#assign:data {lead}
keep as str if possible as pandas.Index uses object (converts to numpy array)

## IndexVariable.copy {doc}
Returns a copy of this object.

        `deep` is ignored since data is stored in the form of
        pandas.Index, which is already immutable. Dimensions, attributes
        and encodings are always copied.

        Use `data` to create a new object with the same structure as
        original but entirely new data.

        Parameters
        ----------
        deep : bool, default: True
            Deep is ignored when data is given. Whether the data array is
            loaded into memory and copied onto the new object. Default is True.
        data : array_like, optional
            Data to use in the new object. Must have same shape as original.

        Returns
        -------
        object : Variable
            New object with dimensions, attributes, encodings, and optionally
            data copied from original.
        

## IndexVariable.equals#if:equiv is not None {lead}
if equiv is specified, super up

## IndexVariable.equals#assign:other {lead}
otherwise use the native index equals, rather than looking at _data

## IndexVariable.to_index_variable {doc}
Return this variable as an xarray.IndexVariable

## IndexVariable._to_index#assert:self.ndim == 1 {lead}
n.b. creating a new pandas.Index from an old pandas.Index is
basically free as pandas.Index objects are immutable.
n.b.2. this method returns the multi-index instance for
a pandas multi-index level variable.

## IndexVariable._to_index#if:isinstance(index, pd.MultiIndex)/assign:valid_level_names {lead}
set default names for multi-index unnamed levels so that
we can safely rename dimension / coordinate later

## IndexVariable.to_index {doc}
Convert this variable to a pandas.Index

## IndexVariable.to_index#if:level is not None/return {lead}
return multi-index level converted to a single index

## IndexVariable.level_names {doc}
Return MultiIndex level names or None if this IndexVariable has no
        MultiIndex.
        

## IndexVariable.get_level_variable {doc}
Return a new IndexVariable from a given MultiIndex level.

## Coordinate {lead}
for backwards compatibility

## _unified_dims#assign:all_dims {lead}
validate dimensions

## _broadcast_compat_variables {doc}
Create broadcast compatible variables, with the same dimensions.

    Unlike the result of broadcast_variables(), some variables may have
    dimensions of size 1 instead of the size of the broadcast dimension.
    

## broadcast_variables {doc}
Given any number of variables, return variables with matching dimensions
    and broadcast data.

    The data on the returned variables will be a view of the data on the
    corresponding original arrays, but dimensions will be reordered and
    inserted so that both broadcast arrays have the same dimensions. The new
    dimensions are sorted in order of appearance in the first variable's
    dimensions followed by the second variable's dimensions.
    

## _broadcast_compat_data#if:all(hasattr(other, attr) for attr in ["dims", "data", "shape", "encoding"])/assign:new_self, new_other {lead}
`other` satisfies the necessary Variable API for broadcast_variables

## _broadcast_compat_data#if:all(hasattr(other, attr) for attr in ["dims", "data", "shape", "encoding"])/else/assign:self_data {lead}
rely on numpy broadcasting rules

## concat {doc}
Concatenate variables along a new or existing dimension.

    Parameters
    ----------
    variables : iterable of Variable
        Arrays to stack together. Each variable is expected to have
        matching dimensions and shape except for along the stacked
        dimension.
    dim : str or DataArray, optional
        Name of the dimension to stack along. This can either be a new
        dimension name, in which case it is added along axis=0, or an
        existing dimension name, in which case the location of the
        dimension is unchanged. Where to insert the new dimension is
        determined by the first variable.
    positions : None or list of array-like, optional
        List of integer arrays which specifies the integer positions to which
        to assign each dataset along the concatenated dimension. If not
        supplied, objects are concatenated in the provided order.
    shortcut : bool, optional
        This option is used internally to speed-up groupby operations.
        If `shortcut` is True, some checks of internal consistency between
        arrays to concatenate are skipped.
    combine_attrs : {"drop", "identical", "no_conflicts", "drop_conflicts", \
                     "override"}, default: "override"
        String indicating how to combine attrs of the objects being merged:

        - "drop": empty attrs on returned Dataset.
        - "identical": all attrs must be the same on every object.
        - "no_conflicts": attrs from all objects are combined, any that have
          the same name must also have the same value.
        - "drop_conflicts": attrs from all objects are combined, any that have
          the same name but different values are dropped.
        - "override": skip comparing and copy attrs from the first dataset to
          the result.

    Returns
    -------
    stacked : Variable
        Concatenated Variable formed by stacking all the supplied variables
        along the given dimension.
    

## calculate_dimensions {doc}
Calculate the dimensions corresponding to a set of variables.

    Returns dictionary mapping from dimension names to sizes. Raises ValueError
    if any of the dimension sizes conflict.
    
