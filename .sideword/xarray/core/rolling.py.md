---
style: numpy
---

## bottleneck {lead}
use numpy methods instead

## Rolling {doc}
A object that implements the moving window pattern.

    See Also
    --------
    xarray.Dataset.groupby
    xarray.DataArray.groupby
    xarray.Dataset.rolling
    xarray.DataArray.rolling
    

## Rolling.__init__ {doc}

        Moving window object.

        Parameters
        ----------
        obj : Dataset or DataArray
            Object to window.
        windows : mapping of hashable to int
            A mapping from the name of the dimension to create the rolling
            window along (e.g. `time`) to the size of the moving window.
        min_periods : int or None, default: None
            Minimum number of observations in window required to have a value
            (otherwise result is NA). The default, None, is equivalent to
            setting min_periods equal to the size of the window.
        center : bool or dict-like Hashable to bool, default: False
            Set the labels at the center of the window. If dict-like, set this
            property per rolling dimension.

        Returns
        -------
        rolling : type of input argument
        

## Rolling.__init__#if:min_periods is not None and min_periods <= 0 {lead}
attributes

## Rolling.__repr__ {doc}
provide a nice str repr of our rolling object

## Rolling._reduce_method {doc}
Constructs reduction methods built on a numpy reduction function (e.g. sum),
        a bottleneck reduction function (e.g. move_sum), or a Rolling reduction (_mean).

## Rolling._mapping_to_list#if:allow_allsame {trail}
for single argument

## DataArrayRolling.__init__ {doc}

        Moving window object for DataArray.
        You should use DataArray.rolling() method to construct this object
        instead of the class constructor.

        Parameters
        ----------
        obj : DataArray
            Object to window.
        windows : mapping of hashable to int
            A mapping from the name of the dimension to create the rolling
            exponential window along (e.g. `time`) to the size of the moving window.
        min_periods : int, default: None
            Minimum number of observations in window required to have a value
            (otherwise result is NA). The default, None, is equivalent to
            setting min_periods equal to the size of the window.
        center : bool, default: False
            Set the labels at the center of the window.

        Returns
        -------
        rolling : type of input argument

        See Also
        --------
        xarray.DataArray.rolling
        xarray.DataArray.groupby
        xarray.Dataset.rolling
        xarray.Dataset.groupby
        

## DataArrayRolling.window_labels {lead}
TODO legacy attribute

## DataArrayRolling.reduce#assign:fillna {lead}
save memory with reductions GH4325

## DataArrayRolling.reduce#assign:counts {lead}
Find valid windows based on count.

## DataArrayRolling._counts {doc}
Number of non-nan entries in each rolling window.

## DataArrayRolling._counts#assign:counts {lead}
We use False as the fill_value instead of np.nan, since boolean
array is faster to be reduced than object array.
The use of skipna==False is also faster since it does not need to
copy the strided array.

## DataArrayRolling._bottleneck_reduce#if:self.min_periods is not None and self.min_periods == 0 {lead}
bottleneck doesn't allow min_count to be 0, although it should
work the same as if min_count = 1
Note bottleneck only works with 1d-rolling.

## DataArrayRolling._bottleneck_reduce#if:self.center[0]~1/if:is_duck_dask_array(padded.data)/assign:shift {lead}
workaround to make the padded chunk size larger than
self.window - 1

## DataArrayRolling._numpy_or_bottleneck_reduce#if:OPTIONS["use_bottleneck"] and bottleneck_move_func is not None and not is_duck_dask_array(self.obj.data) and self.ndim == 1/return {lead}
TODO: renable bottleneck with dask after the issues
underlying https://github.com/pydata/xarray/issues/2940 are
fixed.

## DatasetRolling.__init__ {doc}

        Moving window object for Dataset.
        You should use Dataset.rolling() method to construct this object
        instead of the class constructor.

        Parameters
        ----------
        obj : Dataset
            Object to window.
        windows : mapping of hashable to int
            A mapping from the name of the dimension to create the rolling
            exponential window along (e.g. `time`) to the size of the moving window.
        min_periods : int, default: None
            Minimum number of observations in window required to have a value
            (otherwise result is NA). The default, None, is equivalent to
            setting min_periods equal to the size of the window.
        center : bool or mapping of hashable to bool, default: False
            Set the labels at the center of the window.

        Returns
        -------
        rolling : type of input argument

        See Also
        --------
        xarray.Dataset.rolling
        xarray.DataArray.rolling
        xarray.Dataset.groupby
        xarray.DataArray.groupby
        

