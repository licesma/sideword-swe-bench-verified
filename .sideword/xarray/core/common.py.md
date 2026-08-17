---
style: numpy
---

## ALL_DIMS {lead}
Used as a sentinel value to indicate a all dimensions

## AbstractArray {doc}
Shared base class for DataArray and Variable.
    

## AbstractArray.get_axis_num {doc}
Return axis number(s) corresponding to dimension(s) in this array.

        Parameters
        ----------
        dim : str or iterable of str
            Dimension name(s) for which to lookup axes.

        Returns
        -------
        int or tuple of int
            Axis number or numbers corresponding to the given dimensions.
        

## AbstractArray.sizes {doc}
Ordered mapping from dimension names to lengths.

        Immutable.

        See also
        --------
        Dataset.sizes
        

## AttrAccessMixin {doc}
Mixin class that allows getting keys with attribute access
    

## AttrAccessMixin.__init_subclass__ {doc}
Verify that all subclasses explicitly define ``__slots__``. If they don't,
        raise error in the core xarray module and a FutureWarning in third-party
        extensions.
        

## AttrAccessMixin._attr_sources {doc}
List of places to look-up items for attribute-style access
        

## AttrAccessMixin._item_sources {doc}
List of places to look-up items for key-autocompletion
        

## AttrAccessMixin.__getattr__#if:name not in {"__dict__", "__setstate__"}/for:source in self._attr_sources {lead}
this avoids an infinite loop when pickle looks for the
__setstate__ attribute before the xarray object is initialized

## AttrAccessMixin._setattr_dict {lead}
This complicated two-method design boosts overall performance of simple operations
- particularly DataArray methods that perform a _to_temp_dataset() round-trip - by
a whopping 8% compared to a single method that checks hasattr(self, "__dict__") at
runtime before every single assignment. All of this is just temporary until the
FutureWarning can be changed into a hard crash.

## AttrAccessMixin._setattr_dict {doc}
Deprecated third party subclass (see ``__init_subclass__`` above)
        

## AttrAccessMixin._setattr_dict#if:name in self.__dict__/call:warnings.warn {lead}
Custom, non-slotted attr, or improperly assigned variable?

## AttrAccessMixin.__setattr__ {doc}
Objects with ``__slots__`` raise AttributeError if you try setting an
        undeclared attribute. This is desirable, but the error message could use some
        improvement.
        

## AttrAccessMixin.__setattr__#try/except:AttributeError/if:str(e) != "{!r} object has no attribute {!r}".format( type(self).__name__, name ) {lead}
Don't accidentally shadow custom AttributeErrors, e.g.
DataArray.dims.setter

## AttrAccessMixin.__dir__ {doc}
Provide method name lookup and completion. Only provide 'public'
        methods.
        

## AttrAccessMixin._ipython_key_completions_ {doc}
Provide method for the key-autocompletions in IPython.
        See http://ipython.readthedocs.io/en/stable/config/integrating.html#tab-completion
        For the details.
        

## get_squeeze_dims {doc}
Get a list of dimensions to squeeze out.
    

## DataWithCoords {doc}
Shared base class for Dataset and DataArray.

## DataWithCoords.squeeze {doc}
Return a new object with squeezed data.

        Parameters
        ----------
        dim : None or Hashable or iterable of Hashable, optional
            Selects a subset of the length one dimensions. If a dimension is
            selected with length greater than one, an error is raised. If
            None, all length one dimensions are squeezed.
        drop : bool, optional
            If ``drop=True``, drop squeezed coordinates instead of making them
            scalar.
        axis : None or int or iterable of int, optional
            Like dim, but positional.

        Returns
        -------
        squeezed : same type as caller
            This object, but with with all or a subset of the dimensions of
            length 1 removed.

        See Also
        --------
        numpy.squeeze
        

## DataWithCoords.get_index {doc}
Get an index for a dimension, with fall-back to a default RangeIndex
        

## DataWithCoords.get_index#try/except:KeyError/return {lead}
need to ensure dtype=int64 in case range is empty on Python 2

## DataWithCoords.assign_attrs {doc}
Assign new attrs to this object.

        Returns a new object equivalent to ``self.attrs.update(*args, **kwargs)``.

        Parameters
        ----------
        args
            positional arguments passed into ``attrs.update``.
        kwargs
            keyword arguments passed into ``attrs.update``.

        Returns
        -------
        assigned : same type as caller
            A new object with the new attrs in addition to the existing data.

        See also
        --------
        Dataset.assign
        

## DataWithCoords.groupby#if:not isinstance(squeeze, bool) {lead}
While we don't generally check the type of every arg, passing
multiple dimensions as multiple arguments is common enough, and the
consequences hidden enough (strings evaluate as true) to warrant
checking here.
A future version could make squeeze kwarg only, but would face
backward-compat issues.

