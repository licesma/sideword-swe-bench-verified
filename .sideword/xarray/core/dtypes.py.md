---
style: numpy
---

## NA {lead}
Use as a sentinel value to indicate a dtype appropriate NA value.

## INF {lead}
Equivalence to np.inf (-np.inf) for object-type

## PROMOTE_TO_OBJECT {lead}
Pairs of types that, if both found, should be promoted to object dtype
instead of following NumPy's own type-promotion rules. These type promotion
rules match pandas instead. For reference, see the NumPy type hierarchy:
https://numpy.org/doc/stable/reference/arrays.scalars.html

## PROMOTE_TO_OBJECT#item:{np.number, np.character}/item:np.number {trail}
numpy promotes to character

## PROMOTE_TO_OBJECT#item:{np.bool_, np.character}/item:np.bool_ {trail}
numpy promotes to character

## PROMOTE_TO_OBJECT#item:{np.bytes_, np.unicode_}/item:np.bytes_ {trail}
numpy promotes to unicode

## maybe_promote {doc}
Simpler equivalent of pandas.core.common._maybe_promote

    Parameters
    ----------
    dtype : np.dtype

    Returns
    -------
    dtype : Promoted dtype that can hold missing values.
    fill_value : Valid missing value for the promoted dtype.
    

## maybe_promote#if:np.issubdtype(dtype, np.floating) {lead}
N.B. these casting rules should match pandas

## maybe_promote#if:np.issubdtype(dtype, np.floating)/elif:np.issubdtype(dtype, np.timedelta64)/assign:fill_value {lead}
See https://github.com/numpy/numpy/issues/10685
np.timedelta64 is a subclass of np.integer
Check np.timedelta64 before np.integer

## get_fill_value {doc}
Return an appropriate fill value for this dtype.

    Parameters
    ----------
    dtype : np.dtype

    Returns
    -------
    fill_value : Missing value corresponding to this dtype.
    

## get_pos_infinity {doc}
Return an appropriate positive infinity for this dtype.

    Parameters
    ----------
    dtype : np.dtype
    max_for_int : bool
        Return np.iinfo(dtype).max instead of np.inf

    Returns
    -------
    fill_value : positive infinity value corresponding to this dtype.
    

## get_neg_infinity {doc}
Return an appropriate positive infinity for this dtype.

    Parameters
    ----------
    dtype : np.dtype
    min_for_int : bool
        Return np.iinfo(dtype).min instead of -np.inf

    Returns
    -------
    fill_value : positive infinity value corresponding to this dtype.
    

## is_datetime_like {doc}
Check if a dtype is a subclass of the numpy datetime types

## result_type {doc}
Like np.result_type, but with type promotion rules matching pandas.

    Examples of changed behavior:
    number + string -> object (not string)
    bytes + unicode -> object (not unicode)

    Parameters
    ----------
    *arrays_and_dtypes : list of arrays and dtypes
        The dtype is extracted from both numpy and dask arrays.

    Returns
    -------
    numpy.dtype for the result.
    
