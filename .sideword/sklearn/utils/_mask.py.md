---
style: numpy
---

## _get_dense_mask#with:suppress(ImportError, AttributeError)/import:pandas {lead}
We also suppress `AttributeError` because older versions of pandas do
not have `NA`.

## _get_dense_mask#if:is_scalar_nan(value_to_mask)/if:X.dtype.kind == "f"/elif:X.dtype.kind in ("i", "u")/assign:Xt {lead}
can't have NaNs in integer array.

## _get_dense_mask#if:is_scalar_nan(value_to_mask)/if:X.dtype.kind == "f"/else/assign:Xt {lead}
np.isnan does not work on object dtypes.

## _get_mask {doc}
Compute the boolean mask X == value_to_mask.

    Parameters
    ----------
    X : {ndarray, sparse matrix} of shape (n_samples, n_features)
        Input data, where ``n_samples`` is the number of samples and
        ``n_features`` is the number of features.

    value_to_mask : {int, float}
        The value which is to be masked in X.

    Returns
    -------
    X_mask : {ndarray, sparse matrix} of shape (n_samples, n_features)
        Missing mask.
    

## _get_mask#if:not sp.issparse(X)/return {lead}
For all cases apart of a sparse input where we need to reconstruct
a sparse output