## DatasetRolling.rollings {lead}
Keep each Rolling object as a dictionary

## DatasetRolling.__init__#for:key, da in self.obj.data_vars.items()/assign:dims, center {lead}
keeps rollings only for the dataset depending on self.dim

## DatasetRolling._dataset_implementation#for:key, da in self.obj.data_vars.items()/if:any(d in da.dims for d in self.dim)/else/if:not keep_attrs {lead}
we need to delete the attrs of the copied DataArray

## DatasetRolling.reduce {doc}
Reduce the items in this group by applying `func` along some
        dimension(s).

        Parameters
        ----------
        func : callable
            Function which can be called in the form
            `func(x, **kwargs)` to return the result of collapsing an
            np.ndarray over an the rolling dimension.
        keep_attrs : bool, default: None
            If True, the attributes (``attrs``) will be copied from the original
            object to the new one. If False, the new object will be returned
            without attributes. If None uses the global default.
        **kwargs : dict
            Additional keyword arguments passed on to `func`.

        Returns
        -------
        reduced : DataArray
            Array with summarized data.
        

## DatasetRolling.construct {doc}

        Convert this rolling object to xr.Dataset,
        where the window dimension is stacked as a new dimension

        Parameters
        ----------
        window_dim : str or mapping, optional
            A mapping from dimension name to the new window dimension names.
            Just a string can be used for 1d-rolling.
        stride : int, optional
            size of stride for the rolling window.
        fill_value : Any, default: dtypes.NA
            Filling value to match the dimension size.
        **window_dim_kwargs : {dim: new_name, ...}, optional
            The keyword arguments form of ``window_dim``.

        Returns
        -------
        Dataset with variables converted from rolling object.
        

## DatasetRolling.construct#for:key, da in self.obj.data_vars.items()/assign:dims {lead}
keeps rollings only for the dataset depending on self.dim

## DatasetRolling.construct#for:key, da in self.obj.data_vars.items()/if:not keep_attrs {lead}
as the DataArrays can be copied we need to delete the attrs

## Coarsen {doc}
A object that implements the coarsen.

    See Also
    --------
    Dataset.coarsen
    DataArray.coarsen
    

## Coarsen.__init__ {doc}

        Moving window object.

        Parameters
        ----------
        obj : Dataset or DataArray
            Object to window.
        windows : mapping of hashable to int
            A mapping from the name of the dimension to create the rolling
            exponential window along (e.g. `time`) to the size of the moving window.
        boundary : {"exact", "trim", "pad"}
            If 'exact', a ValueError will be raised if dimension size is not a
            multiple of window size. If 'trim', the excess indexes are trimmed.
            If 'pad', NA will be padded.
        side : 'left' or 'right' or mapping from dimension to 'left' or 'right'
        coord_func : function (name) or mapping from coordinate name to function (name).

        Returns
        -------
        coarsen
        

## Coarsen.__repr__ {doc}
provide a nice str repr of our coarsen object

## Coarsen.construct#assign:should_be_coords {lead}
should handle window_dim being unindexed

## DataArrayCoarsen._reduce_method {doc}

        Return a wrapped function for injecting reduction methods.
        see ops.inject_reduce_methods
        

## DatasetCoarsen._reduce_method {doc}

        Return a wrapped function for injecting reduction methods.
        see ops.inject_reduce_methods
        

## DatasetCoarsen._reduce_method.wrapped_func#for:c, v in self.obj.coords.items()/assign:coords[c] {lead}
variable.coarsen returns variables not containing the window dims
unchanged (maybe removes attrs)

## DatasetCoarsen.reduce {doc}
Reduce the items in this group by applying `func` along some
        dimension(s).

        Parameters
        ----------
        func : callable
            Function which can be called in the form `func(x, axis, **kwargs)`
            to return the result of collapsing an np.ndarray over the coarsening
            dimensions.  It must be possible to provide the `axis` argument with
            a tuple of integers.
        keep_attrs : bool, default: None
            If True, the attributes (``attrs``) will be copied from the original
            object to the new one. If False, the new object will be returned
            without attributes. If None uses the global default.
        **kwargs : dict
            Additional keyword arguments passed on to `func`.

        Returns
        -------
        reduced : Dataset
            Arrays with summarized data.
        
