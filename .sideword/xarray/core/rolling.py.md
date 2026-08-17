---
style: numpy
---

## bottleneck {lead}
use numpy methods instead

## Rolling {doc}
A object that implements the moving window pattern.

    See Also
    --------
    Dataset.groupby
    DataArray.groupby
    Dataset.rolling
    DataArray.rolling
    

## Rolling.__init__ {doc}

        Moving window object.

        Parameters
        ----------
        obj : Dataset or DataArray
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
        keep_attrs : bool, optional
            If True, the object's attributes (`attrs`) will be copied from
            the original object to the new one.  If False (default), the new
            object will be returned without attributes.

        Returns
        -------
        rolling : type of input argument
        

## Rolling.__init__#if:min_periods is not None and min_periods <= 0 {lead}
attributes

## Rolling.__repr__ {doc}
provide a nice str repr of our rolling object

## Rolling._mapping_to_list#if:utils.is_dict_like(arg)/elif:allow_allsame {trail}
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
        keep_attrs : bool, optional
            If True, the object's attributes (`attrs`) will be copied from
            the original object to the new one.  If False (default), the new
            object will be returned without attributes.

        Returns
        -------
        rolling : type of input argument

        See Also
        --------
        DataArray.rolling
        DataArray.groupby
        Dataset.rolling
        Dataset.groupby
        

## DataArrayRolling.window_labels {lead}
TODO legacy attribute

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

## DataArrayRolling._bottleneck_reduce#if:self.center[0]~1/if:isinstance(padded.data, dask_array_type)/assign:shift {lead}
Workaround to make the padded chunk size is larger than
self.window-1

## DataArrayRolling._numpy_or_bottleneck_reduce#if:bottleneck_move_func is not None and not isinstance(self.obj.data, dask_array_type) and len(self.dim) == 1/return {lead}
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
        keep_attrs : bool, optional
            If True, the object's attributes (`attrs`) will be copied from
            the original object to the new one.  If False (default), the new
            object will be returned without attributes.

        Returns
        -------
        rolling : type of input argument

        See Also
        --------
        Dataset.rolling
        DataArray.rolling
        Dataset.groupby
        DataArray.groupby
        

## DatasetRolling.rollings {lead}
Keep each Rolling object as a dictionary

## DatasetRolling.__init__#for:key, da in self.obj.data_vars.items()/assign:dims, center {lead}
keeps rollings only for the dataset depending on slf.dim

## DatasetRolling.reduce {doc}
Reduce the items in this group by applying `func` along some
        dimension(s).

        Parameters
        ----------
        func : callable
            Function which can be called in the form
            `func(x, **kwargs)` to return the result of collapsing an
            np.ndarray over an the rolling dimension.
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
keeps rollings only for the dataset depending on slf.dim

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
        boundary : 'exact' | 'trim' | 'pad'
            If 'exact', a ValueError will be raised if dimension size is not a
            multiple of window size. If 'trim', the excess indexes are trimed.
            If 'pad', NA will be padded.
        side : 'left' or 'right' or mapping from dimension to 'left' or 'right'
        coord_func: mapping from coordinate name to func.

        Returns
        -------
        coarsen
        

## Coarsen.__repr__ {doc}
provide a nice str repr of our coarsen object

## DataArrayCoarsen._reduce_method {doc}

        Return a wrapped function for injecting reduction methods.
        see ops.inject_reduce_methods
        

## DatasetCoarsen._reduce_method {doc}

        Return a wrapped function for injecting reduction methods.
        see ops.inject_reduce_methods
        
