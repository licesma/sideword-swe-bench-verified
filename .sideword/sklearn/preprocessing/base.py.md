---
style: numpy
---

## <module> {doc}
Helpers for preprocessing

## _transform_selected {doc}
Apply a transform function to portion of selected features.

    Returns an array Xt, where the non-selected features appear on the right
    side (largest column indices) of Xt.

    Parameters
    ----------
    X : {array-like, sparse matrix}, shape [n_samples, n_features]
        Dense array or sparse matrix.

    transform : callable
        A callable transform(X) -> X_transformed

    dtype : number type
        Desired dtype of output.

    copy : boolean, default=True
        Copy X even if it could be avoided.

    selected : "all" or array of indices or mask
        Specify which features to apply the transform to.

    retain_order : boolean, default=False
        If True, the non-selected features will not be displaced to the right
        side of the transformed array. The number of features in Xt must
        match the number of features in X. Furthermore, X and Xt cannot be
        sparse.

    Returns
    -------
    Xt : array or sparse matrix, shape=(n_samples, n_features_new)
    

## _transform_selected#if:n_selected == 0/return {lead}
No features selected.

## _transform_selected#if:n_selected == 0/elif:n_selected == n_features/return {lead}
All features selected.

## _transform_selected#if:n_selected == 0/else/assign:X_not_sel {lead}
The columns of X which are not transformed need
to be casted to the desire dtype before concatenation.
Otherwise, the stacking will cast to the higher-precision dtype.

## _transform_selected#if:retain_order/assign:X[:, ind[sel]] {lead}
Fancy indexing not supported for sparse matrices
