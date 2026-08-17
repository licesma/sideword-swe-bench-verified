---
style: numpy
---

## VarType {doc}

    Prevent comparisons elsewhere in the library from using the wrong name.

    Errors are simple assertions because users should not be able to trigger
    them. If that changes, they should be more verbose.

    

## VarType.allowed {lead}
TODO VarType is an awfully overloaded name, but so is DataType ...
TODO adding unknown because we are using this in for scales, is that right?

## variable_type {doc}

    Determine whether a vector contains numeric, categorical, or datetime data.

    This function differs from the pandas typing API in two ways:

    - Python sequences or object-typed PyData objects are considered numeric if
      all of their entries are numeric.
    - String or mixed-type data are considered categorical even if not
      explicitly represented as a :class:`pandas.api.types.CategoricalDtype`.

    Parameters
    ----------
    vector : :func:`pandas.Series`, :func:`numpy.ndarray`, or Python sequence
        Input data to test.
    boolean_type : 'numeric' or 'categorical'
        Type to use for vectors containing only 0s and 1s (and NAs).

    Returns
    -------
    var_type : 'numeric', 'categorical', or 'datetime'
        Name identifying the type of data in the vector.
    

## variable_type#if:pd.api.types.is_categorical_dtype(vector) {lead}
If a categorical dtype is set, infer categorical

## variable_type#if:pd.isna(vector).all() {lead}
Special-case all-na data, which is always "numeric"

## variable_type#with:warnings.catch_warnings() {lead}
Special-case binary/boolean data, allow caller to determine
This triggers a numpy warning when vector has strings/objects
https://github.com/numpy/numpy/issues/6784
Because we reduce with .all(), we are agnostic about whether the
comparison returns a scalar or vector, so we will ignore the warning.
It triggers a separate DeprecationWarning when the vector has datetimes:
https://github.com/numpy/numpy/issues/13548
This is considered a bug by numpy and will likely go away.

## variable_type#if:pd.api.types.is_numeric_dtype(vector) {lead}
Defer to positive pandas tests

## variable_type.all_numeric {lead~1}
--- If we get to here, we need to check the entries

## variable_type.all_numeric {lead~2}
Check for a collection where everything is a number

## variable_type.all_datetime {lead}
Check for a collection where everything is a datetime

## variable_type#return {lead}
Otherwise, our final fallback is to consider things categorical

## categorical_order {doc}

    Return a list of unique data values using seaborn's ordering rules.

    Parameters
    ----------
    vector : Series
        Vector of "categorical" values
    order : list
        Desired order of category levels to override the order determined
        from the `data` object.

    Returns
    -------
    order : list
        Ordered list of category levels not including null values.

    