## DataWithCoords.groupby_bins {doc}
Returns a GroupBy object for performing grouped operations.

        Rather than using all unique values of `group`, the values are discretized
        first by applying `pandas.cut` [1]_ to `group`.

        Parameters
        ----------
        group : str, DataArray or IndexVariable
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
        precision : int
            The precision at which to store and display the bins labels.
        include_lowest : bool
            Whether the first interval should be left-inclusive or not.
        squeeze : bool, default: True
            If "group" is a dimension of any arrays in this dataset, `squeeze`
            controls whether the subarrays have a dimension of length 1 along
            that dimension or if the dimension is squeezed out.
        restore_coord_dims : bool, optional
            If True, also restore the dimension order of multi-dimensional
            coordinates.

        Returns
        -------
        grouped
            A `GroupBy` object patterned after `pandas.GroupBy` that can be
            iterated over in the form of `(unique_value, grouped_array)` pairs.
            The name of the group has the added suffix `_bins` in order to
            distinguish it from the original variable.

        References
        ----------
        .. [1] http://pandas.pydata.org/pandas-docs/stable/generated/pandas.cut.html
        

## DataWithCoords.weighted {doc}

        Weighted operations.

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
        

## DataWithCoords.rolling_exp {doc}

        Exponentially-weighted moving window.
        Similar to EWM in pandas

        Requires the optional Numbagg dependency.

        Parameters
        ----------
        window : mapping of hashable to int, optional
            A mapping from the name of the dimension to create the rolling
            exponential window along (e.g. `time`) to the size of the moving window.
        window_type : {"span", "com", "halflife", "alpha"}, default: "span"
            The format of the previously supplied window. Each is a simple
            numerical transformation of the others. Described in detail:
            https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.ewm.html
        **window_kwargs : optional
            The keyword arguments form of ``window``.
            One of window or window_kwargs must be provided.

        See Also
        --------
        core.rolling_exp.RollingExp
        

## DataWithCoords.resample#import:..coding.cftimeindex {lead}
TODO support non-string indexer after removing the old API.

## DataWithCoords.resample#if:(skipna is not None and not isinstance(skipna, bool)) or ("how" in indexer_kwargs and "how" not in self.dims) or ("dim" in indexer_kwargs and "dim" not in self.dims) {lead}
note: the second argument (now 'skipna') use to be 'dim'

## DataWithCoords.where#if:drop/assign:self, cond {lead}
align so we can use integer indexing

## DataWithCoords.where#if:drop/if:isinstance(cond, Dataset) {lead}
get cond with the minimal size needed for the Dataset

## DataWithCoords.where#if:drop/assign:nonzeros {lead}
clip the data corresponding to coordinate dims that are not used

## DataWithCoords.close {doc}
Close any files linked to this object
        

## DataWithCoords.isin#if:isinstance(test_elements, Dataset)/elif:isinstance(test_elements, (Variable, DataArray))/assign:test_elements {lead}
need to explicitly pull out data to support dask arrays as the
second argument

## DataWithCoords.astype {doc}

        Copy of the xarray object, with data cast to a specified type.
        Leaves coordinate dtype unchanged.

        Parameters
        ----------
        dtype : str or dtype
            Typecode or data-type to which the array is cast.
        casting : {'no', 'equiv', 'safe', 'same_kind', 'unsafe'}, optional
            Controls what kind of data casting may occur. Defaults to 'unsafe'
            for backwards compatibility.

            * 'no' means the data types should not be cast at all.
            * 'equiv' means only byte-order changes are allowed.
            * 'safe' means only casts which can preserve values are allowed.
            * 'same_kind' means only safe casts or casts within a kind,
                like float64 to float32, are allowed.
            * 'unsafe' means any data conversions may be done.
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

        See also
        --------
        np.ndarray.astype
        dask.array.Array.astype
        

## DataWithCoords.__getitem__#raise:NotImplementedError {lead}
implementations of this class should implement this method

## _full_like_variable {doc}
Inner function of full_like, where other must be a variable
    

## is_np_datetime_like {doc}
Check if a dtype is a subclass of the numpy datetime types
    

## is_np_timedelta_like {doc}
Check whether dtype is of the timedelta64 dtype.
    

## _contains_cftime_datetimes {doc}
Check if an array contains cftime.datetime objects
    

## contains_cftime_datetimes {doc}
Check if an xarray.Variable contains cftime.datetime objects
    

## _contains_datetime_like_objects {doc}
Check if a variable contains datetime like objects (either
    np.datetime64, np.timedelta64, or cftime.datetime)
    
