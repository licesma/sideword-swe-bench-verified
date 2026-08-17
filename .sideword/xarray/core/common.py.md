---
style: numpy
---

## ALL_DIMS {lead}
Used as a sentinel value to indicate a all dimensions

## AbstractArray {doc}
Shared base class for DataArray and Variable.

## AbstractArray.__format__#if:format_spec != ""/if:self.shape == ()/return {lead}
Scalar values might be ok use format_spec with instead of repr:

## AbstractArray.__format__#if:format_spec != ""/if:self.shape == ()/else/raise:NotImplementedError {lead}
TODO: If it's an array the formatting.array_repr(self) should
take format_spec as an input. If we'd only use self.data we
lose all the information about coords for example which is
important information:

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

        See Also
        --------
        Dataset.sizes
        

## AttrAccessMixin {doc}
Mixin class that allows getting keys with attribute access

## AttrAccessMixin.__init_subclass__ {doc}
Verify that all subclasses explicitly define ``__slots__``. If they don't,
        raise error in the core xarray module and a FutureWarning in third-party
        extensions.
        

## AttrAccessMixin._attr_sources {doc}
Places to look-up items for attribute-style access

## AttrAccessMixin._item_sources {doc}
Places to look-up items for key-autocompletion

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
        drop : bool, default: False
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
        

## DataWithCoords.clip {doc}

        Return an array whose values are limited to ``[min, max]``.
        At least one of max or min must be given.

        Parameters
        ----------
        min : None or Hashable, optional
            Minimum value. If None, no lower clipping is performed.
        max : None or Hashable, optional
            Maximum value. If None, no upper clipping is performed.
        keep_attrs : bool or None, optional
            If True, the attributes (`attrs`) will be copied from
            the original object to the new one. If False, the new
            object will be returned without attributes.

        Returns
        -------
        clipped : same type as caller
            This object, but with with values < min are replaced with min,
            and those > max with max.

        See Also
        --------
        numpy.clip : equivalent function
        

## DataWithCoords.clip#if:keep_attrs is None/assign:keep_attrs {lead}
When this was a unary func, the default was True, so retaining the
default.

## DataWithCoords.get_index {doc}
Get an index for a dimension, with fall-back to a default RangeIndex

## DataWithCoords.assign_attrs {doc}
Assign new attrs to this object.

        Returns a new object equivalent to ``self.attrs.update(*args, **kwargs)``.

        Parameters
        ----------
        *args
            positional arguments passed into ``attrs.update``.
        **kwargs
            keyword arguments passed into ``attrs.update``.

        Returns
        -------
        assigned : same type as caller
            A new object with the new attrs in addition to the existing data.

        See Also
        --------
        Dataset.assign
        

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
        

## DataWithCoords._resample#import:..coding.cftimeindex {lead}
TODO support non-string indexer after removing the old API.

## DataWithCoords._resample#if:(skipna is not None and not isinstance(skipna, bool)) or ("how" in indexer_kwargs and "how" not in self.dims) or ("dim" in indexer_kwargs and "dim" not in self.dims) {lead}
note: the second argument (now 'skipna') use to be 'dim'

## DataWithCoords._resample#with:warnings.catch_warnings() {lead}
TODO: remove once pandas=1.1 is the minimum required version

## DataWithCoords.set_close {doc}
Register the function that releases any resources linked to this object.

        This method controls how xarray cleans up resources associated
        with this object when the ``.close()`` method is called. It is mostly
        intended for backend developers and it is rarely needed by regular
        end-users.

        Parameters
        ----------
        close : callable
            The function that when called like ``close()`` releases
            any resources linked to this object.
        

## DataWithCoords.close {doc}
Release any resources linked to this object.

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
    
